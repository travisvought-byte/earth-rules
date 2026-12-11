"""Builds the animal shelter, rescue and pet help directory behind earthrules.org/pets/ from public bulk data.

1. IRS Exempt Organizations Business Master File, one file per state (https://www.irs.gov/pub/irs-soi/eo_<st>.csv).
   An organization is kept when its NTEE code is an animal welfare code (see NTEE_KEEP) or its name plainly says it
   is a humane society, SPCA, animal shelter or rescue, pet food pantry, or service, guide or assistance dog group.
   Wildlife preservation (D30-D34) and zoos (D50) are left out. Every field the IRS gives is kept, unchanged.
2. U.S. Census Bureau batch geocoder for street addresses (post office boxes are never pinned). A record keeps the
   coordinates it already has while its address is unchanged, so reruns only send new or moved addresses.
3. U.S. Census Bureau population estimates (Vintage 2024) for counts per 100,000 people.

Writes _build/pets/orgs/<st>.json (one record per line) and _build/pets/summary.json. Run by
.github/workflows/mine-pets.yml, which rebuilds the site and commits. Nothing here is typed in by hand."""
import csv
import io
import json
import os
import re
import time
import urllib.error
import urllib.request
import uuid
from datetime import date

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
OUT = os.path.join(ROOT, "_build", "pets", "orgs")
SUMMARY = os.path.join(ROOT, "_build", "pets", "summary.json")
BMF_URL = "https://www.irs.gov/pub/irs-soi/eo_{}.csv"
BMF_PAGE = "https://www.irs.gov/charities-non-profits/exempt-organizations-business-master-file-extract-eo-bmf"
CENSUS_URL = "https://geocoding.geo.census.gov/geocoder/geographies/addressbatch"
BATCH = 1000
GEOCODE_MINUTES = int(os.environ.get("GEOCODE_MINUTES", "75"))
POP_CSV = "https://www2.census.gov/programs-surveys/popest/datasets/2020-2024/state/totals/NST-EST2024-ALLDATA.csv"
POP_URL = "https://api.census.gov/data/2024/pep/charv?get=NAME,POP&for=state:*&YEAR=2024"
POP_FALLBACK = "https://api.census.gov/data/2023/acs/acs1?get=NAME,B01003_001E&for=state:*"
UA = "Mozilla/5.0 (compatible; EarthRulesBot/1.0; +https://earthrules.org/about.html)"
TODAY = date.today().isoformat()

STATES = ("AL AK AZ AR CA CO CT DE DC FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH "
          "OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY").split()
FIPS = {"01": "AL", "02": "AK", "04": "AZ", "05": "AR", "06": "CA", "08": "CO", "09": "CT", "10": "DE", "11": "DC",
        "12": "FL", "13": "GA", "15": "HI", "16": "ID", "17": "IL", "18": "IN", "19": "IA", "20": "KS", "21": "KY",
        "22": "LA", "23": "ME", "24": "MD", "25": "MA", "26": "MI", "27": "MN", "28": "MS", "29": "MO", "30": "MT",
        "31": "NE", "32": "NV", "33": "NH", "34": "NJ", "35": "NM", "36": "NY", "37": "NC", "38": "ND", "39": "OH",
        "40": "OK", "41": "OR", "42": "PA", "44": "RI", "45": "SC", "46": "SD", "47": "TN", "48": "TX", "49": "UT",
        "50": "VT", "51": "VA", "53": "WA", "54": "WV", "55": "WI", "56": "WY"}

