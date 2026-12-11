"""Pets: the Earth Rules pet guide. Owner direction, December 11, 2026: a complete pet guide (taking care of dogs and
cats, shelters, who needs help, where they need volunteers, dog walkers and food), a needs analysis of the shelter and
rescue system, and a veteran section.

Pages: pets/index.html (hub), pets/care.html, pets/help.html, pets/volunteer.html, pets/needs.html,
pets/veterans.html, pets/laws.html and pets/states/<state>.html (one directory page per state and DC).

The state directories come from the IRS Business Master File, filtered and geocoded by scripts/mine_pets.py into
_build/pets/orgs/<st>.json and _build/pets/summary.json; every field the IRS gives is kept there. Every other fact on
these pages names its source, read on CHECKED_ON unless its note says otherwise. Imported by build.py."""
import html
import json
import os
import re
from urllib.parse import quote_plus

CHECKED_ON = "December 11, 2026"
SITE = "https://earthrules.org"
D = "pets"
HERE = os.path.dirname(__file__)
STATES = json.load(open(os.path.join(HERE, "genealogy_states.json")))["states"]
ORG_DIR = os.path.join(HERE, "pets", "orgs")
SUMMARY_PATH = os.path.join(HERE, "pets", "summary.json")
SUMMARY = json.load(open(SUMMARY_PATH)) if os.path.exists(SUMMARY_PATH) else {"states": {}}

GRID = [("AK", 0, 0), ("ME", 0, 11), ("VT", 1, 10), ("NH", 1, 11),
        ("WA", 2, 1), ("ID", 2, 2), ("MT", 2, 3), ("ND", 2, 4), ("MN", 2, 5), ("IL", 2, 6), ("WI", 2, 7), ("MI", 2, 8),
        ("NY", 2, 9), ("RI", 2, 10), ("MA", 2, 11),
        ("OR", 3, 1), ("NV", 3, 2), ("WY", 3, 3), ("SD", 3, 4), ("IA", 3, 5), ("IN", 3, 6), ("OH", 3, 7), ("PA", 3, 8),
        ("NJ", 3, 9), ("CT", 3, 10),
        ("CA", 4, 1), ("UT", 4, 2), ("CO", 4, 3), ("NE", 4, 4), ("MO", 4, 5), ("KY", 4, 6), ("WV", 4, 7), ("VA", 4, 8),
        ("MD", 4, 9), ("DE", 4, 10),
        ("AZ", 5, 2), ("NM", 5, 3), ("KS", 5, 4), ("AR", 5, 5), ("TN", 5, 6), ("NC", 5, 7), ("SC", 5, 8), ("DC", 5, 9),
        ("OK", 6, 4), ("LA", 6, 5), ("MS", 6, 6), ("AL", 6, 7), ("GA", 6, 8),
        ("HI", 7, 0), ("TX", 7, 4), ("FL", 7, 9)]

# ---------------------------------------------------------------- sources read on CHECKED_ON
SAC = "https://www.shelteranimalscount.org/2025-report"
SAC_PR = "https://www.aspca.org/about-us/press-releases/shelter-animals-count-releases-2025-annual-data-report-marking-10-years"
BF_STATES = "https://bestfriends.org/who-we-are/media/new-data-reveals-state-rankings-saving-dogs-and-cats-shelters"
BF_NATION = "https://bestfriends.org/who-we-are/media/new-data-shows-sharpest-drop-us-animal-shelter-deaths-2020"
BF_AID = "https://resources.bestfriends.org/article/financial-aid-pets"
HUMANE_AID = "https://www.humaneworld.org/en/resources/are-you-having-trouble-affording-your-pet"
FPOTH = "https://petsofthehomeless.org/get-help/find-locations/"
PHF = "https://www.pethelpfinder.org/"
PETFINDER = "https://www.petfinder.com/animal-shelters-and-rescues/search/"
ASPCA_DOG = "https://www.aspca.org/pet-care/dog-care/general-dog-care"
ASPCA_CAT = "https://www.aspca.org/pet-care/cat-care/general-cat-care"
CDC_PETS = "https://www.cdc.gov/healthy-pets/about/index.html"
ADA = "https://www.ada.gov/resources/service-animals-2010-requirements/"
HUD = "https://archives.hud.gov/news/2020/pr20-013.cfm"
DOT = "https://www.transportation.gov/individuals/aviation-consumer-protection/service-animals"
VA_DOGS = "https://www.va.gov/health/serviceandguidedogs.asp"
VA_CFR = "https://www.ecfr.gov/current/title-38/chapter-I/part-17/subject-group-ECFR88d1b8eeb45c48a/section-17.148"
VA_FACT = "https://www.prosthetics.va.gov/factsheet/PSAS-FactSheet-ServiceDogs.pdf"
VA_HAB = "https://www.va.gov/HEALTHPARTNERSHIPS/updates/HAB/habupdate8262020.asp"
PAWS_LAW = "https://www.govinfo.gov/content/pkg/PLAW-117publ37/html/PLAW-117publ37.htm"
PAWS_VA = "https://news.va.gov/press-room/va-shares-implementation-plan-and-locations-of-paws-act-pilot-program/"
ADI = "https://assistancedogsinternational.org/resources/member-search/"
ADI_LOOK = "https://assistancedogsinternational.org/main/looking-for-an-assistance-dog/"
ORC955 = "https://codes.ohio.gov/ohio-revised-code/chapter-955"
POISON = ("1-888-426-4435", "18884264435")

# Best Friends Animal Society, 2025 shelter data (published April 2, 2026): how many more dogs and cats each state's
# shelters would have needed to save to reach a 90% save rate. "<50" is kept as the source gives it; 0 = already there.
BF_GAP = {"DE": 0, "NH": 0, "RI": 0, "VT": 0, "ID": "<50", "MT": "<50", "ND": "<50", "WY": "<50", "ME": 100,
          "CT": 200, "NE": 200, "MA": 400, "DC": 600, "WV": 600, "AK": 700, "OR": 700, "SD": 800, "MN": 1200, "UT": 1200,
          "WA": 1200, "IA": 1300, "NJ": 1600, "MO": 1800, "NV": 1900, "CO": 2000, "KS": 2000, "NY": 2200, "WI": 2400,
          "AZ": 3600, "PA": 4000, "HI": 4800, "MS": 5400, "AR": 5500, "MD": 7200, "VA": 8300, "IN": 8400, "SC": 8900,
          "MI": 9200, "OK": 9700, "TN": 9700, "IL": 10500, "KY": 10800, "OH": 11100, "NM": 11600, "LA": 12000, "GA": 19800,
          "FL": 20000, "AL": 21300, "NC": 36900, "CA": 54400, "TX": 78800}

KIND_LABEL = {"shelter": "Shelters and humane societies", "rescue": "Rescues", "food": "Pet food pantries",
              "spay_neuter": "Spay, neuter and community cats", "service_dog": "Service and assistance dogs",
              "sanctuary": "Sanctuaries", "equine": "Horse rescue and care", "vet": "Veterinary care",
              "training": "Training and dog clubs", "other": "Other animal welfare groups"}
KIND_ICON = {"shelter": "housing", "rescue": "heart", "food": "food", "spay_neuter": "medical", "service_dog": "service_dog",
             "sanctuary": "comfort", "equine": "heart", "vet": "medical", "training": "school", "other": "peer_support"}
ACRONYMS = {"SPCA", "K9", "K-9", "USA", "US", "TNR", "II", "III", "IV", "LLC", "DBA", "VFW", "AKC", "ASPCA", "NE", "NW",
            "SE", "SW", "PO", "MSPCA", "RSPCA", "NC", "SC", "NY", "NJ", "DC", "CT", "WV", "TX", "OH", "PA", "MD", "VA", "LA"}
POBOX = re.compile(r"^(P\.? ?O\.?|POST OFFICE|PO BOX|BOX \d|DRAWER|RR \d|HC \d|PMB)", re.I)


