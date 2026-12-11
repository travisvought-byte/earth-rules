"""Adds map coordinates to _build/occult/places.json for listings marked "pin" (a real street address), using the U.S.
Census Bureau geocoder (free, no key). Only street addresses are sent; a listing the geocoder can't match keeps no pin.
Run by .github/workflows/geocode-occult.yml, which then rebuilds the site and commits."""
import json, os, re, time, urllib.parse, urllib.request

PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_build", "occult", "places.json")
API = "https://geocoding.geo.census.gov/geocoder/locations/onelineaddress"

places = json.load(open(PATH))
changed = 0
for p in places:
    if not p.get("pin") or p.get("lat") is not None:
        continue
    street = re.sub(r"\s*\(.*?\)", "", p["street"]).strip()
    line = ", ".join(x for x in [street, p["city"], p["state"], p.get("zip", "")] if x)
    q = urllib.parse.urlencode({"address": line, "benchmark": "Public_AR_Current", "format": "json"})
    try:
        with urllib.request.urlopen(f"{API}?{q}", timeout=30) as r:
            m = json.load(r)["result"]["addressMatches"]
    except Exception as e:
        print("failed", p["id"], e)
        continue
    if not m:
        print("no match", p["id"], line)
        continue
    c = m[0]["coordinates"]
    p["lat"], p["lon"] = round(c["y"], 6), round(c["x"], 6)
    changed += 1
    print("ok", p["id"], m[0]["matchedAddress"])
    time.sleep(0.5)

with open(PATH, "w") as f:
    json.dump(places, f, indent=1, ensure_ascii=False)
    f.write("\n")
print(changed, "geocoded")