# NTEE major group D is "Animal-Related". Kept: D01-D19 (support, fundraising, research, management), D20 (animal
# protection and welfare), D40 (veterinary services), D60 (animal services), D61 (animal training), D99 (other).
NTEE_KEEP = re.compile(r"^D(0\d|1\d|2\d|4\d|6\d|99)")
NTEE_DROP = re.compile(r"^D(3\d|5\d)")
NAME_KEEP = re.compile(
    r"HUMANE SOCIETY|\bSPCA\b|PREVENTION OF CRUELTY TO ANIMALS|ANIMAL (SHELTER|RESCUE|WELFARE|PROTECTIVE|ADOPTION|CARE|AID|LEAGUE|FRIENDS)"
    r"|\b(DOG|DOGS|CAT|CATS|PET|PETS|K9|K-9|CANINE|FELINE|KITTEN|KITTY|PUPPY|PUPPIES|PAW|PAWS) ?(RESCUE|SHELTER|PANTRY|FOOD BANK|ADOPTION|SANCTUARY)"
    r"|PET (FOOD|PANTRY)|(SERVICE|GUIDE|ASSISTANCE|HEARING|SEEING EYE) DOGS?\b|SPAY|NEUTER|\bTNR\b|FERAL CAT|COMMUNITY CATS|K9S? FOR WARRIORS|CANINE COMPANIONS|VETDOGS")
NAME_DROP = re.compile(r"WILDLIFE|\bZOO\b|AQUARIUM|FISH AND GAME|\bHUNT(ING|ERS?)?\b|DUCKS UNLIMITED|TROUT|AUDUBON|BIRD|RAPTOR|4-H|KENNEL CLUB|BREEDERS")

# Never pets, whatever the NTEE code says.
NAME_NEVER = re.compile(r"\bZOO\b|ZOOLOGICAL|AQUARIUM|AUDUBON|NATURE CENTER|RAPTOR|FISH AND GAME|\bHUNT(ING|ERS?)?\b|DUCKS UNLIMITED|TROUT")

KINDS = [  # (tag, pattern on the name), first match wins; NTEE codes fill in when the name says nothing
    ("service_dog", r"SERVICE DOG|GUIDE DOG|ASSISTANCE DOG|HEARING DOG|SEEING EYE|CANINE COMPANIONS|\bVETDOGS\b|K9S? FOR WARRIORS|PAWS FOR"),
    ("food", r"PANTRY|FOOD BANK|PET FOOD|MEALS ON WHEELS"),
    ("spay_neuter", r"SPAY|NEUTER|\bTNR\b|FERAL|COMMUNITY CATS|\bFIX\b"),
    ("shelter", r"HUMANE SOCIETY|\bSPCA\b|PREVENTION OF CRUELTY|SHELTER|ANIMAL LEAGUE|ANIMAL PROTECTIVE"),
    ("rescue", r"RESCUE|ADOPT|FOSTER|SAVE|SAVING|SECOND CHANCE|LAST CHANCE|ORPHAN|STRAY"),
    ("sanctuary", r"SANCTUARY|HAVEN|REFUGE"),
    ("equine", r"HORSE|EQUINE|EQUESTRIAN|PONY|DONKEY|MUSTANG"),
    ("vet", r"VETERINAR|ANIMAL HOSPITAL|ANIMAL CLINIC"),
]
NTEE_KIND = {"D40": "vet", "D61": "training"}
POBOX = re.compile(r"^(P\.? ?O\.?|POST OFFICE|PO BOX|BOX \d|DRAWER|RR \d|HC \d|PMB)", re.I)


def get(url, timeout=180):
    for attempt in range(4):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=timeout).read()
        except Exception as e:
            print(f"  {url}: {type(e).__name__} {e}, retry {attempt + 1}", flush=True)
            time.sleep(5 * (attempt + 1))
    return None


def kind_of(row):
    name = row.get("NAME", "") + " " + row.get("SORT_NAME", "")
    for tag, pat in KINDS:
        if re.search(pat, name):
            return tag
    return NTEE_KIND.get(row.get("NTEE_CD", "")[:3], "other")


def keep(row):
    ntee, name = row.get("NTEE_CD", ""), row.get("NAME", "") + " " + row.get("SORT_NAME", "")
    if NTEE_DROP.match(ntee) or NAME_NEVER.search(name):
        return False
    if NTEE_KEEP.match(ntee):
        return True
    return bool(NAME_KEEP.search(name)) and not NAME_DROP.search(name)