def load_orgs(st):
    p = os.path.join(ORG_DIR, f"{st}.json")
    return json.load(open(p)) if os.path.exists(p) else []


def nice(name):
    """Readable form of an all-capitals IRS name. The IRS spelling is kept in the data."""
    out = []
    for w in (name or "").split():
        bare = re.sub(r"[^A-Z0-9-]", "", w.upper())
        if bare in ACRONYMS:
            out.append(w.upper())
        elif w.upper() in {"OF", "AND", "THE", "FOR", "IN", "ON", "AT", "TO", "A"} and out:
            out.append(w.lower())
        else:
            out.append(w[:1].upper() + w[1:].lower())
    return " ".join(out)


def money(v):
    try:
        n = int(v or 0)
    except ValueError:
        return ""
    return f"${n:,}" if n else ""


def page_icons():
    icons = {f"{D}/index.html": "service_dog", f"{D}/care.html": "heart", f"{D}/help.html": "food",
             f"{D}/volunteer.html": "peer_support", f"{D}/needs.html": "chart", f"{D}/veterans.html": "veterans",
             f"{D}/laws.html": "rights_legal"}
    icons.update({f"{D}/states/{v['slug']}.html": "map_pin" for v in STATES.values()})
    return icons


def front_door(ic):
    """The pet guide panel on the Earth Rules home page."""
    return (f'<section aria-labelledby="pet-h" class="panel"><h2 id="pet-h">Pets, shelters and rescues</h2>'
            f'<p>Caring for a dog or cat, help paying for food and the vet, where to adopt, foster, walk dogs or volunteer, '
            f'every animal shelter and rescue charity by state, and a section for veterans.</p>'
            f'<div class="finder"><a href="{D}/index.html">{ic("service_dog")}<span>Pet guide</span></a>'
            f'<a href="{D}/index.html#states">{ic("map_pin")}<span>Shelters near you</span></a>'
            f'<a href="{D}/help.html">{ic("food")}<span>Pet food and vet help</span></a>'
            f'<a href="{D}/veterans.html">{ic("veterans")}<span>Veterans and pets</span></a></div></section>')


def build(page, ic, ext, checklist, tiles, URLS):
    esc = html.escape

    def tel(display, digits=None):
        digits = digits or "".join(ch for ch in display if ch.isdigit())
        return f'<a href="tel:{digits}">{display}</a>'

    def directions(address):
        return ext("https://www.google.com/maps/search/?api=1&query=" + quote_plus(address), "Directions")

    def sources(items, note=""):
        lis = "".join(f"<li>{s}</li>" for s in items)
        return (f'<section aria-labelledby="src-h"><h2 id="src-h">Sources</h2><ul class="src">{lis}</ul>{note}'
                f'<p class="checked">Checked {CHECKED_ON}.</p></section>')

    def crumbs(*extra):
        return [("Earth Rules", SITE + "/"), ("Pets", f"{SITE}/{D}/index.html")] + list(extra)

    def sec(sid, icon, title, inner):
        return f'<section aria-labelledby="{sid}"><h2 id="{sid}">{ic(icon)} {title}</h2>{inner}</section>'

    corrections = ('<p>Found a mistake, a closed shelter or a group we missed? Email '
                   '<a href="mailto:travis@vethomeguard.org?subject=Earth%20Rules%20pet%20guide">travis@vethomeguard.org</a> '
                   'with a link to the group&rsquo;s own page or an official record. Listings are free and never ranked.</p>')
    nav_row = ('<p class="finder">' + " · ".join(f'<a href="{h}">{t}</a>' for h, t in [
        ("index.html", "Pet guide home"), ("care.html", "Care"), ("help.html", "Help paying"), ("volunteer.html", "Volunteer"),
        ("needs.html", "Needs analysis"), ("veterans.html", "Veterans"), ("laws.html", "Service animals and the law"),
        ("index.html#states", "Your state")]) + "</p>")

    def statemap(P):
        def label(c):
            n = SUMMARY["states"].get(c, {}).get("orgs")
            return f"{n:,}" if n else ""
        cells = "".join(
            f'<a href="{P}{D}/states/{STATES[c]["slug"]}.html" style="grid-row:{r + 1};grid-column:{col + 1};display:flex;flex-direction:column;'
            f'align-items:center;justify-content:center;min-height:52px;background:#17423b;color:#fff;border-radius:8px;text-decoration:none;font-weight:700"'
            f' aria-label="{STATES[c]["name"]}{": " + label(c) + " animal charities" if label(c) else ""}">{c}'
            f'<span aria-hidden="true" style="font-weight:400;font-size:.75em">{label(c)}</span></a>'
            for c, r, col in GRID)
        note = ("Each square is a state. The small number is how many animal shelter, rescue and pet help charities the IRS lists there."
                if SUMMARY["states"] else "Each square is a state.")
        return (f'<div style="overflow-x:auto"><nav aria-label="States" style="display:grid;grid-template-columns:repeat(12,minmax(44px,1fr));'
                f'gap:4px;min-width:560px;max-width:900px">{cells}</nav></div><p class="note">{note}</p>')

    # ================================================================ care
    care = f"""
{nav_row}
{sec("c-new", "door_out", "Before you bring one home", checklist([
 ("heart", "Adopt from a shelter or rescue first. " + ext(PETFINDER, "Search shelters and rescues near you") + f', or see <a href="index.html#states">your state&rsquo;s list</a>.'),
 ("dollar", 'A pet costs real money every year: food, vet visits, vaccines, flea and tick control, license and supplies. See the cost table on <a href="../pets.html">Pets</a>.'),
 ("medical", "Take a new pet to a vet in the first week, then at least once a year. Ask the vet which vaccines your pet needs and keep them up to date."),
 ("idcard", "Put an ID tag on the collar and get a microchip. A chip only helps if its registration has your current phone number."),
]))}
{sec("c-dog", "service_dog", "Dogs", checklist([
 ("food", "Puppies 8 to 12 weeks old eat four meals a day, 3 to 6 months three meals, 6 months to a year two meals. After the first birthday, usually one meal a day; large dogs or dogs prone to bloat may do better with two smaller meals."),
 ("food", "Treats and extras like cooked egg, fruit and vegetables should be no more than 10% of the daily food. Limit people food. Keep fresh water out all the time and wash the bowls often."),
 ("clock", "Exercise needs depend on breed, age and health. Supervised play every day helps prevent boredom and chewing."),
 ("wrench", "Brush often to cut shedding. Most dogs need a bath only a few times a year. Check for fleas and ticks every day in warm weather."),
 ("housing", "Give your dog a warm, quiet, draft-free bed off the floor. A dog outside needs shade and cool water in heat, and a dry, covered shelter in cold."),
 ("medical", "Spay or neuter by six months of age. Never give a medicine your vet didn't prescribe."),
 ("idcard", "Follow your local license rules and keep the license on the collar. In Ohio, dogs are registered with the county auditor (see <a href=\"laws.html#ohio\">Ohio dog law</a>)."),
]) + f'<p class="note">From the ASPCA&rsquo;s {ext(ASPCA_DOG, "general dog care")} page.</p>')}
{sec("c-cat", "comfort", "Cats", checklist([
 ("medical", "Have your cat examined at least once a year, and right away if she is sick or hurt. See a vet if a cat stops eating, vomits, has diarrhea or seems listless for more than two days."),
 ("food", "Feed a complete kitten or cat food (cats need taurine). Treats should be 5 to 10% of the diet. Fresh water every day, with the bowl washed daily."),
 ("daily_living", "One litter box per cat, plus one per floor in a home with stairs, in a quiet spot. Scoop every day and wash the box at least weekly. Skip scented or ammonia cleaners. A cat that stops using the box may be sick, so call the vet."),
 ("wrench", "Trim nails every two to three weeks, and give a sturdy scratching post at least three feet high."),
 ("housing", "The ASPCA asks owners to keep cats indoors: outdoor cats face cars, fights, coyotes, more fleas and disease, and shorter lives."),
 ("medical", "Spay or neuter by five months of age. An outdoor cat needs a breakaway collar with an ID tag; any cat can be microchipped."),
]) + f'<p class="note">From the ASPCA&rsquo;s {ext(ASPCA_CAT, "general cat care")} page.</p>')}
{sec("c-safe", "shield", "Keeping your family healthy", checklist([
 ("yes", "Wash your hands after touching, feeding or cleaning up after a pet. Pets can carry germs that make people sick even when they look healthy."),
 ("children", "Watch young children around animals. Children under 5, adults 65 and older, pregnant women and people with weak immune systems get sick from pet germs more easily."),
 ("no", "Leave wild animals alone. Call a wildlife rehabilitation center if you are worried about one."),
 ("phone", f"If your pet eats something poisonous, call your vet or ASPCA Animal Poison Control, open 24 hours: {tel('(888) 426-4435', POISON[1])}. A fee may apply."),
]) + f'<p class="note">From the CDC&rsquo;s {ext(CDC_PETS, "Healthy Pets, Healthy People")} page and the ASPCA.</p>')}
{sources([ext(ASPCA_DOG, "ASPCA: General Dog Care"), ext(ASPCA_CAT, "ASPCA: General Cat Care"), ext(CDC_PETS, "CDC: About Healthy Pets, Healthy People"), ext(PETFINDER, "Petfinder: shelter and rescue search")])}
"""
    URLS.append(page(f"{D}/care.html", "How to take care of a dog or cat: feeding, vet visits, litter, grooming | Earth Rules",
                     "Plain steps for caring for a dog or cat: how often to feed, vet visits and vaccines, litter boxes, grooming, spay and neuter, ID and keeping your family healthy.",
                     "EARTH RULES · PETS", "Taking care of a dog or cat.", "The everyday basics, from the ASPCA and the CDC.", care,
                     crumbs=crumbs(("Care", f"{SITE}/{D}/care.html"))))

    # ================================================================ help paying
    # National grant groups as named and linked on the Humane World for Animals list (read CHECKED_ON). Descriptions
    # are that list's own, where it gives one.
    aid = [("RedRover Relief", "https://redrover.org/relief", ""),
           ("The Pet Fund", "https://thepetfund.com/for-pet-owners/financial-assistance", ""),
           ("Frankie's Friends", "https://www.frankiesfriends.org/national-frankies-friends-fund", "Special and emergency care for pets with a good outlook."),
           ("Joshua Louis Animal Cancer Fund", "https://www.frankiesfriends.org/jlacf-fund", "Cancer care."),
           ("Banfield Foundation", "https://www.banfieldfoundation.org/Banfield-Foundation-Resources-for-pet-owners", "National and state help programs for pet owners."),
           ("The Mosby Foundation", "https://themosbyfoundation.org/", ""),
           ("Help-a-Pet", "https://www.help-a-pet.org/apply.html", ""),
           ("Bow Wow Buddies", "https://www.bowwowbuddies.com/", ""),
           ("The Onyx &amp; Breezy Foundation", "http://www.onyxandbreezy.org/", ""),
           ("Handicapped Pet Foundation", "https://hpets.org/", ""),
           ("Shakespeare Animal Fund", "https://www.shakespeareanimalfund.org/ineedhelp", ""),
           ("Land of Pure Gold Foundation", "http://landofpuregold.com/grants/index.htm", "Cancer treatment grants for working dogs: assistance, search and rescue and therapy dogs.")]
    helpb = f"""
{nav_row}
<section class="tensec rg-world" aria-labelledby="q-h"><h2 id="q-h">In 10 seconds</h2><p>Can&rsquo;t afford pet food or a vet bill? Start with your local shelter or humane society, then a pet food pantry, then the grants below. Call 211 for local help of every kind.</p></section>
{sec("h-food", "food", "Pet food", checklist([
 ("map_pin", f'Your state&rsquo;s list on this site marks pet food pantries. <a href="index.html#states">Find your state</a>.'),
 ("search", ext(FPOTH, "Feeding Pets of the Homeless: find resources near you") + ", a locator for pet food, supplies and shelters that take people with pets."),
 ("search", ext(PHF, "Pet Help Finder") + ", a directory of food pantries, supplies and discounted vet care."),
 ("phone", f'Dial {tel("211")} or visit {ext("https://www.211.org/", "211.org")} or {ext("https://www.findhelp.org/", "findhelp.org")} for local help. {ext("https://foodfinder.us/", "FoodFinder")} finds food pantries, and many can give pet food too.'),
 ("peer_support", "Ask your local shelter. Many give out donated food to owners who are struggling, to keep pets out of the shelter."),
]))}
{sec("h-vet", "medical", "Vet bills", checklist([
 ("dollar", "Ask your vet for a payment plan, or what the most important step is if you can&rsquo;t do everything at once."),
 ("school", "Some veterinary colleges run low-cost clinics or emergency help for people with limited income. The " + ext("https://www.avma.org/education/accredited-veterinary-colleges", "AVMA lists the accredited colleges") + "."),
 ("search", ext(BF_AID, "Best Friends: financial aid for pets, by state") + "."),
 ("search", ext(HUMANE_AID, "Humane World for Animals: trouble affording your pet") + ", a longer list of national grants."),
]) + "<ul>" + "".join(f"<li><strong>{ext(u, n)}</strong>" + (f": {w}" if w else "") + "</li>" for n, u, w in aid) + "</ul>"
 + "<p>Paying over time: " + ext("https://vetbilling.com/participating-veterinarians/", "VetBilling") + ", " + ext("https://www.carecredit.com/vetmed/", "CareCredit") + " and " + ext("https://scratchpay.com/", "Scratchpay") + " (read the repayment terms carefully). Raising money: " + ext("https://www.waggle.org/why-waggle", "Waggle") + ", " + ext("https://furlanthropy.org/", "Furlanthropy") + " and " + ext("https://www.gofundme.com/discover/animal-fundraiser", "GoFundMe") + ".</p>"
 + '<p class="note">Grant groups have their own rules and often run out of money. Apply to more than one, and before the care if you can.</p>')}
{sec("h-keep", "housing", "Keeping your pet when life gets hard", checklist([
 ("housing", 'Moving, or a landlord says no pets? If your animal helps with a disability, see <a href="laws.html#housing">assistance animals in housing</a>.'),
 ("calendar", "Need a short break? Ask the shelter about temporary foster or pet food help before you give up a pet. Many shelters would rather help you keep it."),
 ("veterans", 'Military and veterans: free boarding and fostering during deployment or a hospital stay is on <a href="veterans.html#care">Veterans and pets</a>.'),
 ("medical", "Low-cost spay and neuter: your state list marks spay and neuter groups, and many shelters run their own clinic."),
]))}
{sources([ext(HUMANE_AID, "Humane World for Animals (formerly the Humane Society of the United States): Are you having trouble affording your pet?"),
          ext(FPOTH, "Feeding Pets of the Homeless: find locations"), ext(PHF, "Pet Help Finder"), ext(BF_AID, "Best Friends Animal Society: financial aid for pets")],
         "<p>The grant, payment and fundraising groups are those named and linked on the Humane World for Animals list.</p>")}
"""
    URLS.append(page(f"{D}/help.html", "Help paying for pet food and vet bills: pantries, grants and low-cost care | Earth Rules",
                     "Where to get free pet food, help with vet bills, low-cost spay and neuter, and ways to keep your pet when money is tight.",
                     "EARTH RULES · PETS", "Help with pet food and vet bills.", "Free food, grants and lower-cost care.", helpb,
                     crumbs=crumbs(("Help paying", f"{SITE}/{D}/help.html"))))

    # ================================================================ volunteer
    vol = f"""
{nav_row}
<section class="tensec rg-world" aria-labelledby="q-h"><h2 id="q-h">In 10 seconds</h2><p>Shelters and rescues across the country took in about 5.8 million dogs and cats in 2025. Most run on volunteers and donations. Pick a group on <a href="index.html#states">your state&rsquo;s list</a>, call or check its own site, and ask what it needs this week.</p></section>
{sec("v-ways", "peer_support", "Ways to help", checklist([
 ("service_dog", "<strong>Walk dogs.</strong> Dogs in kennels need daily walks and time out. Most shelters train new walkers in one session."),
 ("housing", "<strong>Foster.</strong> A foster home frees a kennel and gets a pet ready for adoption. Shelters usually pay for food and vet care. Short fosters (a weekend, a field trip) count."),
 ("comfort", "<strong>Socialize cats and kittens.</strong> Sitting with shy cats helps them get adopted."),
 ("plane", "<strong>Drive.</strong> Transport volunteers move animals from crowded shelters to places with room, and to vet visits."),
 ("food", "<strong>Give food and supplies.</strong> Ask first: most groups keep a wish list (food brands, litter, cleaning supplies, towels) on their own site."),
 ("camera", "<strong>Use your skills.</strong> Photos, writing, repairs, grant writing and bookkeeping help small rescues a lot."),
 ("dollar", "<strong>Give money.</strong> Each listing on your state page shows whether gifts are tax-deductible and links its public tax filings."),
]))}
{sec("v-ask", "chat_q", "What to ask the shelter", checklist([
 ("chat_q", "What do you need most right now: walkers, fosters, drivers, food or money?"),
 ("calendar", "Is there an orientation, a minimum age, or a set number of hours?"),
 ("idcard", "Is it a county shelter or dog warden (government), or a private nonprofit? Both need help, in different ways."),
]))}
{sec("v-find", "map_pin", "Find a group", checklist([
 ("map_pin", f'<a href="index.html#states">Your state&rsquo;s list</a>: every animal shelter, rescue, pet pantry and service dog charity the IRS lists, with addresses and a map.'),
 ("search", ext(PETFINDER, "Petfinder") + " lists shelters and rescues with pets up for adoption."),
]))}
{sources([ext(SAC, "Shelter Animals Count: 2025 Annual Data Report"), ext(PETFINDER, "Petfinder: shelter and rescue search")])}
"""
    URLS.append(page(f"{D}/volunteer.html", "Volunteer at an animal shelter: walk dogs, foster, drive, donate food | Earth Rules",
                     "Ways to help animal shelters and rescues: dog walking, fostering, cat socializing, transport, food and supply drives, and how to find a group near you.",
                     "EARTH RULES · PETS", "Help shelters and rescues.", "Walk dogs, foster, drive, give food. Here is how to start.", vol,
                     crumbs=crumbs(("Volunteer", f"{SITE}/{D}/volunteer.html"))))

    # ================================================================ needs analysis
    S = SUMMARY["states"]
    def gapnum(c):
        g = BF_GAP.get(c)
        return 25 if g == "<50" else (g or 0)

    have_pop = all(S.get(c, {}).get("population") for c in BF_GAP)
    gap_rows = sorted(BF_GAP, key=lambda c: -gapnum(c))
    top = max(gapnum(c) for c in BF_GAP)
    rows = []
    for c in gap_rows:
        g = BF_GAP[c]
        gtxt = "Reached" if g == 0 else (g if isinstance(g, str) else f"{g:,}")
        bar = f'<span aria-hidden="true" style="display:inline-block;height:12px;border-radius:0 4px 4px 0;background:#17423b;width:{max(2, round(220 * gapnum(c) / top))}px"></span>'
        st = S.get(c, {})
        per = ""
        if st.get("population") and gapnum(c):
            per = f"{gapnum(c) * 100000 / st['population']:.0f}"
        orgs = f"{st['orgs']:,}" if st.get("orgs") else ""
        orgs_per = f"{st['orgs'] * 100000 / st['population']:.1f}" if st.get("orgs") and st.get("population") else ""
        rows.append(f'<tr><th scope="row"><a href="states/{STATES[c]["slug"]}.html">{STATES[c]["name"]}</a></th><td>{gtxt}</td><td>{bar}</td>'
                    f'<td>{per}</td><td>{orgs}</td><td>{orgs_per}</td></tr>')
    irs_note = (f'IRS counts were read {SUMMARY.get("read", "")}; population from the U.S. Census Bureau.'
                if S else "IRS counts per state are being gathered and will fill in the last two columns.")
    total_orgs = sum(v.get("orgs", 0) for v in S.values())
    kinds_total = {}
    for v in S.values():
        for k, n in v.get("kinds", {}).items():
            kinds_total[k] = kinds_total.get(k, 0) + n
    kinds_tbl = ("<table><caption>Animal charities on the IRS list, by kind (all states)</caption><tr><th scope=\"col\">Kind</th><th scope=\"col\">Count</th></tr>"
                 + "".join(f"<tr><td>{KIND_LABEL[k]}</td><td>{n:,}</td></tr>" for k, n in sorted(kinds_total.items(), key=lambda x: -x[1]))
                 + "</table>") if kinds_total else ""
    needs = f"""
{nav_row}
<section class="tensec rg-world" aria-labelledby="q-h"><h2 id="q-h">In 10 seconds</h2><p>In 2025 U.S. shelters and rescues took in about 5.8 million dogs and cats and euthanized about 597,000. Fewer are dying each year, but the need is very uneven: three states (Texas, California and North Carolina) account for more than 40% of the shortfall Best Friends counts, while four states already save 90% or more.</p></section>
{sec("n-q", "chat_q", "The question", "<p>Where are dogs and cats most at risk in shelters, what do shelters and rescues need to save them, and where is help thin? This page puts the public numbers side by side and says plainly what isn&rsquo;t known.</p>")}
{sec("n-nat", "chart", "The national picture, 2025", f'''<table><caption>U.S. shelters and rescues, 2025 (Shelter Animals Count)</caption>
<tr><th scope="col">Measure</th><th scope="col">Dogs</th><th scope="col">Cats</th><th scope="col">Total</th></tr>
<tr><th scope="row">Taken in from the community</th><td>2.8 million</td><td>3 million</td><td>5.8 million</td></tr>
<tr><th scope="row">Adopted</th><td>2 million</td><td>2.2 million</td><td>4.2 million</td></tr>
<tr><th scope="row">Euthanized</th><td>320,000</td><td>277,000</td><td>597,000</td></tr>
<tr><th scope="row">Moved between groups (transfers in)</th><td>717,000</td><td>543,000</td><td>1.26 million</td></tr>
</table>
{checklist([
 ("map_pin", "59% of animals came in as strays, 30% were given up by owners, 11% other ways. Intake fell 2.1% from 2024."),
 ("idcard", "Only 34% of stray dogs and 6% of stray cats went back home to an owner. ID tags and microchips are the cheapest fix there is."),
 ("chart", "Non-live outcomes fell 5% for dogs but rose 4% for cats. 147,000 more animals were still in care at year end than at the start."),
 ("peer_support", "13,471 groups reported: 4,100 shelters and 9,371 rescues. Shelters took in 84% of the animals."),
 ("heart", "Best Friends counts 34,000 fewer dogs and cats killed in 2025 than 2024, and says 68% of shelters now save 90% or more."),
])}''')}
{sec("n-st", "map_pin", "State by state: the gap and the help", f'''<p>Best Friends counts how many more dogs and cats each state&rsquo;s shelters would have had to save in 2025 to reach a 90% save rate. We set that beside how many animal charities the IRS lists in each state. Per 100,000 people lets small and large states be compared.</p>
<div style="overflow-x:auto"><table><caption>Pets that needed saving to reach 90% (Best Friends, 2025 data) and animal charities on the IRS list</caption>
<tr><th scope="col">State</th><th scope="col">More pets to save</th><th scope="col"><span class="sr">Bar chart of the same number</span></th><th scope="col">Per 100,000 people</th><th scope="col">Animal charities (IRS)</th><th scope="col">Charities per 100,000 people</th></tr>
{"".join(rows)}</table></div>
<p class="note">&ldquo;Less than 50&rdquo; is how Best Friends reports the smallest gaps; the bar uses 25. {irs_note} The IRS counts include every registered animal welfare charity, from big shelters to tiny rescues that file a postcard, so they measure how many groups exist, not how much they can do.</p>''')}
{sec("n-kind", "chart", "What kinds of groups exist", (kinds_tbl + f"<p>Total: {total_orgs:,} animal charities. Kinds come from each group&rsquo;s IRS code and name, so some are approximate.</p>") if kinds_total else "<p>The IRS counts by kind are being gathered.</p>")}
{sec("n-need", "wrench", "What shelters need most", checklist([
 ("housing", "<strong>Space.</strong> With more animals in care at year end than at the start, fosters are the fastest way to add room without building anything."),
 ("idcard", "<strong>Getting strays home.</strong> Few stray cats go home. Microchips, ID tags and lost-and-found posting help."),
 ("medical", "<strong>Spay and neuter, and vet care.</strong> Fewer litters means fewer intakes; help with vet bills keeps owned pets out of shelters (30% of intake is owners giving pets up)."),
 ("plane", "<strong>Transport.</strong> 1.26 million animals moved between groups in 2025, often from crowded Southern shelters to places with room."),
 ("peer_support", "<strong>People.</strong> Walkers, fosters, drivers and adopters, most of all in the states at the top of the table."),
]))}
{sec("n-gap", "search", "What isn&rsquo;t known yet", checklist([
 ("no", "There is no public national list of each shelter&rsquo;s capacity, how full it is, or its wish list. Those live on each group&rsquo;s own site and social pages and change daily."),
 ("no", "Shelter Animals Count&rsquo;s 2025 report gives national numbers only; its state and shelter dashboards were not read for this page."),
 ("no", "The IRS list has no phone numbers or websites, includes some small groups that may no longer be active, and misses government shelters and county dog wardens, which are not charities."),
 ("no", "Group kinds are sorted by IRS code and name, so some are approximate. Wildlife groups and zoos are left out on purpose."),
]))}
{sources([ext(SAC, "Shelter Animals Count: 2025 Annual Data Report"), ext(SAC_PR, "ASPCA press release on the 2025 report (February 4, 2026)"),
          ext(BF_STATES, "Best Friends Animal Society: state rankings, 2025 data (April 2, 2026)"), ext(BF_NATION, "Best Friends Animal Society: national 2025 numbers (April 15, 2026)"),
          ext("https://www.irs.gov/charities-non-profits/exempt-organizations-business-master-file-extract-eo-bmf", "IRS: Exempt Organizations Business Master File")]
         + ([ext(SUMMARY["population_source"], "U.S. Census Bureau population")] if SUMMARY.get("population_source") else []),
         "<p>Figures are as each source gives them; we add only the per-person math.</p>")}
"""
    URLS.append(page(f"{D}/needs.html", "Animal shelter needs by state: intake, euthanasia and where help is thin | Earth Rules",
                     "A plain needs analysis of U.S. animal shelters and rescues: 2025 national numbers, how many more pets each state needs to save, how many animal charities each state has, and what is not known.",
                     "EARTH RULES · PETS", "Where shelters need help most.", "The public numbers on shelters and rescues, side by side, state by state.", needs,
                     crumbs=crumbs(("Needs analysis", f"{SITE}/{D}/needs.html"))))

    # ================================================================ veterans
    groups = [
        ("K9s For Warriors", "https://www.k9sforwarriors.org/faq", "Service dogs for veterans of any era with service-connected PTSD, TBI or military sexual trauma. No cost to the veteran (you pay travel). Three weeks of training on campus; the wait is about 18 to 24 months.",
         "114 Camp K9 Road, Ponte Vedra, FL 32081", "(904) 686-1956"),
        ("America's VetDogs", "https://www.vetdogs.org/AV/DogPrograms/getaservicedog.aspx", "Service dogs for honorably discharged veterans of any era, active duty stateside with command approval, and first responders. Free, including travel. Accredited by Assistance Dogs International and the International Guide Dog Federation.",
         "371 East Jericho Turnpike, Smithtown, NY 11787", "(631) 930-9000"),
        ("Canine Companions Veterans Initiative", "https://canine.org/service-dogs/our-dogs/veterans-initiative/", "Service dogs for veterans with service-connected PTSD, physical disabilities or hearing loss. No cost.",
         "", "(866) 224-3647"),
        ("Warrior Canine Connection", "https://warriorcanineconnection.org/how-we-help-warriors/", "Veterans help train service dogs that go to fellow veterans, as part of their own recovery.",
         "14934 Schaeffer Road, Boyds, MD 20841", "(301) 260-1111"),
        ("Patriot PAWS", "https://patriotpaws.org/faqs/", "Service dogs at no cost for veterans with an honorable discharge and a VA disability rating (not only combat). Training in Rockwall, Texas.",
         "254 Ranch Trail, Rockwall, TX 75032", "(972) 772-3282"),
        ("Freedom Service Dogs", "https://freedomservicedogs.org/faqs/", "Free service dogs for veterans and first responders with PTSD or TBI. An honorable discharge and a PTSD diagnosis are needed; a VA rating is not. Two-week class.",
         "7193 S. Dillon Court, Englewood, CO 80112", "(303) 922-6231"),
        ("Paws for Purple Hearts", "https://pawsforpurplehearts.org/our-locations", "Service members and veterans with mobility limits, PTSD or TBI; veterans also help train dogs. Several locations.",
         "250 SE 1st Street, Canyonville, OR 97417", "(844) 700-7297"),
        ("Shelter to Soldier", "https://sheltertosoldier.org/apply", "Shelter dogs trained as psychiatric service dogs for post-9/11 and Gulf War veterans and veterans with military sexual trauma, and as companion dogs for veterans of all eras, Gold Star families and first responders. Southern California only.",
         "3308 Mission Ave., Oceanside, CA 92058", "(760) 870-5338"),
        ("Paws and Stripes", "https://pawsandstripes.org/programs", "Service dogs from rescues for veterans. Applications are closed until spring 2027; free dog manners classes in Albuquerque.",
         "617 Truman Street NE, Albuquerque, NM 87110", "(505) 999-1201"),
    ]
    companions = [
        ("Pets for Vets", "https://petsforvets.com/program", "Matches veterans with shelter dogs and cats, trained for that veteran as companions (not service dogs). Free, with a welcome kit. In the areas it serves."),
        ("Pets for Patriots", "https://petsforpatriots.org/veterans/", "Help adopting a shelter pet for veterans with 190 or more days of service and an honorable discharge who live within 40 miles of a partner shelter: adoption discounts, a $200 pet store gift card and vet discounts. Pets that qualify are adult and special-needs dogs and cats, pets homeless 6 months or more, and dogs 40 pounds and up."),
    ]
    care_while = [
        ("Dogs on Deployment", "https://www.dogsondeployment.org/hero-pet-boarding-network/", "Free volunteer boarding for active duty, Guard and Reserve members with orders, and honorably discharged veterans with 2 or more years of active duty, during deployment, training, a move, or medical leave tied to service. Owners pay food and vet care."),
        ("Operation Foster", "https://operationfoster.org/faqs/", "Free temporary foster homes for military members during deployment, training or a move, and for people with a planned hospital stay. Nationwide; owners bring the pet and pay food and vet care. Formerly PACT for Animals."),
        ("SPCA International, Apollo&rsquo;s Aid", "https://www.spcai.org/our-work/apollos-aid/pcs-assistance-application", "Help paying to ship pets on an overseas military move (including Hawaii, Puerto Rico and Guam) for active duty members. Applications open the 1st to the 7th of each month."),
    ]
    def gcard(n, u, w, a="", ph=""):
        bits = [f"<strong>{ext(u, n)}</strong>", w]
        if a:
            bits.append(a + " · " + directions(a) if not a.upper().startswith("P.O") else a)
        if ph:
            bits.append(tel(ph))
        return "<li>" + "<br>".join(bits) + "</li>"
    vets = f"""
{nav_row}
<section class="tensec rg-world" aria-labelledby="q-h"><h2 id="q-h">In 10 seconds</h2><p>The VA does not give out dogs, but it pays the vet insurance and gear for a service dog from an accredited group if you qualify. Free service dogs, shelter pet adoptions and free boarding during deployment or a hospital stay come from the nonprofits below.</p></section>
{sec("vt-va", "veterans", "What the VA covers", checklist([
 ("yes", "Veterans with a vision, hearing or substantial mobility impairment can get the VA service dog benefit. A mental health condition counts when it is the main cause of the mobility limit."),
 ("idcard", "The dog has to come from a group accredited by Assistance Dogs International (ADI) or the International Guide Dog Federation, with a certificate. The VA does not provide the dog."),
 ("medical", "The VA pays for vet health insurance (premiums, copays and deductibles), the harness and other gear through Prosthetic and Sensory Aids, and travel to get the dog."),
 ("no", "It does not pay for tags, regular food, grooming, boarding, dog walking, nail trims, dental cleaning without sedation, or over-the-counter medicine."),
 ("chat_q", "To apply, ask your VA clinician or mental health provider."),
]) + f'<p class="note">From {ext(VA_DOGS, "VA: service and guide dogs")}, {ext(VA_CFR, "38 CFR 17.148")} and the {ext(VA_FACT, "VA service dog fact sheet")}. The VA page does not cover emotional support animals.</p>')}
{sec("vt-paws", "school", "The PAWS Act pilot", "<p>The PAWS for Veterans Therapy Act (signed August 25, 2021) set up a five-year VA pilot where veterans with PTSD learn to train service dogs. The sites are Anchorage, Asheville, Palo Alto, San Antonio and West Palm Beach. Clinicians at those VA sites decide who takes part.</p>"
 + f'<p class="note">{ext(PAWS_LAW, "Public Law 117-37")}; {ext(PAWS_VA, "VA announcement of the pilot sites (March 30, 2022)")}.</p>')}
{sec("vt-sd", "service_dog", "Free service dogs for veterans", "<p>Each group sets its own rules and waits are long, so apply to more than one. To check whether a group is accredited (which the VA benefit needs), use the " + ext(ADI, "ADI member search") + ", which has a veterans filter.</p>"
 + '<ul class="places" style="list-style:none;padding:0;display:grid;gap:12px">' + "".join(gcard(*g) for g in groups) + "</ul>")}
{sec("vt-adopt", "heart", "Adopting a shelter pet", "<ul>" + "".join(f"<li><strong>{ext(u, n)}</strong>: {w}</li>" for n, u, w in companions) + "</ul>")}
{sec("care", "calendar", "Care for your pet while you deploy or are in the hospital", "<p>The VA has no program to care for a veteran&rsquo;s pet during a hospital stay. These nonprofits fill that gap:</p><ul>"
 + "".join(f"<li><strong>{ext(u, n)}</strong>: {w}</li>" for n, u, w in care_while) + '</ul><p>Also ask your local shelter about short-term foster.</p>')}
{sec("vt-law", "rights_legal", "Your rights with a service dog", f'<p>Service dogs go almost everywhere the public goes; emotional support animals have rights in housing but not in stores or on planes. See <a href="laws.html">service animals and the law</a>.</p>')}
{sec("vt-more", "peer_support", "More for veterans", checklist([
 ("veterans", ext("https://guide.vethomeguard.org/", "Veteran Resource Guide") + ": benefits, county veterans offices and programs in every state."),
 ("cane", ext("https://mobilitytalk.org/", "Mobility Talk") + ": disability and mobility resources, including service animals."),
]))}
{sources([ext(VA_DOGS, "VA: Service and Guide Dogs"), ext(VA_CFR, "38 CFR 17.148"), ext(VA_FACT, "VA Prosthetic and Sensory Aids: service dog fact sheet"),
          ext(VA_HAB, "VA and the Humane Society: Operation Hero-Animal Bond (August 2020)"), ext(PAWS_LAW, "PAWS for Veterans Therapy Act"), ext(PAWS_VA, "VA: PAWS Act pilot sites"),
          ext(ADI_LOOK, "Assistance Dogs International: looking for an assistance dog")]
         + [ext(g[1], g[0]) for g in groups] + [ext(u, n) for n, u, _ in companions + care_while],
         "<p>Each group&rsquo;s rules come from its own site. Groups change rules and waitlists, so check with them before you apply. We list no group&rsquo;s accreditation unless its own page or the ADI search shows it.</p>")}
"""
    URLS.append(page(f"{D}/veterans.html", "Veterans and pets: VA service dog benefit, free service dogs, deployment boarding | Earth Rules",
                     "What the VA pays for a veteran's service dog, the PAWS Act pilot, free service dog programs, help adopting a shelter pet, and free boarding or foster during deployment or a hospital stay.",
                     "EARTH RULES · PETS · VETERANS", "Veterans and their pets.", "Service dogs, adopting a pet, and care for your pet while you&rsquo;re away.", vets,
                     crumbs=crumbs(("Veterans", f"{SITE}/{D}/veterans.html"))))

    # ================================================================ laws
    laws = f"""
{nav_row}
<section class="tensec rg-world" aria-labelledby="q-h"><h2 id="q-h">In 10 seconds</h2><p>A <strong>service animal</strong> is a dog trained to do a task for a person with a disability, and it can go nearly anywhere. An <strong>emotional support animal</strong> comforts by being there; it has rights in housing, not in stores, restaurants or on planes.</p></section>
{sec("l-tbl", "rights_legal", "Side by side", '''<div style="overflow-x:auto"><table><caption>Service animals, emotional support animals and pets under federal law</caption>
<tr><th scope="col">Where</th><th scope="col">Service dog</th><th scope="col">Emotional support animal</th><th scope="col">Pet</th></tr>
<tr><th scope="row">Stores, restaurants, public places (ADA)</th><td>Yes</td><td>No</td><td>Only where allowed</td></tr>
<tr><th scope="row">Housing, including &ldquo;no pets&rdquo; buildings (Fair Housing Act)</th><td>Yes</td><td>Yes, as an assistance animal</td><td>Landlord&rsquo;s rules</td></tr>
<tr><th scope="row">Airline cabin (Air Carrier Access Act)</th><td>Yes, with DOT forms</td><td>No, treated as a pet</td><td>Airline&rsquo;s pet rules</td></tr>
</table></div>''')}
{sec("l-ada", "service_dog", "Service animals in public (ADA)", checklist([
 ("service_dog", "A service animal is a dog individually trained to do work or a task directly related to a person&rsquo;s disability. Trained miniature horses may also be allowed."),
 ("chat_q", "When it isn&rsquo;t obvious, staff may ask only two things: is the dog needed because of a disability, and what task is it trained to do. They can&rsquo;t ask about the disability or ask for papers or a demonstration."),
 ("idcard", "No special ID card or training papers can be required."),
 ("no", "A dog can be asked to leave only if it is out of control and the handler doesn&rsquo;t fix it, or it isn&rsquo;t housebroken. The person must still be offered service without the dog."),
 ("dollar", "No pet fees or deposits for a service animal, though a business can charge for damage if it charges other customers for damage."),
]) + f'<p class="note">From {ext(ADA, "ADA.gov: service animals")}.</p>')}
{sec("housing", "housing", "Assistance animals in housing (HUD)", checklist([
 ("housing", "The Fair Housing Act covers service animals and other assistance animals, including emotional support animals, even in buildings that don&rsquo;t allow pets."),
 ("document", "When the need isn&rsquo;t obvious, a housing provider may ask for reliable documentation, such as a note from your own health care professional."),
 ("no", "HUD warns that certificates and registrations sold online are not, by themselves, enough to show a disability-related need."),
]) + f'<p class="note">From HUD&rsquo;s {ext(HUD, "assistance animal guidance announcement (January 28, 2020)")}.</p>')}
{sec("l-air", "plane", "Flying (DOT)", checklist([
 ("service_dog", "Airlines must take trained service dogs of any breed, including psychiatric service dogs."),
 ("no", "Emotional support animals are not service animals for flights; airlines can treat them as pets."),
 ("document", "Airlines may ask for the DOT service animal form on health, behavior and training, and a relief form for flights of 8 hours or more."),
]) + f'<p class="note">From {ext(DOT, "DOT: service animals")} (page updated September 25, 2025).</p>')}
{sec("ohio", "idcard", "Ohio dog law", checklist([
 ("calendar", "Register your dog with the county auditor between December 1 and January 31 for a one-year, three-year or permanent registration. State law sets $2 a year or $20 permanent; counties may charge more for dogs that aren&rsquo;t spayed or neutered. (R.C. 955.02, as renumbered March 20, 2026.)"),
 ("service_dog", "Assistance dogs get free permanent registration (R.C. 955.021)."),
 ("shield", "Each county appoints a dog warden (R.C. 955.12) and must keep a dog shelter or contract with one (R.C. 955.15)."),
 ("clock", "A picked-up dog is held at least 3 days, or 14 days if it is registered and the owner couldn&rsquo;t be reached, before it can be adopted or given to an assistance dog group (R.C. 955.16)."),
]) + f'<p class="note">From the {ext(ORC955, "Ohio Revised Code, Chapter 955")}. Your county auditor and dog warden have local fees and hours.</p>')}
{sources([ext(ADA, "ADA.gov: ADA Requirements: Service Animals"), ext(HUD, "HUD No. 20-013: assistance animal notice (January 28, 2020)"),
          ext(DOT, "U.S. Department of Transportation: service animals"), ext(ORC955, "Ohio Revised Code Chapter 955")],
         "<p>This is general information, not legal advice. HUD&rsquo;s full notice (a PDF) could not be opened on the check date; the summary above is from HUD&rsquo;s announcement of it.</p>")}
"""
    URLS.append(page(f"{D}/laws.html", "Service dogs vs emotional support animals: ADA, housing, flying and Ohio dog law | Earth Rules",
                     "Plain rules for service animals and emotional support animals under the ADA, the Fair Housing Act and airline rules, plus Ohio dog registration and dog warden law.",
                     "EARTH RULES · PETS", "Service animals and the law.", "Where a service dog, an emotional support animal and a pet can go.", laws,
                     crumbs=crumbs(("Service animals and the law", f"{SITE}/{D}/laws.html"))))

    # ================================================================ state directories
    css = """<link rel="stylesheet" href="{P}assets/vendor/leaflet.css"><link rel="stylesheet" href="{P}assets/vendor/markercluster.css">
<style>#pt-map{height:440px;border-radius:12px;border:1px solid var(--line);margin:10px 0}.oc-f{display:flex;flex-wrap:wrap;gap:12px;align-items:end}
.oc-f label{display:flex;flex-direction:column;font-weight:600;gap:4px}.oc-f select,.oc-f input{min-height:44px;font-size:17px;padding:6px 10px;border:2px solid #4a5568;border-radius:8px;background:#fff;color:var(--ink)}
ul.places{list-style:none;padding:0;display:grid;gap:12px}.pl{background:#fff;border:1px solid var(--line);border-left:5px solid #0f6b6b;border-radius:10px;padding:12px 16px}
.pl h3{margin:2px 0 4px;font-size:1.1em}.pl p{margin:3px 0}.pk{font-size:14px;letter-spacing:.5px;text-transform:uppercase;color:#0f6b6b;font-weight:700}.ps{font-size:15px;color:var(--muted)}</style>"""
    js = '<script src="{P}assets/vendor/leaflet.js" defer></script><script src="{P}assets/vendor/leaflet.markercluster.js" defer></script><script src="{P}assets/pets-map.js" defer></script>'

    def org_card(r):
        name = nice(r.get("NAME", ""))
        ein = r.get("EIN", "")
        street, city, st, z = r.get("STREET", ""), r.get("CITY", ""), r.get("STATE", ""), r.get("ZIP", "")
        addr = ", ".join(x for x in [nice(street), nice(city), st + (" " + z[:5] if z else "")] if x.strip())
        kind = r.get("_kind", "other")
        sub = r.get("SUBSECTION", "")
        status = ("501(c)(3) charity; gifts are tax-deductible" if sub == "03" and r.get("DEDUCTIBILITY") == "1"
                  else f"Tax-exempt under 501(c)({int(sub)})" if sub.isdigit() else "Tax-exempt")
        bits = [f'<span class="pk">{KIND_LABEL[kind]}</span>', f"<h3>{esc(name)}</h3>"]
        line = esc(addr)
        if street and not POBOX.search(street):
            line += " · " + directions(f"{street}, {city}, {st} {z[:5]}")
        bits.append(f"<p>{line}</p>")
        facts = [status]
        if r.get("RULING", "")[:4].isdigit():
            facts.append(f"exempt since {r['RULING'][:4]}")
        rev = money(r.get("REVENUE_AMT"))
        if rev and r.get("TAX_PERIOD", "")[:4].isdigit():
            facts.append(f"revenue {rev} on its {r['TAX_PERIOD'][:4]} return")
        facts.append(f"EIN {ein[:2]}-{ein[2:]}" if len(ein) == 9 else f"EIN {esc(ein)}")
        bits.append(f"<p>{esc('; '.join(facts))}.</p>")
        bits.append(f'<p class="ps">{ext("https://projects.propublica.org/nonprofits/organizations/" + ein, "Tax filings")} · '
                    f'{ext("https://www.google.com/search?q=" + quote_plus(name + " " + nice(city) + " " + st), "Find its website")} · '
                    f'Source: {ext(r.get("_source", ""), "IRS Business Master File")}, read {esc(r.get("_read", ""))}.</p>')
        text = (name + " " + city).lower()
        return (f'<li class="pl" id="e{esc(ein)}" data-kind="{kind}" data-text="{esc(text)}">' + "".join(bits) + "</li>")

    for c, v in STATES.items():
        n, s = v["name"], v["slug"]
        orgs = load_orgs(c)
        g = BF_GAP.get(c)
        gap_txt = ("Its shelters saved 90% or more of their dogs and cats in 2025, the line Best Friends calls no-kill." if g == 0
                   else f"Best Friends counts <strong>{g if isinstance(g, str) else f'{g:,}'}</strong> more dogs and cats that {n}&rsquo;s shelters would have had to save in 2025 to reach a 90% save rate.")
        kinds = {}
        for r in orgs:
            kinds[r.get("_kind", "other")] = kinds.get(r.get("_kind", "other"), 0) + 1
        pins = [{"id": "e" + r["EIN"], "n": nice(r.get("NAME", "")), "lat": r["_geo"]["lat"], "lon": r["_geo"]["lon"],
                 "a": ", ".join(x for x in [nice(r.get("STREET", "")), nice(r.get("CITY", ""))] if x), "k": r.get("_kind", "other")}
                for r in orgs if r.get("_geo", {}).get("lat") is not None]
        if orgs:
            opts = "".join(f'<option value="{k}">{KIND_LABEL[k]} ({kinds[k]:,})</option>' for k in sorted(kinds, key=lambda k: -kinds[k]))
            summary_line = ", ".join(f"{kinds[k]:,} {KIND_LABEL[k].lower()}" for k in sorted(kinds, key=lambda k: -kinds[k])[:4])
            directory = f"""{css}
<section aria-labelledby="st-m"><h2 id="st-m">{ic("map_pin")} Map</h2>
<p>{f"The map shows {len(pins):,} group{'' if len(pins) == 1 else 's'} with a street address. Post office boxes are listed but not pinned." if pins else "Map pins are being added."} The list below works without the map.</p>
<div id="pt-map" role="region" aria-label="Map of the groups listed below"></div>
<script type="application/json" id="pt-pins">{json.dumps(pins, ensure_ascii=False).replace("</", "<\\/")}</script></section>
<section aria-labelledby="st-d"><h2 id="st-d">{ic("search")} Every animal charity in {n}</h2>
<p>{len(orgs):,} groups: {summary_line} and more. Call or check a group&rsquo;s own site before you visit; many small rescues have no public building.</p>
<form class="oc-f" onsubmit="return false"><label>Kind<select id="f-kind"><option value="">All kinds</option>{opts}</select></label>
<label>Name or city<input id="f-q" type="search" autocomplete="off"></label></form>
<p id="pt-count" role="status" aria-live="polite">{len(orgs):,} groups</p>
<ul class="places">{"".join(org_card(r) for r in orgs)}</ul></section>
{js}"""
        else:
            directory = sec("st-d", "search", f"Animal charities in {n}",
                            f"<p>The list of every animal shelter, rescue and pet help charity in {n} is being built from the IRS file. Until then, "
                            + ext(PETFINDER, "search shelters and rescues on Petfinder") + ".</p>")
        local = ""
        if c == "OH":
            local = sec("st-oh", "shield", "County dog wardens and shelters",
                        '<p>Every Ohio county has a dog warden and a county dog shelter (or a contract with one). Stray dogs go there first, and dog licenses are sold by the county auditor. See <a href="../laws.html#ohio">Ohio dog law</a>. County shelters are government offices, so they are not on the IRS charity list below; search your county&rsquo;s website for its dog warden.</p>')
        vets = [g for g in groups if f", {c} " in g[3]]
        vet_html = ("<ul>" + "".join(f"<li><strong>{ext(g[1], g[0])}</strong>, {g[3]}</li>" for g in vets) + "</ul>") if vets else ""
        body = f"""
{nav_row.replace('href="', 'href="../')}
{sec("st-g", "chart", f"How {n}&rsquo;s shelters are doing", f"<p>{gap_txt} {ext(BF_STATES, 'Best Friends, 2025 data')}.</p><p>See <a href=\"../needs.html\">all states side by side</a>.</p>")}
{sec("st-h", "peer_support", "How to help here", checklist([
 ("service_dog", 'Pick a shelter or rescue below and ask what it needs: dog walkers, fosters, drivers, food or money. <a href="../volunteer.html">More ways to help</a>.'),
 ("food", 'Need pet food or help with a vet bill? Look for pet food pantries in the list, and see <a href="../help.html">help paying</a>.'),
 ("veterans", '<a href="../veterans.html">Veterans and pets</a>: VA service dog benefit, free service dogs and free boarding during deployment.' + (f" Veteran service dog programs based in {n}:" + vet_html if vet_html else "")),
]))}
{local}
{directory}
<section aria-labelledby="st-c"><h2 id="st-c">{ic("chat_q")} Missing a group, or something wrong?</h2>{corrections}</section>
{sources([ext(BF_STATES, "Best Friends Animal Society: state rankings (April 2, 2026)")]
         + ([ext(orgs[0]["_source"], f"IRS Exempt Organizations Business Master File, {n}")] if orgs else [])
         + ([ext(ORC955, "Ohio Revised Code Chapter 955")] if c == "OH" else []),
         "<p>The list is every charity on the IRS file for this state whose IRS code is animal welfare (wildlife groups and zoos left out), plus groups whose names say they are a shelter, rescue, humane society, pet pantry, or service dog group. Kinds are sorted by code and name. Map pins are placed by the U.S. Census Bureau geocoder from the street address the IRS has on file; that may be a mailing or office address, not a shelter building.</p>")}
"""
        URLS.append(page(f"{D}/states/{s}.html", f"{n} animal shelters, rescues and pet food pantries: full list and map | Earth Rules",
                         f"Every animal shelter, rescue, humane society, pet food pantry and service dog charity in {n} from the IRS list, with addresses, a map, and how many more pets {n}'s shelters need to save.",
                         f"EARTH RULES · PETS · {n.upper()}", f"Shelters and rescues in {n}.",
                         "Every animal charity in the state, where to help, and where to get help.", body,
                         crumbs=crumbs((n, f"{SITE}/{D}/states/{s}.html"))))

    # ================================================================ hub
    pills = '<div class="finder">' + "".join(f'<a href="states/{v["slug"]}.html">{ic("map_pin")}<span>{v["name"]}</span></a>' for v in STATES.values()) + "</div>"
    hub = f"""
<section class="tensec rg-world" aria-labelledby="q-h"><h2 id="q-h">In 10 seconds</h2><p>Need help with your pet? See <a href="help.html">pet food and vet bills</a>. Want to help? Find <a href="#states">shelters and rescues in your state</a> and ask what they need. Veteran? See <a href="veterans.html">veterans and pets</a>.</p></section>
{sec("p-go", "bigarrow", "Start here", tiles([
 ("care.html", "heart", "Care for a dog or cat", "Feeding, vet, litter", "tile-blue"),
 ("help.html", "food", "Help paying", "Food, vet bills", ""),
 ("volunteer.html", "peer_support", "Volunteer", "Walk, foster, drive", ""),
 ("veterans.html", "veterans", "Veterans and pets", "Service dogs, boarding", ""),
 ("laws.html", "rights_legal", "Service animals and the law", "ADA, housing, flying", ""),
 ("needs.html", "chart", "Where help is needed", "State by state", ""),
]))}
<section aria-labelledby="states" id="states"><h2 id="states">{ic("map_pin")} Shelters and rescues in your state</h2>
<p class="lead2">Every animal shelter, rescue, humane society, pet food pantry and service dog charity, with a map.</p>{statemap("../")}
<details><summary>All states as a list</summary>{pills}</details></section>
{sec("p-num", "chart", "The numbers", checklist([
 ("chart", "U.S. shelters and rescues took in about 5.8 million dogs and cats in 2025 and found homes for 4.2 million."),
 ("heart", "About 597,000 were euthanized, fewer than the year before. Texas, California and North Carolina have the biggest gaps."),
 ("idcard", "Only 6% of stray cats and 34% of stray dogs went back home. An ID tag and microchip make the difference."),
]) + '<p><a href="needs.html">See the full needs analysis</a>.</p>')}
{sec("p-you", "peer_support", "Guides made for who you are", checklist([
 ("veterans", f'<a href="veterans.html">Veterans and pets</a>, and the {ext("https://guide.vethomeguard.org/", "Veteran Resource Guide")} for veterans and families.'),
 ("cane", f'People with disabilities: <a href="laws.html">service animals and the law</a>, and {ext("https://mobilitytalk.org/", "Mobility Talk")}.'),
 ("children", f'Families and moms: {ext("https://www.yogamomtalk.com/", "Yoga Mom Talk")}.'),
 ("service_dog", 'Short basics: <a href="../pets.html">Pets</a> (costs, poison foods, disasters) and <a href="../adoption-fostering.html">adoption and fostering</a>.'),
]))}
{sources([ext(SAC, "Shelter Animals Count: 2025 Annual Data Report"), ext(BF_STATES, "Best Friends Animal Society: state rankings"),
          ext("https://www.irs.gov/charities-non-profits/exempt-organizations-business-master-file-extract-eo-bmf", "IRS: Exempt Organizations Business Master File")],
         "<p>Every page in this guide links its sources. " + corrections[3:])}
"""
    URLS.append(page(f"{D}/index.html", "Pet guide: dog and cat care, shelters and rescues in every state, pet food help, veterans | Earth Rules",
                     "A free pet guide: caring for dogs and cats, help paying for pet food and vet bills, every animal shelter and rescue charity by state with a map, ways to volunteer, a needs analysis and a section for veterans.",
                     "EARTH RULES · PETS", "The pet guide.",
                     "Caring for pets, getting help, and helping the shelters and rescues near you.", hub,
                     crumbs=[("Earth Rules", SITE + "/"), ("Pets", f"{SITE}/{D}/index.html")]))