def geocode(rows):
    """rows: [(ein, street, city, state, zip)] -> {ein: result}. Census allows 10,000 per batch; smaller batches
    finish before the gateway times out."""
    out, started, fails = {}, time.time(), 0
    for i in range(0, len(rows), BATCH):
        if time.time() - started > GEOCODE_MINUTES * 60:
            print(f"  geocoder: stopping at {i} of {len(rows)} after {GEOCODE_MINUTES} minutes; the next run continues", flush=True)
            break
        if fails >= 3:
            print("  geocoder: three batches in a row failed; stopping, the next run tries again", flush=True)
            break
        buf = io.StringIO()
        csv.writer(buf).writerows(rows[i:i + BATCH])
        boundary = uuid.uuid4().hex
        body = io.BytesIO()
        for name, val in (("benchmark", "Public_AR_Current"), ("vintage", "Current_Current")):
            body.write(f'--{boundary}\r\nContent-Disposition: form-data; name="{name}"\r\n\r\n{val}\r\n'.encode())
        body.write(f'--{boundary}\r\nContent-Disposition: form-data; name="addressFile"; filename="a.csv"\r\nContent-Type: text/csv\r\n\r\n'.encode())
        body.write(buf.getvalue().encode("utf-8") + f"\r\n--{boundary}--\r\n".encode())
        req = urllib.request.Request(CENSUS_URL, data=body.getvalue(), method="POST",
                                     headers={"Content-Type": f"multipart/form-data; boundary={boundary}", "User-Agent": UA})
        text = None
        for attempt in range(3):
            try:
                text = urllib.request.urlopen(req, timeout=600).read().decode("utf-8", "replace")
                break
            except urllib.error.HTTPError as e:
                print(f"  geocoder batch {i}: HTTP {e.code} {e.read()[:300]!r}, retry", flush=True)
                time.sleep(20)
            except Exception as e:
                print(f"  geocoder batch {i}: {type(e).__name__} {e}, retry", flush=True)
                time.sleep(20)
        if text is None:
            fails += 1
            continue
        fails = 0
        for f in csv.reader(io.StringIO(text)):
            if not f:
                continue
            res = {"status": f[2] if len(f) > 2 else "", "input": f[1] if len(f) > 1 else ""}
            if res["status"] == "Match" and len(f) >= 8:
                lon, lat = (float(x) for x in f[5].split(","))
                res.update(type=f[3], matched=f[4], lat=round(lat, 6), lon=round(lon, 6), tiger_line_id=f[6], side=f[7])
                if len(f) >= 12:
                    res.update(state_fips=f[8], county_fips=f[9], tract=f[10], block=f[11])
            res.update(benchmark="Public_AR_Current", vintage="Current_Current", read=TODAY)
            out[f[0]] = res
        print(f"  geocoded batch {i}: {len(out)} answers so far", flush=True)
    return out


def population():
    raw = get(POP_CSV, 120)
    if raw:
        try:
            rows = list(csv.DictReader(io.StringIO(raw.decode("latin-1"))))
            pops = {}
            for r in rows:
                if r.get("SUMLEV") == "040" and r.get("STATE", "").zfill(2) in FIPS:
                    pops[FIPS[r["STATE"].zfill(2)]] = int(r["POPESTIMATE2024"])
            if len(pops) >= 50:
                return POP_CSV, pops
            print("  population csv: only", len(pops), "states")
        except Exception as e:
            print("  population csv:", type(e).__name__, e)
    for url, col in ((POP_URL, "POP"), (POP_FALLBACK, "B01003_001E")):
        raw = get(url, 60)
        if not raw:
            continue
        try:
            rows = json.loads(raw)
            head = rows[0]
            return url, {FIPS[r[head.index("state")]]: int(r[head.index(col)]) for r in rows[1:] if r[head.index("state")] in FIPS}
        except Exception as e:
            print("  population:", e, raw[:200])
    return "", {}


def num(row, k):
    try:
        return int(row.get(k) or 0)
    except ValueError:
        return 0


def main():
    os.makedirs(OUT, exist_ok=True)
    all_recs, read_ok = {}, []
    for st in STATES:
        url = BMF_URL.format(st.lower())
        raw = get(url)
        if raw is None:
            print(f"IRS file for {st} could not be read; keeping the last copy", flush=True)
            continue
        old = {}
        path = os.path.join(OUT, f"{st}.json")
        if os.path.exists(path):
            old = {r["EIN"]: r for r in json.load(open(path))}
        recs = []
        for row in csv.DictReader(io.StringIO(raw.decode("latin-1"))):
            row = {k: (v or "").strip() for k, v in row.items() if k}
            if row.get("STATE") != st or not keep(row):
                continue
            rec = dict(row)
            rec["_kind"] = kind_of(row)
            rec["_source"] = url
            rec["_read"] = TODAY
            prev = old.get(row["EIN"])
            addr = (row.get("STREET", ""), row.get("CITY", ""), row.get("ZIP", ""))
            if prev and prev.get("_geo") and (prev.get("STREET"), prev.get("CITY"), prev.get("ZIP")) == addr:
                rec["_geo"] = prev["_geo"]
            recs.append(rec)
        all_recs[st] = recs
        read_ok.append(st)
        print(f"IRS file for {st}: {len(recs)} animal organizations", flush=True)

    todo = []
    for st, recs in all_recs.items():
        for r in recs:
            street = r.get("STREET", "")
            if "_geo" in r or not street or POBOX.search(street):
                continue
            todo.append((r["EIN"], street, r.get("CITY", ""), st, r.get("ZIP", "")[:5]))
    print(f"Geocoding {len(todo)} street addresses", flush=True)
    geo = geocode(todo) if todo else {}
    pop_url, pop = population()

    summary = {"_about": ("Counts from the IRS Exempt Organizations Business Master File (one file per state, " + BMF_PAGE + ") "
                          "filtered to animal welfare organizations by NTEE code and name; population from " + (pop_url or "(not read)") +
                          ". Built by scripts/mine_pets.py."),
               "read": TODAY, "bmf_page": BMF_PAGE, "population_source": pop_url, "states": {}}
    if os.path.exists(SUMMARY):
        summary["states"] = json.load(open(SUMMARY)).get("states", {})
    for st, recs in all_recs.items():
        for r in recs:
            if r["EIN"] in geo:
                r["_geo"] = geo[r["EIN"]]
        recs.sort(key=lambda r: (r.get("CITY", ""), r.get("NAME", "")))
        with open(os.path.join(OUT, f"{st}.json"), "w") as f:
            f.write("[\n" + ",\n".join(json.dumps(r, ensure_ascii=False, sort_keys=True) for r in recs) + "\n]\n")
        kinds = {}
        for r in recs:
            kinds[r["_kind"]] = kinds.get(r["_kind"], 0) + 1
        summary["states"][st] = {
            "orgs": len(recs), "kinds": kinds, "pinned": sum(1 for r in recs if r.get("_geo", {}).get("lat") is not None),
            "revenue": sum(num(r, "REVENUE_AMT") for r in recs), "income": sum(num(r, "INCOME_AMT") for r in recs),
            "assets": sum(num(r, "ASSET_AMT") for r in recs),
            "revenue_reported": sum(1 for r in recs if r.get("REVENUE_AMT")),
            "population": pop.get(st) or summary["states"].get(st, {}).get("population"),
            "source": BMF_URL.format(st.lower()), "read": TODAY,
        }
    with open(SUMMARY, "w") as f:
        json.dump(summary, f, indent=1, sort_keys=True)
        f.write("\n")
    print(f"Done: {sum(len(v) for v in all_recs.values())} organizations in {len(read_ok)} states", flush=True)


if __name__ == "__main__":
    main()
