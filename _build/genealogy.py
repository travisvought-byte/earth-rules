"""Family history (genealogy): Ed and Eunice's genealogy guide. Owner direction, December 11, 2026: a genealogy
directory with every resource people could need, plus lessons that show people how to do it, so everybody can take
part in knowing their family record. Named for Ed and Eunice Vought, Travis's parents, who have done family history
for years. Their own material goes in the section marked for it; nothing here is written in their voice.

Pages: genealogy/index.html (hub), genealogy/<lesson>.html (lessons in order), genealogy/records.html (record sources,
free and paid), genealogy/places.html (libraries, archives and research rooms with full addresses),
genealogy/world.html (research by country) and genealogy/states/<state>.html (one page per state and DC).

State data lives in genealogy_states.json (see its _about line for the sources). Every other link was read on the
date below unless the sources note on that page says otherwise. Imported by build.py."""
import json
import os
from urllib.parse import quote_plus

CHECKED_ON = "December 11, 2026"
SITE = "https://earthrules.org"
D = "genealogy"
DATA = json.load(open(os.path.join(os.path.dirname(__file__), "genealogy_states.json")))
STATES = DATA["states"]
BOOKS = "https://voughtbooks.com/"
NINA = "Nina&#39;s Map"

# Tile-grid map of the states: (code, row, column). Rough geography, so people can find their state at a glance.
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

# ---------------------------------------------------------------- places
# Research rooms with a street address, from each place's own page (or the National Archives' locations page for its
# own centers), read on CHECKED_ON. (name, state code, address, phone, url, what it holds, hours or note)
NARA_LOC = "https://www.archives.gov/locations"
PLACES = [
    ("FamilySearch Library", "UT", "35 North West Temple Street, Salt Lake City, UT 84150", "(801) 240-6996",
     "https://www.familysearch.org/en/library/", "The largest genealogy library in the world, free and open to everyone. Free one-on-one help in person and online.",
     "The building is under construction and may close on short notice; check its hours page before you go."),
    ("The Genealogy Center, Allen County Public Library", "IN", "900 Library Plaza, Fort Wayne, IN 46802", "(260) 421-1225",
     "https://acpl.lib.in.us/genealogy/plan-your-visit", "One of the largest public genealogy collections in the country. Free. Email Genealogy@ACPL.Info; mail to P.O. Box 2270, Fort Wayne, IN 46801.",
     "Monday to Thursday 9 to 9, Friday and Saturday 9 to 6, Sunday noon to 5."),
    ("Midwest Genealogy Center, Mid-Continent Public Library", "MO", "3440 South Lee's Summit Road, Independence, MO 64055-1923", "(816) 252-7228",
     "https://askus.mymcpl.org/faq/259628", "A large public genealogy library run by Mid-Continent Public Library.", ""),
    ("Ohio Genealogical Society Library", "OH", "611 State Route 97 West, Bellville, OH 44813-8813", "(419) 886-1903",
     "https://www.ogs.org/visit-the-library/", "Ohio's statewide genealogy society and library, also a FamilySearch affiliate library.", ""),
    ("DAR Library", "DC", "1776 D Street NW, Washington, DC 20006", "",
     "https://www.dar.org/national-society/faq/library", "Daughters of the American Revolution library, free to the public. Strong on colonial and Revolutionary War families.",
     "Monday to Friday 8:30 to 4, Saturday 9 to 5, closed on federal holidays."),
    ("Library of Congress, Main Reading Room", "DC", "10 First Street SE, Thomas Jefferson Building, LJ 100, Washington, DC 20540-4810", "(202) 707-3399",
     "https://www.loc.gov/rr/main/address.html", "The national library: family histories, local histories, city directories and newspapers.", ""),
    ("National Archives Building", "DC", "700 Pennsylvania Avenue NW, Washington, DC 20408", "1-866-272-6272", "https://www.archives.gov/dc",
     "Federal records: census, military, immigration, land and more.", ""),
    ("National Archives at College Park", "MD", "8601 Adelphi Road, College Park, MD 20740-6001", "1-866-272-6272", "https://www.archives.gov/college-park",
     "Federal records from the 1900s on, plus maps, photographs and film.", ""),
    ("National Archives at Atlanta", "GA", "5780 Jonesboro Road, Morrow, GA 30260", "1-866-272-6272", "https://www.archives.gov/atlanta",
     "Federal records from the Southeast.", ""),
    ("National Archives at Boston", "MA", "Frederick C. Murphy Federal Center, Waltham, MA 02452-6399", "1-866-272-6272", "https://www.archives.gov/boston",
     "Federal records from New England.", ""),
    ("National Archives at Chicago", "IL", "7358 South Pulaski Road, Chicago, IL 60629-5898", "1-866-272-6272", "https://www.archives.gov/chicago",
     "Federal records from the Great Lakes states, Ohio included.", ""),
    ("National Archives at Denver", "CO", "17101 Huron Street, Broomfield, CO 80023-8909", "1-866-272-6272", "https://www.archives.gov/denver",
     "Federal records from the Rocky Mountain states.", ""),
    ("National Archives at Fort Worth", "TX", "1400 John Burgess Drive, Fort Worth, TX 76140", "1-866-272-6272", "https://www.archives.gov/fort-worth",
     "Federal records from the South Central states, including many tribal records.", ""),
    ("National Archives at Kansas City", "MO", "400 West Pershing Road, Kansas City, MO 64108", "1-866-272-6272", "https://www.archives.gov/kansas-city",
     "Federal records from the central Plains states.", ""),
    ("National Archives at Philadelphia", "PA", "14700 Townsend Road, Philadelphia, PA 19154-1096", "1-866-272-6272", "https://www.archives.gov/philadelphia",
     "Federal records from the Mid-Atlantic states.", ""),
    ("National Archives at Riverside", "CA", "23123 Cajalco Road, Perris, CA 92570", "1-866-272-6272", "https://www.archives.gov/riverside",
     "Federal records from Southern California, Arizona and southern Nevada.", ""),
    ("National Archives at San Francisco", "CA", "Leo J. Ryan Federal Building, 1000 Commodore Drive, San Bruno, CA 94066-2350", "1-866-272-6272",
     "https://www.archives.gov/san-francisco", "Federal records from Northern California, Hawaii and the Pacific.", ""),
    ("National Archives at Seattle", "WA", "6125 Sand Point Way NE, Seattle, WA 98115-7999", "1-866-272-6272", "https://www.archives.gov/seattle",
     "Federal records from the Pacific Northwest and Alaska.", ""),
    ("National Archives at St. Louis", "MO", "1 Archives Drive, St. Louis, MO 63138", "1-866-272-6272", "https://www.archives.gov/st-louis",
     "Archival military and civilian personnel files.", ""),
    ("National Personnel Records Center (military)", "MO", "1 Archives Drive, Spanish Lake, MO 63138", "1-866-272-6272",
     "https://www.archives.gov/personnel-records-center", "Service records of people who served in the 1900s and later.", ""),
    ("National Personnel Records Center (civilian)", "IL", "1411 Boulder Boulevard, Valmeyer, IL 62295", "1-866-272-6272",
     "https://www.archives.gov/personnel-records-center", "Personnel files of former federal civilian employees.", ""),
]

# ---------------------------------------------------------------- record sources
# (anchor, icon, heading, intro, [(name, url, what, cost)]). cost: free, account (free with a free account),
# paid (subscription; many libraries and FamilySearch centers let you use it free on their computers).
RECORDS = [
    ("start", "search", "Start with these", "Three free places cover most of what a beginner needs.", [
        ("FamilySearch", "https://www.familysearch.org/", "billions of free records from around the world, a shared family tree, and the Research Wiki. Run by The Church of Jesus Christ of Latter-day Saints and free to everyone.", "account"),
        ("National Archives: genealogy", "https://www.archives.gov/research/genealogy", "the U.S. government's own records about people: census, military, immigration, land and more.", "free"),
        ("FamilySearch Research Wiki", "https://www.familysearch.org/en/wiki/Main_Page", "a how-to guide for every state, county and country: which records exist and where they are.", "free"),
    ]),
    ("census", "chart", "Census", "Every ten years since 1790. The best way to find a whole household at once.", [
        ("National Archives: census records", "https://www.archives.gov/research/census", "every census from 1790 to 1950, with guides to each year.", "free"),
        ("1950 Census website", "https://1950census.archives.gov/", "the 1950 census, free and searchable by name, released April 1, 2022.", "free"),
        ("FamilySearch: United States census", "https://www.familysearch.org/en/wiki/United_States_Census", "how to use each census year, with free indexes.", "account"),
    ]),
    ("vital", "document", "Birth, marriage and death", "The records that tie each generation to the next.", [
        ("CDC: Where to Write for Vital Records", "https://www.cdc.gov/nchs/w2w/index.htm", "the office that holds birth, death, marriage and divorce records in every state and territory. Your state page links straight to yours.", "free"),
        ("Social Security: request an application (SS-5)", "https://www.ssa.gov/foia/", "a person's original Social Security application often names their parents. Request it through Social Security's records request page.", "paid"),
    ]),
    ("military", "veterans", "Military", "Service records, pensions and graves.", [
        ("National Archives: military service records", "https://www.archives.gov/veterans/military-service-records", "request a veteran's file. Open to the public 62 years after the person left the military; veterans and next of kin can ask sooner.", "free"),
        ("VA Nationwide Gravesite Locator", "https://gravelocator.cem.va.gov/", "veterans and family buried in national and many state veterans cemeteries.", "free"),
        ("American Battle Monuments Commission", "https://www.abmc.gov/", "Americans buried or memorialized overseas, mostly from the World Wars.", "free"),
        ("Fold3", "https://www.fold3.com/", "digitized military records of every era, including Civil War pensions.", "paid"),
    ]),
    ("immigration", "plane", "Immigration and citizenship", "Ship lists, border crossings and naturalization papers.", [
        ("National Archives: immigration records", "https://www.archives.gov/research/immigration", "passenger lists and border crossings, with a guide by port and year.", "free"),
        ("National Archives: naturalization records", "https://www.archives.gov/research/naturalization", "citizenship papers, and which court or agency kept them.", "free"),
        ("Ellis Island passenger search", "https://heritage.statueofliberty.org/", "ship lists for arrivals at the Port of New York, Ellis Island included, from the Statue of Liberty-Ellis Island Foundation.", "account"),
        ("USCIS Genealogy Program", "https://www.uscis.gov/records/genealogy", "immigration files on people who have died, such as naturalization certificates and alien files. There is a fee.", "paid"),
    ]),
    ("land", "map_pin", "Land, courts and wills", "Deeds and wills name family members, sometimes every child.", [
        ("BLM General Land Office Records", "https://glorecords.blm.gov/", "federal land patents: the first deed for land in 30 western and midwestern states, Ohio included.", "free"),
        ("FamilySearch: probate and land by county", "https://www.familysearch.org/en/wiki/Main_Page", "search the Wiki for your county to see which court kept wills and deeds, and which are online.", "free"),
    ]),
    ("graves", "heart", "Cemeteries and obituaries", "Stones, burial records and death notices.", [
        ("Find a Grave", "https://www.findagrave.com/", "photos and transcriptions of grave markers, added by volunteers.", "free"),
        ("BillionGraves", "https://billiongraves.com/", "GPS-tagged photos of headstones, added by volunteers.", "free"),
    ]),
    ("papers", "book", "Newspapers and books", "Birth notices, weddings, obituaries and town news.", [
        ("Chronicling America (Library of Congress)", "https://chroniclingamerica.loc.gov/", "millions of free historic newspaper pages from every state.", "free"),
        ("Google News Archive", "https://news.google.com/newspapers", "scanned back issues of many newspapers.", "free"),
        ("Internet Archive", "https://archive.org/", "free scanned books: county histories, family histories and city directories.", "free"),
        ("HathiTrust Digital Library", "https://www.hathitrust.org/", "millions of scanned books from university libraries.", "free"),
        ("Digital Public Library of America", "https://dp.la/", "one search across libraries, archives and museums.", "free"),
        ("Newspapers.com", "https://www.newspapers.com/", "a large paid newspaper archive.", "paid"),
        ("GenealogyBank", "https://www.genealogybank.com/", "newspapers and obituaries.", "paid"),
    ]),
    ("trees", "peer_support", "Big record sites and shared trees", "Paid sites have more indexed records. Many libraries offer them free.", [
        ("Ancestry", "https://www.ancestry.com/", "the largest paid record site. Libraries often offer Ancestry Library Edition free inside the library.", "paid"),
        ("MyHeritage", "https://www.myheritage.com/", "strong on European records.", "paid"),
        ("Findmypast", "https://www.findmypast.com/", "strong on British and Irish records.", "paid"),
        ("WikiTree", "https://www.wikitree.com/", "one free shared tree, built with sources by volunteers.", "free"),
        ("USGenWeb Project", "https://usgenweb.org/", "free volunteer pages for every state and county.", "free"),
        ("Cyndi's List", "https://www.cyndislist.com/", "a huge categorized list of genealogy links.", "free"),
    ]),
    ("help", "chat_q", "Free help from people", "You don't have to figure it out alone.", [
        ("FamilySearch: free one-on-one help", "https://www.familysearch.org/en/library/genealogy-help", "free virtual consultations with FamilySearch Library staff and volunteers.", "free"),
        ("FamilySearch learning resources", "https://www.familysearch.org/en/library/learning-resources", "free classes and webinars, beginner to expert.", "free"),
        ("FamilySearch centers near you", "https://locations.familysearch.org/en/us", "thousands of free FamilySearch centers and affiliate libraries, with volunteers and free use of paid sites.", "free"),
        ("National Genealogical Society", "https://www.ngsgenealogy.org/", "the national membership society: courses, standards and conferences.", "paid"),
        ("Board for Certification of Genealogists", "https://bcgcertification.org/", "certified professional genealogists, and the research standards they follow.", "free"),
    ]),
]
COST = {"free": ("yes", "Free"), "account": ("idcard", "Free with a free account"), "paid": ("dollar", "Costs money")}

# ---------------------------------------------------------------- DNA tests
DNA = [
    ("Autosomal DNA", "Both sides of your family, about the last five or six generations.",
     "Finds cousins on any line and gives an ethnicity estimate. Most people should start here.",
     "AncestryDNA, 23andMe, MyHeritage DNA, FamilyTreeDNA (Family Finder), Living DNA"),
    ("Y-DNA", "Your father's father's father's line, straight back.",
     "Only people with a Y chromosome (usually men) can take it. Good for surname studies.", "FamilyTreeDNA"),
    ("Mitochondrial DNA (mtDNA)", "Your mother's mother's mother's line, straight back.",
     "Anyone can take it. It changes slowly, so matches can be very far back.", "FamilyTreeDNA"),
    ("X-DNA", "Some of your mother's side, and for men, only the mother's side.",
     "Comes free with most autosomal tests. Helps narrow which line a match is on.", "Shown by some autosomal tests"),
]
DNA_SITES = [("AncestryDNA", "https://www.ancestry.com/dna/"), ("23andMe", "https://www.23andme.com/"),
             ("MyHeritage DNA", "https://www.myheritage.com/dna"), ("FamilyTreeDNA", "https://www.familytreedna.com/"),
             ("Living DNA", "https://livingdna.com/"), ("GEDmatch (free upload and compare)", "https://www.gedmatch.com/"),
             ("ISOGG Wiki: free DNA lessons", "https://isogg.org/wiki/")]

# ---------------------------------------------------------------- world
# (region, [(country, FamilySearch Research Wiki page name, national archive name, url)]). Country guides use the
# Wiki's page names; archives are listed only where we were sure of the official site.
WORLD = [
    ("North America and the Caribbean", [
        ("Canada", "Canada_Genealogy", "Library and Archives Canada", "https://www.bac-lac.gc.ca/eng/"),
        ("Mexico", "Mexico_Genealogy", "Archivo General de la Nación", "https://www.gob.mx/agn"),
        ("Cuba", "Cuba_Genealogy", "", ""), ("Dominican Republic", "Dominican_Republic_Genealogy", "", ""),
        ("Haiti", "Haiti_Genealogy", "", ""), ("Jamaica", "Jamaica_Genealogy", "", ""),
        ("Puerto Rico", "Puerto_Rico_Genealogy", "", ""), ("Guatemala", "Guatemala_Genealogy", "", ""),
        ("El Salvador", "El_Salvador_Genealogy", "", ""), ("Honduras", "Honduras_Genealogy", "", ""),
        ("Nicaragua", "Nicaragua_Genealogy", "", ""), ("Costa Rica", "Costa_Rica_Genealogy", "", ""),
        ("Panama", "Panama_Genealogy", "", ""), ("Trinidad and Tobago", "Trinidad_and_Tobago_Genealogy", "", ""),
        ("Barbados", "Barbados_Genealogy", "", ""),
    ]),
    ("South America", [
        ("Argentina", "Argentina_Genealogy", "", ""), ("Brazil", "Brazil_Genealogy", "", ""),
        ("Chile", "Chile_Genealogy", "", ""), ("Colombia", "Colombia_Genealogy", "", ""),
        ("Ecuador", "Ecuador_Genealogy", "", ""), ("Peru", "Peru_Genealogy", "", ""),
        ("Venezuela", "Venezuela_Genealogy", "", ""), ("Uruguay", "Uruguay_Genealogy", "", ""),
        ("Bolivia", "Bolivia_Genealogy", "", ""), ("Paraguay", "Paraguay_Genealogy", "", ""),
    ]),
    ("British Isles", [
        ("England", "England_Genealogy", "The National Archives (UK)", "https://www.nationalarchives.gov.uk/"),
        ("Scotland", "Scotland_Genealogy", "ScotlandsPeople", "https://www.scotlandspeople.gov.uk/"),
        ("Wales", "Wales_Genealogy", "The National Archives (UK)", "https://www.nationalarchives.gov.uk/"),
        ("Ireland", "Ireland_Genealogy", "National Archives of Ireland", "https://www.nationalarchives.ie/"),
        ("Northern Ireland", "Northern_Ireland_Genealogy", "PRONI (Public Record Office of Northern Ireland)", "https://www.nidirect.gov.uk/proni"),
    ]),
    ("Western Europe", [
        ("Germany", "Germany_Genealogy", "Bundesarchiv", "https://www.bundesarchiv.de/"),
        ("France", "France_Genealogy", "FranceArchives", "https://francearchives.gouv.fr/"),
        ("Netherlands", "Netherlands_Genealogy", "Nationaal Archief", "https://www.nationaalarchief.nl/"),
        ("Belgium", "Belgium_Genealogy", "", ""), ("Luxembourg", "Luxembourg_Genealogy", "", ""),
        ("Switzerland", "Switzerland_Genealogy", "", ""), ("Austria", "Austria_Genealogy", "", ""),
    ]),
    ("Southern Europe", [
        ("Italy", "Italy_Genealogy", "Portale Antenati (Italy's state archives)", "https://antenati.cultura.gov.it/"),
        ("Spain", "Spain_Genealogy", "PARES (Spain's archives portal)", "https://pares.cultura.gob.es/"),
        ("Portugal", "Portugal_Genealogy", "", ""), ("Greece", "Greece_Genealogy", "", ""),
        ("Malta", "Malta_Genealogy", "", ""), ("Croatia", "Croatia_Genealogy", "", ""),
        ("Slovenia", "Slovenia_Genealogy", "", ""), ("Serbia", "Serbia_Genealogy", "", ""),
        ("Bosnia and Herzegovina", "Bosnia_and_Herzegovina_Genealogy", "", ""), ("Albania", "Albania_Genealogy", "", ""),
    ]),
    ("Northern Europe", [
        ("Sweden", "Sweden_Genealogy", "Riksarkivet", "https://riksarkivet.se/"),
        ("Norway", "Norway_Genealogy", "Digitalarkivet", "https://www.digitalarkivet.no/"),
        ("Denmark", "Denmark_Genealogy", "", ""), ("Finland", "Finland_Genealogy", "", ""),
        ("Iceland", "Iceland_Genealogy", "", ""),
    ]),
    ("Central and Eastern Europe", [
        ("Poland", "Poland_Genealogy", "Szukaj w Archiwach (Polish state archives)", "https://www.szukajwarchiwach.gov.pl/"),
        ("Czech Republic", "Czech_Republic_Genealogy", "", ""), ("Slovakia", "Slovakia_Genealogy", "", ""),
        ("Hungary", "Hungary_Genealogy", "", ""), ("Romania", "Romania_Genealogy", "", ""),
        ("Ukraine", "Ukraine_Genealogy", "", ""), ("Russia", "Russia_Genealogy", "", ""),
        ("Belarus", "Belarus_Genealogy", "", ""), ("Lithuania", "Lithuania_Genealogy", "", ""),
        ("Latvia", "Latvia_Genealogy", "", ""), ("Estonia", "Estonia_Genealogy", "", ""),
        ("Bulgaria", "Bulgaria_Genealogy", "", ""),
    ]),
    ("Africa", [
        ("Nigeria", "Nigeria_Genealogy", "", ""), ("Ghana", "Ghana_Genealogy", "", ""),
        ("South Africa", "South_Africa_Genealogy", "", ""), ("Kenya", "Kenya_Genealogy", "", ""),
        ("Ethiopia", "Ethiopia_Genealogy", "", ""), ("Liberia", "Liberia_Genealogy", "", ""),
        ("Sierra Leone", "Sierra_Leone_Genealogy", "", ""), ("Senegal", "Senegal_Genealogy", "", ""),
        ("Cape Verde", "Cape_Verde_Genealogy", "", ""), ("Egypt", "Egypt_Genealogy", "", ""),
        ("Morocco", "Morocco_Genealogy", "", ""), ("Somalia", "Somalia_Genealogy", "", ""),
    ]),
    ("Middle East", [
        ("Israel", "Israel_Genealogy", "Yad Vashem: names of Holocaust victims", "https://yvng.yadvashem.org/"),
        ("Lebanon", "Lebanon_Genealogy", "", ""), ("Syria", "Syria_Genealogy", "", ""),
        ("Turkey", "Turkey_Genealogy", "", ""), ("Iran", "Iran_Genealogy", "", ""),
        ("Iraq", "Iraq_Genealogy", "", ""), ("Armenia", "Armenia_Genealogy", "", ""),
    ]),
    ("Asia and the Pacific", [
        ("China", "China_Genealogy", "", ""), ("Japan", "Japan_Genealogy", "", ""),
        ("Korea", "Korea_Genealogy", "", ""), ("Philippines", "Philippines_Genealogy", "", ""),
        ("Vietnam", "Vietnam_Genealogy", "", ""), ("India", "India_Genealogy", "", ""),
        ("Pakistan", "Pakistan_Genealogy", "", ""), ("Bangladesh", "Bangladesh_Genealogy", "", ""),
        ("Thailand", "Thailand_Genealogy", "", ""), ("Laos", "Laos_Genealogy", "", ""),
        ("Cambodia", "Cambodia_Genealogy", "", ""), ("Indonesia", "Indonesia_Genealogy", "", ""),
        ("Australia", "Australia_Genealogy", "National Archives of Australia", "https://www.naa.gov.au/"),
        ("New Zealand", "New_Zealand_Genealogy", "Archives New Zealand", "https://www.archives.govt.nz/"),
        ("Samoa", "Samoa_Genealogy", "", ""), ("Tonga", "Tonga_Genealogy", "", ""),
    ]),
]
WIKI = "https://www.familysearch.org/en/wiki/"

# ---------------------------------------------------------------- lessons
# (slug, icon, title, short hint, lead, [sections]). Each section: (heading, icon, [(icon, html)]). Links in lesson text
# are built in build() so they open in a new tab.
LESSONS = [
    ("start", "door_out", "Start with yourself", "Day one",
     "Every family history starts with you and works backward one generation at a time. Begin with what you know and who is still alive to ask."),
    ("organize", "document", "Keep it organized", "Charts and notes",
     "A simple system from the first day saves you from finding the same record twice and losing the ones that matter."),
    ("census", "chart", "Use the census", "Every 10 years",
     "The census is the backbone of American family history. One page can show a whole household: names, ages, birthplaces and jobs."),
    ("vital-records", "idcard", "Birth, marriage and death records", "The big three",
     "These records connect each person to their parents and spouse. Where they are kept depends on the state and the year."),
    ("church-cemetery", "heart", "Churches, cemeteries and obituaries", "Before the state kept records",
     "Before states kept birth and death records, churches did. Graves and obituaries fill in dates and family names."),
    ("military", "veterans", "Military records", "Service, pensions, graves",
     "If someone served, there is likely a paper trail: draft cards, service files, pension papers and a grave marker."),
    ("immigration", "plane", "Immigrant ancestors", "Ships and citizenship",
     "To cross the ocean, you need the town they came from. American records usually hold the clue."),
    ("land-courts", "map_pin", "Land, wills and court records", "Deeds name family",
     "Property and probate records were kept carefully because money was involved, and they often name every heir."),
    ("dna", "medical", "DNA tests", "What each test shows",
     "A DNA test can find cousins and confirm a paper trail. It works best alongside records, not instead of them."),
    ("sources", "book", "Cite your sources", "Prove it",
     "A family tree is only as good as its proof. Write down where every fact came from so you, and anyone after you, can check it."),
    ("brick-walls", "wrench", "Break through brick walls", "When you're stuck",
     "Everyone gets stuck on an ancestor. These are the moves experienced researchers use to get past one."),
    ("african-american", "peer_support", "African American family history", "Before and after 1870",
     "Records exist for African American families back through slavery. The research takes a few extra steps, and many free tools help."),
    ("native-american", "globe", "Native American family history", "Tribal records",
     "Tribal and federal records can trace Native ancestors. Only a tribe decides who is a member."),
    ("adoptees", "children", "Adoptees and unknown parents", "Finding birth family",
     "Adoptees, donor-conceived people and anyone with an unknown parent can often find answers through records and DNA."),
    ("preserve", "lock", "Preserve and share it", "Photos, papers, stories",
     "Your research is only useful if it survives you. Scan it, store it well and share it with family."),
]


def page_icons():
    icons = {f"{D}/index.html": "book", f"{D}/records.html": "search", f"{D}/places.html": "map_pin", f"{D}/world.html": "globe"}
    icons.update({f"{D}/{s}.html": i for s, i, *_ in LESSONS})
    icons.update({f"{D}/states/{v['slug']}.html": "map_pin" for v in STATES.values()})
    return icons


def front_door(ic):
    """The family history panel on the Earth Rules home page."""
    return (f'<section aria-labelledby="gen-h" class="panel"><h2 id="gen-h">Find your family</h2>'
            f'<p class="lead2">Ed and Eunice\'s genealogy guide.</p>'
            f'<p>Free lessons on how to trace your family tree, and every place the records are kept: census, birth and death '
            f'records, military, immigration, DNA, every state and countries around the world.</p>'
            f'<div class="finder"><a href="{D}/index.html">{ic("book")}<span>Start here</span></a>'
            f'<a href="{D}/start.html">{ic("door_out")}<span>Lesson 1</span></a>'
            f'<a href="{D}/index.html#states">{ic("map_pin")}<span>Your state</span></a>'
            f'<a href="{D}/records.html">{ic("search")}<span>Where records are</span></a></div></section>')


def build(page, ic, ext, checklist, tiles, URLS):
    def tel(display):
        digits = "".join(ch for ch in display.split(";")[0] if ch.isdigit())
        return f'<a href="tel:{digits}">{display}</a>' if digits else display

    def phones(txt):
        return "; ".join(tel(p.strip()) for p in txt.split(";")) if txt else ""

    def directions(address):
        return ext("https://www.google.com/maps/search/?api=1&query=" + quote_plus(address), "Directions")

    def sources(items, note=""):
        lis = "".join(f"<li>{s}</li>" for s in items)
        return (f'<section aria-labelledby="src-h"><h2 id="src-h">Sources</h2><ul class="src">{lis}</ul>{note}'
                f'<p class="checked">Checked {CHECKED_ON}.</p></section>')

    def cols(items, width=280):
        return f'<ul style="columns:2 {width}px;column-gap:28px;padding-left:1.25em">' + "".join(
            f'<li style="break-inside:avoid;margin:0 0 10px">{x}</li>' for x in items) + "</ul>"

    def crumbs(*extra):
        return [("Earth Rules", SITE + "/"), ("Family history", f"{SITE}/{D}/index.html")] + list(extra)

    def place_card(p, P=""):
        name, st, addr, ph, url, what, note = p
        bits = [f"<strong>{ext(url, name)}</strong>", what, f"<span>{addr}</span>"]
        if ph:
            bits.append(phones(ph))
        if note:
            bits.append(f"<em>{note}</em>")
        bits.append(directions(addr))
        return "<br>".join(bits)

    def statemap(P):
        cells = "".join(
            f'<a href="{P}{D}/states/{STATES[c]["slug"]}.html" style="grid-row:{r + 1};grid-column:{col + 1};display:flex;flex-direction:column;'
            f'align-items:center;justify-content:center;min-height:52px;background:#17423b;color:#fff;border-radius:8px;text-decoration:none;font-weight:700"'
            f' aria-label="{STATES[c]["name"]}: {STATES[c]["fs"]} FamilySearch centers and libraries">{c}'
            f'<span aria-hidden="true" style="font-weight:400;font-size:.75em">{STATES[c]["fs"]}</span></a>'
            for c, r, col in GRID)
        return (f'<div style="overflow-x:auto"><nav aria-label="States" style="display:grid;grid-template-columns:repeat(12,minmax(44px,1fr));'
                f'gap:4px;min-width:560px;max-width:900px">{cells}</nav></div>'
                f'<p class="note">Each square is a state. The small number is how many free FamilySearch centers and affiliate libraries '
                f'FamilySearch lists there.</p>')

    lesson_tiles = [(f"{s}.html", i, f"{n + 1}. {t}", h, "") for n, (s, i, t, h, _) in enumerate(LESSONS)]
    pills = lambda P: '<div class="finder">' + "".join(
        f'<a href="{P}{D}/states/{v["slug"]}.html">{ic("map_pin")}<span>{v["name"]}</span></a>' for v in STATES.values()) + "</div>"

    # ---------------- lesson bodies ----------------
    fs, nara = "https://www.familysearch.org/", "https://www.archives.gov/research/genealogy"
    L = {}
    L["start"] = [
        ("Write down what you know", "document", [
            ("idcard", "Start with yourself: your full name, birth date and place, marriage and children."),
            ("children", "Then your parents, then your four grandparents. Write full names, with women under their birth surnames."),
            ("calendar", "Write dates as <strong>day month year</strong>, like 4 July 1952, so nobody mixes up the month and day."),
            ("map_pin", "Write places as town, county, state, country. County matters, because many records are kept by county."),
        ]),
        ("Ask your relatives, soon", "chat_q", [
            ("clock", "Talk to the oldest relatives first. Their memories are the records that can't be found anywhere else."),
            ("chat_q", "Ask open questions: Where did you grow up? What were your grandparents like? Who came to the wedding? What did your father do for work?"),
            ("speaker", "Ask if you can record the conversation on your phone. Write the date and who was there."),
            ("camera", "Ask to see and scan photos, letters, family Bibles, funeral cards, military papers and certificates. Write who is in each photo while someone still knows."),
        ]),
        ("Then go to the records", "search", [
            ("search", "Make a free account at " + ext(fs, "FamilySearch") + " and search for your grandparents in the census."),
            ("yes", "Look for each person in every census they were alive for. Each one adds a clue."),
            ("differs", "Family stories are leads, not facts. A story about a famous ancestor or a changed name at Ellis Island needs a record before you believe it."),
            ("chat_q", "Stuck already? FamilySearch offers " + ext("https://www.familysearch.org/en/library/genealogy-help", "free one-on-one help") + "."),
        ]),
    ]
    L["organize"] = [
        ("Two forms do most of the work", "document", [
            ("document", "A <strong>pedigree chart</strong> shows you, your parents, grandparents and so on, straight back."),
            ("peer_support", "A <strong>family group sheet</strong> shows one couple and all their children, with dates, places and sources."),
            ("printer", "Free blank charts are in " + ext("https://www.familysearch.org/en/wiki/Main_Page", "the FamilySearch Research Wiki") + "; search it for \"pedigree chart\" or \"family group record\"."),
        ]),
        ("Keep one tree, and a log", "server", [
            ("server", "Keep your tree in one main place: a free tree on FamilySearch or WikiTree, a paid site, or software on your own computer."),
            ("text_msg", "Keep a <strong>research log</strong>: what you searched, where, when, and what you found. Write down the searches that found nothing too, so you don't repeat them."),
            ("document", "Name scanned files the same way every time, like <code>Surname_Firstname_birthyear_recordtype</code>."),
            ("lock", "Back up your files in two places, one of them away from your house."),
        ]),
    ]
    L["census"] = [
        ("What the census tells you", "chart", [
            ("calendar", "The U.S. has counted everyone every ten years since 1790. Records are kept private for 72 years, so 1950 is the newest one open. It was released April 1, 2022."),
            ("peer_support", "From 1850 on, every person in the household is listed by name. Before 1850, only the head of the household is named, with others counted by age."),
            ("chat_q", "Later censuses add relationship to the head of household, birthplace of each parent, year of immigration and citizenship."),
            ("no", "Most of the 1890 census was lost after a fire in 1921. Use city directories, state censuses and tax lists to fill that gap."),
        ]),
        ("How to search it", "search", [
            ("search", "Search " + ext("https://1950census.archives.gov/", "the 1950 census") + " and the rest on " + ext(fs, "FamilySearch") + ", free."),
            ("differs", "Names were spelled however the census taker heard them. Search sound-alike spellings, initials and just the first name with a birth year and place."),
            ("map_pin", "Can't find them? Find a neighbor you know, then read the pages around them line by line."),
            ("clock", "Ages drift from one census to the next. Use them as a range, not a fact."),
            ("yes", "Write down the census year, state, county, town, page and line number for every family you find."),
        ]),
    ]
    L["vital-records"] = [
        ("Who has them", "map_pin", [
            ("document", "Birth, death, marriage and divorce records are kept by states, counties and cities, not the federal government."),
            ("search", "The " + ext("https://www.cdc.gov/nchs/w2w/index.htm", "CDC's Where to Write for Vital Records") + " lists the office for every state and territory. Your <a href=\"index.html#states\">state page</a> links straight to it."),
            ("calendar", "Most states started keeping birth and death records statewide in the early 1900s. For older events, try the county courthouse, churches and newspapers."),
            ("idcard", "Recent records are often limited to close family. Older ones are usually open, and many are free to view on FamilySearch."),
        ]),
        ("What to look for", "search", [
            ("children", "A birth record names the parents, often with their ages and birthplaces."),
            ("heart", "A death certificate names the parents too, but the person who gave the information was grieving and may have guessed. Check it against other records."),
            ("peer_support", "Marriage records name the bride and groom, sometimes their parents and witnesses. Witnesses are often relatives."),
            ("idcard", "A person's Social Security application (SS-5) usually names both parents. Request it through " + ext("https://www.ssa.gov/foia/", "Social Security's records page") + "."),
        ]),
    ]
    L["church-cemetery"] = [
        ("Church records", "book", [
            ("calendar", "Baptisms, marriages and burials were recorded by churches long before states kept records."),
            ("search", "Find which church a family attended from obituaries, wedding announcements and the town's history. Then ask the church, its denomination's archive, or search FamilySearch."),
        ]),
        ("Cemeteries", "heart", [
            ("search", "Search " + ext("https://www.findagrave.com/", "Find a Grave") + " and " + ext("https://billiongraves.com/", "BillionGraves") + " for stones others have photographed."),
            ("peer_support", "Look at who is buried in the next plots. Families were often buried together."),
            ("phone", "Call the cemetery office or funeral home. Burial and funeral records can name the person who paid, who is often a child."),
            ("veterans", "Veterans can be found in the " + ext("https://gravelocator.cem.va.gov/", "VA Gravesite Locator") + "."),
        ]),
        ("Obituaries", "document", [
            ("document", "An obituary can name a spouse, children, siblings, parents, church and hometown, all in one place."),
            ("search", "Search free in " + ext("https://chroniclingamerica.loc.gov/", "Chronicling America") + ", and ask the public library in the town where the person died. Many will look one up."),
        ]),
    ]
    L["military"] = [
        ("Find out if they served", "search", [
            ("calendar", "Check their age: a man of fighting age during a war likely registered for the draft. World War I and II draft cards are searchable on FamilySearch."),
            ("chart", "The 1910 and 1930 censuses asked about military service, and the 1840 census named Revolutionary War pensioners."),
            ("heart", "Look for a veteran's marker on the grave."),
        ]),
        ("Get the records", "veterans", [
            ("document", "Request a service file from the " + ext("https://www.archives.gov/veterans/military-service-records", "National Archives") + ". Files open to the public 62 years after the person left the military. A veteran or next of kin can request one sooner; most basic requests are free for them."),
            ("no", "A 1973 fire at the National Personnel Records Center destroyed many Army and Air Force files from the 1900s. Other records can often rebuild the story, so ask anyway."),
            ("dollar", "Pension files, especially for the Civil War, can be dozens of pages of family details. Many are on " + ext("https://www.fold3.com/", "Fold3") + ", which is free at many libraries and FamilySearch centers."),
        ]),
    ]
    L["immigration"] = [
        ("Find the hometown first", "map_pin", [
            ("search", "Look in U.S. records for the exact town in the old country: naturalization papers, church records, obituaries, gravestones and letters."),
            ("chart", "The 1900 to 1930 censuses asked the year a person came to the U.S. and whether they had naturalized. That tells you where to look next."),
        ]),
        ("Ship lists and citizenship", "plane", [
            ("plane", "Passenger lists from about 1906 on often give the hometown and a relative left behind. Search " + ext("https://heritage.statueofliberty.org/", "Ellis Island arrivals") + " and the " + ext("https://www.archives.gov/research/immigration", "National Archives") + "."),
            ("document", "Before 1906, naturalization could happen in almost any court. After 1906, the papers are more detailed. See the " + ext("https://www.archives.gov/research/naturalization", "National Archives' guide") + "."),
            ("idcard", "Immigration files on people who have died can be requested from the " + ext("https://www.uscis.gov/records/genealogy", "USCIS Genealogy Program") + "."),
            ("differs", "Names were not changed at Ellis Island. Immigrants usually changed their own names later. Search under the original spelling."),
        ]),
        ("Then cross the ocean", "globe", [
            ("globe", "Use the <a href=\"world.html\">country guides</a> to find church and civil records in the hometown."),
        ]),
    ]
    L["land-courts"] = [
        ("Land", "map_pin", [
            ("search", "The " + ext("https://glorecords.blm.gov/", "BLM General Land Office Records") + " show the first owners of federal land in 30 states."),
            ("document", "Later deeds are at the county recorder's office. A deed between family members often spells out how they're related."),
        ]),
        ("Wills and probate", "document", [
            ("document", "Probate files list the heirs, sometimes every child and grandchild, and married daughters under their husbands' names."),
            ("map_pin", "Look in the county where the person died. The FamilySearch Wiki page for that county says which court kept them and what's online."),
        ]),
        ("Other courts", "rights_legal", [
            ("rights_legal", "Divorces, guardianships, name changes and lawsuits can all name relatives. Ask the county clerk of courts."),
        ]),
    ]
    L["sources"] = [
        ("Write down where each fact came from", "book", [
            ("document", "For every fact, record who made the record, what it is, when, where it is kept and how you found it."),
            ("search", "Note whether you saw the original, an image, or just a typed index. Indexes have errors; look at the image."),
            ("chat_q", "Note who gave the information. A birth date on a death certificate came from someone else; a birth record was made at the time."),
            ("link", "Save the link to every online record in your tree."),
        ]),
        ("The standard the pros use", "yes", [
            ("search", "The " + ext("https://bcgcertification.org/ethics-standards/", "Board for Certification of Genealogists") + " sets the Genealogical Proof Standard. In short:"),
            ("yes", "Search widely, not just until the first answer."),
            ("document", "Cite every source completely and accurately."),
            ("chart", "Compare and analyze the evidence."),
            ("differs", "Resolve any records that disagree."),
            ("text_msg", "Write down your conclusion and how you reached it."),
        ]),
    ]
    L["brick-walls"] = [
        ("Moves that work", "wrench", [
            ("peer_support", "<strong>Research the whole cluster:</strong> siblings, neighbors, witnesses and in-laws. The record you need may be filed under one of them."),
            ("map_pin", "<strong>Check the borders:</strong> county and state lines moved. Look up when the county was formed and what it was part of before."),
            ("differs", "<strong>Try every spelling:</strong> sound-alikes, nicknames, initials, and how the name was spelled in the old language."),
            ("calendar", "<strong>Make a timeline:</strong> put every fact in date order. Gaps and impossible dates stand out."),
            ("search", "<strong>Look at the records nobody indexes:</strong> deeds, court minutes, tax lists and church books, page by page."),
            ("medical", "<strong>Use DNA:</strong> a cousin match on the right line can point to the missing parent."),
            ("chat_q", "<strong>Ask for help:</strong> local genealogy societies, " + ext("https://www.familysearch.org/en/library/genealogy-help", "FamilySearch's free help") + " and the library in the ancestor's town all know the local records."),
            ("clock", "<strong>Take a break:</strong> fresh eyes in a month often see what you missed."),
        ]),
    ]
    L["african-american"] = [
        ("After 1870", "chart", [
            ("chart", "The 1870 census was the first to name most formerly enslaved people. Start there and work forward to today like any family."),
            ("document", "The " + ext("https://www.archives.gov/research/african-americans/freedmens-bureau", "Freedmen's Bureau records") + " (1865 to 1872) include labor contracts, marriages, schools and bank accounts that often name family members. They are free to search on FamilySearch."),
        ]),
        ("Before 1865", "search", [
            ("search", "Identify the last enslaver. Look at white families with the same surname in the same county in 1860, but know that many freed people chose other names."),
            ("document", "The 1850 and 1860 slave schedules usually list enslaved people by age and sex under the enslaver's name, not by their own names."),
            ("document", "Then search the enslaver's wills, deeds, estate papers and plantation records, which often name the people they held."),
            ("peer_support", "Free people of color appear by name in earlier censuses and in county records."),
        ]),
        ("Help and community", "heart", [
            ("chat_q", "The " + ext("https://www.archives.gov/research/african-americans", "National Archives' African American research guide") + " lists the federal records."),
            ("map_pin", ext("https://afromaps.org/", "Afromaps") + " is a free guide to Black-led organizations, history and community in every state."),
        ]),
    ]
    L["native-american"] = [
        ("Know what records can and can't do", "globe", [
            ("rights_legal", "Each tribe sets its own membership rules and keeps its own enrollment records. The " + ext("https://www.bia.gov/guide/tracing-american-indian-and-alaska-native-aian-ancestry", "Bureau of Indian Affairs") + " does not decide membership or do research for you."),
            ("medical", "A DNA test cannot prove descent from a specific tribe. It can only show a relationship to a person, if the tribe accepts it."),
        ]),
        ("Where to look", "search", [
            ("document", "Start with your own family's records, then local courthouses, churches and newspapers, then federal records."),
            ("document", "The " + ext("https://www.archives.gov/research/native-americans/dawes", "Dawes Rolls") + " (1898 to 1914) list members of the Cherokee, Choctaw, Chickasaw, Creek and Seminole Nations in what is now Oklahoma, and are searchable free."),
            ("chart", "Indian census rolls, annuity rolls and school records are described in the " + ext("https://www.archives.gov/research/native-americans", "National Archives' Native American guide") + "."),
            ("phone", "Contact the tribe's enrollment office. The BIA's guide explains how to find it."),
        ]),
        ("Community", "heart", [
            ("map_pin", ext("https://ninas-map.com/", "Nina's Map") + " is a free guide to Native organizations and resources."),
        ]),
    ]
    L["adoptees"] = [
        ("Records", "document", [
            ("rights_legal", "Each state sets its own rules on whether adult adoptees can get their original birth certificate. Many states have opened them; some still require a court order or a match through a registry."),
            ("search", "Ask the state's vital records office (linked on your <a href=\"index.html#states\">state page</a>) about original birth certificates and its adoption registry."),
        ]),
        ("DNA", "medical", [
            ("medical", "An autosomal DNA test is the most powerful tool for finding an unknown parent. Testing with more than one company finds more relatives."),
            ("peer_support", "Close matches (half siblings, first cousins) plus their family trees usually narrow it to one family."),
            ("heart", "Reaching out is a big moment for everyone. Go slowly, be kind, and let the other person set the pace."),
        ]),
    ]
    L["preserve"] = [
        ("Save the originals", "lock", [
            ("lock", "Keep papers and photos in acid-free folders and boxes, in a cool, dry room of the house, not the attic, basement or garage."),
            ("no", "Remove rubber bands, paper clips and tape. Don't laminate anything."),
            ("search", "The " + ext("https://www.archives.gov/preservation/family-archives", "National Archives' family papers guide") + " explains how to care for each kind of item."),
        ]),
        ("Scan and share", "camera", [
            ("camera", "Scan photos and documents at high resolution. A phone scanning app works for most papers."),
            ("text_msg", "Label each scan with who, where and when. A photo without names soon means nothing."),
            ("speaker", "Record relatives telling their stories, and save the recordings with the scans."),
            ("peer_support", "Share copies with family and add them to a free shared tree like FamilySearch, so the work outlives any one computer."),
        ]),
    ]
    dna_table = ('<table><caption>DNA tests and what each one shows</caption><thead><tr><th scope="col">Test</th>'
                 '<th scope="col">Which ancestors</th><th scope="col">Good for</th><th scope="col">Who offers it</th></tr></thead><tbody>'
                 + "".join(f"<tr><th scope=\"row\">{a}</th><td>{b}</td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in DNA) + "</tbody></table>")
    L["dna"] = [
        ("Pick the right test", "medical", [
            ("medical", "Most people should start with an <strong>autosomal</strong> test. It finds cousins on every side of the family."),
            ("chart", "Ethnicity results are estimates and change as companies update them. Cousin matches are the real research tool."),
            ("peer_support", "Each company only matches you against its own customers. You can download your results and upload them to some others, like " + ext("https://www.gedmatch.com/", "GEDmatch") + ", to find more matches."),
        ]),
        ("Before you test", "lock", [
            ("lock", "Read each company's privacy policy: who can see your results, whether police can search them, and how to delete your data."),
            ("heart", "DNA can show surprises, like an unknown sibling or a different father. Be ready for that, and be careful with other people's secrets."),
            ("chat_q", "The " + ext("https://isogg.org/wiki/", "ISOGG Wiki") + " has free lessons on reading your matches."),
        ]),
    ]
    sources_by = {
        "start": [("FamilySearch", fs), ("FamilySearch: free one-on-one help", "https://www.familysearch.org/en/library/genealogy-help")],
        "organize": [("FamilySearch Research Wiki", "https://www.familysearch.org/en/wiki/Main_Page")],
        "census": [("National Archives: census records", "https://www.archives.gov/research/census"), ("1950 Census website", "https://1950census.archives.gov/")],
        "vital-records": [("CDC: Where to Write for Vital Records", "https://www.cdc.gov/nchs/w2w/index.htm"), ("Social Security: records requests", "https://www.ssa.gov/foia/")],
        "church-cemetery": [("Find a Grave", "https://www.findagrave.com/"), ("VA Gravesite Locator", "https://gravelocator.cem.va.gov/"), ("Chronicling America", "https://chroniclingamerica.loc.gov/")],
        "military": [("National Archives: military service records", "https://www.archives.gov/veterans/military-service-records")],
        "immigration": [("National Archives: immigration", "https://www.archives.gov/research/immigration"), ("National Archives: naturalization", "https://www.archives.gov/research/naturalization"), ("USCIS Genealogy Program", "https://www.uscis.gov/records/genealogy")],
        "land-courts": [("BLM General Land Office Records", "https://glorecords.blm.gov/"), ("FamilySearch Research Wiki", "https://www.familysearch.org/en/wiki/Main_Page")],
        "dna": [("ISOGG Wiki", "https://isogg.org/wiki/")] + [(n, u) for n, u in DNA_SITES if "ISOGG" not in n],
        "sources": [("Board for Certification of Genealogists: ethics and standards", "https://bcgcertification.org/ethics-standards/")],
        "brick-walls": [("FamilySearch: free one-on-one help", "https://www.familysearch.org/en/library/genealogy-help")],
        "african-american": [("National Archives: African American research", "https://www.archives.gov/research/african-americans"), ("National Archives: Freedmen's Bureau records", "https://www.archives.gov/research/african-americans/freedmens-bureau")],
        "native-american": [("Bureau of Indian Affairs: Tracing American Indian and Alaska Native Ancestry", "https://www.bia.gov/guide/tracing-american-indian-and-alaska-native-aian-ancestry"), ("National Archives: Dawes Records", "https://www.archives.gov/research/native-americans/dawes"), ("National Archives: Native American research", "https://www.archives.gov/research/native-americans")],
        "adoptees": [("CDC: Where to Write for Vital Records", "https://www.cdc.gov/nchs/w2w/index.htm")],
        "preserve": [("National Archives: preserving family papers", "https://www.archives.gov/preservation/family-archives")],
    }

    # ---------------- lesson pages ----------------
    for n, (slug, icon, title, hint, lead) in enumerate(LESSONS):
        secs = "".join(f'<section aria-labelledby="{slug}-{k}"><h2 id="{slug}-{k}">{ic(si)} {h}</h2>{checklist(items)}</section>'
                       for k, (h, si, items) in enumerate(L[slug]))
        if slug == "dna":
            secs = (f'<section aria-labelledby="dna-t"><h2 id="dna-t">{ic("chart")} Four kinds of DNA test</h2>{dna_table}</section>' + secs
                    + f'<section aria-labelledby="dna-s"><h2 id="dna-s">{ic("link")} Testing companies</h2>'
                    + cols([ext(u, nm) for nm, u in DNA_SITES]) + '<p class="note">We list them; we don\'t sell or recommend one. Prices change, so check each site.</p></section>')
        prev = f'<a href="{LESSONS[n - 1][0]}.html">Back: {LESSONS[n - 1][2]}</a>' if n else ""
        nxt = f'<a href="{LESSONS[n + 1][0]}.html">Next: {LESSONS[n + 1][2]}</a>' if n + 1 < len(LESSONS) else '<a href="records.html">Next: where the records are</a>'
        body = (f'<p class="kicker2">Lesson {n + 1} of {len(LESSONS)}</p>{secs}'
                f'<nav aria-label="Lessons" class="finder">{prev}{nxt}<a href="index.html#lessons">All lessons</a></nav>'
                + sources([ext(u, nm) for nm, u in sources_by[slug]]))
        URLS.append(page(f"{D}/{slug}.html", f"{title}: genealogy lesson {n + 1} | Ed and Eunice's genealogy guide | Earth Rules",
                         f"{lead}", "EARTH RULES · FAMILY HISTORY", title + ".", lead, body,
                         crumbs=crumbs((title, f"{SITE}/{D}/{slug}.html"))))

    # ---------------- records directory ----------------
    def rec(name, url, what, cost):
        i, label = COST[cost]
        return (i, f"<strong>{ext(url, name)}</strong>: {what} <span class=\"note\">({label})</span>")
    jump = '<div class="finder">' + "".join(f'<a href="#{a}">{ic(i)}<span>{h}</span></a>' for a, i, h, _, _ in RECORDS) + "</div>"
    rsecs = "".join(f'<section aria-labelledby="{a}-h" id="{a}"><h2 id="{a}-h">{ic(i)} {h}</h2><p>{intro}</p>{checklist([rec(*e) for e in items])}</section>'
                    for a, i, h, intro, items in RECORDS)
    rbody = (f'<section aria-labelledby="rj"><h2 id="rj" class="sr">On this page</h2>{jump}</section>'
             f'<section aria-labelledby="rk" class="panel"><h2 id="rk">Free, free with an account, or paid</h2>{checklist([(i, l) for i, l in COST.values()])}'
             f'<p>Paid sites are often free on the computers at public libraries and FamilySearch centers. Ask before you pay.</p></section>'
             f'{rsecs}<p><a href="index.html#states">Records in your state</a> · <a href="world.html">Records in other countries</a> · <a href="places.html">Places to research in person</a></p>'
             + sources([ext(u, n) for _, _, _, _, items in RECORDS for n, u, _, _ in items],
                       "<p>Each source is linked to its own site. We don't sell or rank any of them.</p>"))
    URLS.append(page(f"{D}/records.html", "Where genealogy records are: free and paid sources | Ed and Eunice's genealogy guide | Earth Rules",
                     "Every major place to find family history records: census, birth and death, military, immigration, land, cemeteries, newspapers and DNA, free and paid.",
                     "EARTH RULES · FAMILY HISTORY", "Where the records are.",
                     "The main places to find your family's records, free ones first.", rbody,
                     crumbs=crumbs(("Where the records are", f"{SITE}/{D}/records.html"))))

    # ---------------- places ----------------
    by_state = {}
    for p in PLACES:
        by_state.setdefault(p[1], []).append(p)
    psecs = "".join(f'<section aria-labelledby="pl-{c.lower()}"><h2 id="pl-{c.lower()}">{ic("map_pin")} {STATES[c]["name"]}</h2>'
                    + cols([place_card(p) for p in by_state[c]], 320) + "</section>"
                    for c in sorted(by_state, key=lambda c: STATES[c]["name"]))
    pbody = (f'<section aria-labelledby="pl-fs" class="panel"><h2 id="pl-fs">Free FamilySearch centers in your town</h2>'
             f'<p>FamilySearch lists thousands of free centers and affiliate libraries, with volunteers and free use of paid sites. '
             f'{ext("https://locations.familysearch.org/en/us", "Find the one nearest you")}, or pick your state:</p>{statemap("../")}</section>'
             f'<section aria-labelledby="pl-big"><h2 id="pl-big">Major research libraries and archives</h2>'
             f'<p>Every state also has a state archives; it is listed on each <a href="index.html#states">state page</a>. '
             f'National Archives centers share one phone line, 1-866-272-6272. Call before you visit: many ask for an appointment.</p></section>{psecs}'
             + sources([ext(NARA_LOC, "National Archives: locations")] + [ext(p[4], p[0]) for p in PLACES if "archives.gov" not in p[4]]
                       + [ext("https://locations.familysearch.org/en/us", "FamilySearch: locations")],
                       "<p>Addresses, phones and hours come from each place's own page. We list places with a street address only.</p>"))
    URLS.append(page(f"{D}/places.html", "Genealogy libraries and archives near you | Ed and Eunice's genealogy guide | Earth Rules",
                     "Free places to research your family in person: the FamilySearch Library, Allen County, National Archives centers, state archives and FamilySearch centers in every state.",
                     "EARTH RULES · FAMILY HISTORY", "Places to research in person.",
                     "Libraries and archives with real addresses, phone numbers and directions.", pbody,
                     crumbs=crumbs(("Places to research", f"{SITE}/{D}/places.html"))))

    # ---------------- world ----------------
    wsecs = ""
    for region, rows in WORLD:
        items = []
        for country, wpage, aname, aurl in rows:
            t = f"<strong>{country}</strong>: {ext(WIKI + wpage, 'research guide')}"
            if aname:
                t += f" · {ext(aurl, aname)}"
            items.append(t)
        rid = region.lower().replace(" ", "-")
        wsecs += f'<section aria-labelledby="w-{rid}"><h2 id="w-{rid}">{ic("globe")} {region}</h2>{cols(items, 260)}</section>'
    wbody = (f'<section aria-labelledby="w-how" class="panel"><h2 id="w-how">How to cross the ocean</h2>{checklist([
        ("map_pin", "First find the exact hometown in U.S. records. See the <a href=\"immigration.html\">immigrant ancestors lesson</a>."),
        ("book", "Each research guide below is a page on the FamilySearch Research Wiki: which records the country kept, the languages, and what's online."),
        ("globe", "Many countries' church and civil records are free to view on FamilySearch."),
        ("search", "Don't see a country? Search " + ext("https://www.familysearch.org/en/wiki/Main_Page", "the Research Wiki") + " for it."),
    ])}</section>{wsecs}'
             + sources([ext(WIKI + "Main_Page", "FamilySearch Research Wiki")] + [ext(r[3], r[2]) for _, rows in WORLD for r in rows if r[2]],
                       "<p>Country guides link to the FamilySearch Research Wiki by its page names, which are written by FamilySearch staff and volunteers. "
                       "National archives are listed only where we confirmed the official site.</p>"))
    URLS.append(page(f"{D}/world.html", "Genealogy research by country | Ed and Eunice's genealogy guide | Earth Rules",
                     "Find your ancestors in other countries: a research guide for nearly 100 countries, plus national archives, from Mexico to Germany to the Philippines.",
                     "EARTH RULES · FAMILY HISTORY", "Research by country.",
                     "Where the records are kept in the countries your family came from.", wbody,
                     crumbs=crumbs(("Research by country", f"{SITE}/{D}/world.html"))))

    # ---------------- state pages ----------------
    for c, v in STATES.items():
        n, s = v["name"], v["slug"]
        P = "../../"
        cdc = f"https://www.cdc.gov/nchs/w2w/{v['cdc']}.htm"
        vital = [("document", f"<strong>{ext(cdc, n + ' vital records')}</strong>: the CDC's page for {n} lists the office, what each record costs and which years the state holds.")]
        if v.get("cdc_extra"):
            vital.append(("document", f"<strong>{ext('https://www.cdc.gov/nchs/w2w/new_york_city.htm', 'New York City vital records')}</strong>: the city keeps its own."))
        if c == "OH":
            vital += [
                ("children", "<strong>Births:</strong> the Ohio Department of Health has births from December 20, 1908. Earlier births: the probate court of the county where the birth happened."),
                ("heart", "<strong>Deaths:</strong> the state has 1971 to now. Deaths from 1908 to 1970 are at the Ohio History Connection, 800 E. 17th Avenue, Columbus, OH 43211."),
                ("peer_support", "<strong>Marriages:</strong> the probate court of the county where the license was issued."),
                ("document", "<strong>Divorces:</strong> the clerk of the Court of Common Pleas in the county where it was granted."),
            ]
        vital.append(("search", f"Free images and indexes of many older {n} records are on FamilySearch. See the {ext(WIKI + s.replace('-', '_').title().replace('_Of_', '_of_') + '_Genealogy', n + ' research guide')} for what's online."))
        a = v["archive"]
        if a:
            arch = (f"<p><strong>{ext(a['url'], a['name'])}</strong><br>{a['address']}<br>{phones(a['phone'])}<br>{directions(a['address'])}</p>"
                    + (f'<p class="note">The National Archives lists this ZIP code as 77201; Little Rock ZIP codes start with 722, so confirm the address with the archives before mailing.</p>' if c == "AR" else "")
                    + "<p>State archives hold state censuses, county court and land records, newspapers, maps, military rosters and more. Many have free online indexes.</p>")
        else:
            arch = ("<p>The National Archives Building, the DAR Library and the Library of Congress are all in Washington, DC. "
                    "See them below.</p>")
        local = [place_card(p, P) for p in PLACES if p[1] == c]
        local_html = (f'<section aria-labelledby="st-pl"><h2 id="st-pl">{ic("map_pin")} Big research libraries and federal archives in {n}</h2>'
                      + cols(local, 320) + "</section>") if local else ""
        fsurl = "https://locations.familysearch.org/en/us/dc/washington" if c == "DC" else f"https://locations.familysearch.org/en/us/{c.lower()}"
        body = f"""
<section aria-labelledby="st-v"><h2 id="st-v">{ic("idcard")} Birth, marriage, death and divorce</h2>{checklist(vital)}</section>
<section aria-labelledby="st-a"><h2 id="st-a">{ic("book")} {"State archives" if a else "Archives in the capital"}</h2>{arch}</section>
<section aria-labelledby="st-f"><h2 id="st-f">{ic("peer_support")} Free FamilySearch centers in {n}</h2>
<p>FamilySearch lists <strong>{v["fs"]}</strong> free centers and affiliate libraries in {n}, where volunteers help and paid sites are free to use. {ext(fsurl, "See them all with addresses and hours")}.</p></section>
{local_html}
<section aria-labelledby="st-l"><h2 id="st-l">{ic("search")} Next steps</h2>{checklist([
 ("map_pin", "Most older records are kept by county. Search the " + ext(WIKI + "Main_Page", "FamilySearch Research Wiki") + f" for your county in {n} to see which courthouse or library has them."),
 ("document", f'New to this? Start with <a href="../start.html">lesson 1</a>, then <a href="../census.html">the census</a>.'),
 ("search", f'All the national record sites are on <a href="../records.html">where the records are</a>.'),
])}</section>
<p><a href="../index.html">Family history home</a> · <a href="../index.html#states">Another state</a></p>
{sources([ext(cdc, "CDC: Where to Write for Vital Records, " + n)] + ([ext("https://www.archives.gov/research/alic/reference/state-archives", "National Archives: State Archives (contact details as of April 2022)")] if a else [])
         + [ext(fsurl, "FamilySearch: locations in " + n)] + [ext(p[4], p[0]) for p in PLACES if p[1] == c],
         "<p>We list offices as their own pages and the National Archives list them. Call before you visit or mail a request.</p>")}
"""
        URLS.append(page(f"{D}/states/{s}.html", f"{n} genealogy: vital records, state archives and free research help | Earth Rules",
                         f"Trace your family in {n}: where birth, death and marriage records are kept, the state archives with address and phone, and {v['fs']} free FamilySearch centers.",
                         f"EARTH RULES · FAMILY HISTORY · {n.upper()}", f"Family history in {n}.",
                         f"Where {n}'s records are kept, and free places to get help.", body,
                         crumbs=crumbs((n, f"{SITE}/{D}/states/{s}.html"))))

    # ---------------- hub ----------------
    first_steps = checklist([
        ("door_out", "<strong>1. Start with yourself.</strong> Write down what you know about you, your parents and grandparents."),
        ("chat_q", "<strong>2. Ask the oldest relatives.</strong> Record their stories and scan their photos and papers."),
        ("search", "<strong>3. Find them in the census.</strong> Free on FamilySearch, back to 1950 and earlier."),
        ("idcard", "<strong>4. Get the birth, marriage and death records.</strong> Each one names the next generation."),
        ("book", "<strong>5. Write down where every fact came from.</strong> Then repeat, one generation at a time."),
    ])
    hub = f"""
<section aria-labelledby="gh-ee" class="panel"><h2 id="gh-ee">{ic("heart")} From Ed and Eunice</h2>
<p>This guide is named for Ed and Eunice Vought, who have helped people with family history for years. This space is saved for their own tips, stories and favorite sources, in their own words, when they're ready to share them.</p>
<p>Their books: {ext(BOOKS, "voughtbooks.com")}.</p></section>
<section aria-labelledby="gh-5"><h2 id="gh-5">{ic("bigarrow")} Start in five steps</h2>{first_steps}<p>It's free. You don't need to pay for anything to get started.</p></section>
<section aria-labelledby="lessons" id="lessons"><h2 id="lessons">{ic("school")} Lessons</h2><p class="lead2">Take them in order, or jump to the one you need.</p>{tiles(lesson_tiles)}</section>
<section aria-labelledby="gh-r"><h2 id="gh-r">{ic("search")} Find records</h2>{tiles([
 ("records.html", "search", "Where records are", "Free and paid", "tile-blue"),
 ("places.html", "map_pin", "Places to go", "Libraries, archives", ""),
 ("world.html", "globe", "Other countries", "Nearly 100 countries", ""),
 ("dna.html", "medical", "DNA tests", "What each one shows", ""),
])}</section>
<section aria-labelledby="states" id="states"><h2 id="states">{ic("map_pin")} Your state</h2>
<p class="lead2">Where each state's birth and death records are, its state archives and its free help centers.</p>{statemap("../")}
<details><summary>All states as a list</summary>{pills("../")}</details></section>
<section aria-labelledby="gh-you"><h2 id="gh-you">{ic("peer_support")} Guides made for who you are</h2>{checklist([
 ("peer_support", f'<a href="african-american.html">African American family history</a>, and {ext("https://afromaps.org/", "Afromaps")} for Black communities.'),
 ("globe", f'<a href="native-american.html">Native American family history</a>, and {ext("https://ninas-map.com/", NINA)} for Native people.'),
 ("plane", '<a href="immigration.html">Immigrant ancestors</a> and <a href="world.html">research by country</a>.'),
 ("children", '<a href="adoptees.html">Adoptees and unknown parents</a>.'),
 ("veterans", f'<a href="military.html">Military records</a>, and the {ext("https://guide.vethomeguard.org/", "Veteran Resource Guide")} for veterans and families today.'),
])}</section>
{sources([ext(fs, "FamilySearch"), ext(nara, "National Archives: genealogy"), ext("https://www.cdc.gov/nchs/w2w/index.htm", "CDC: Where to Write for Vital Records"),
          ext("https://locations.familysearch.org/en/us", "FamilySearch: locations")],
         "<p>Every lesson and list in this guide links its sources. Found a mistake or a resource we missed? Email "
         "<a href=\"mailto:travis@vethomeguard.org?subject=Genealogy%20guide\">travis@vethomeguard.org</a>.</p>")}
"""
    URLS.append(page(f"{D}/index.html", "Ed and Eunice's genealogy guide: free family history lessons and records in every state | Earth Rules",
                     "Free lessons on how to trace your family tree, and where every record is kept: census, birth and death, military, immigration, DNA, all 50 states and nearly 100 countries.",
                     "EARTH RULES · FAMILY HISTORY", "Ed and Eunice's genealogy guide.",
                     "How to find your family's story, step by step, and every place the records are kept. Free for everyone.", hub,
                     crumbs=[("Earth Rules", SITE + "/"), ("Family history", f"{SITE}/{D}/index.html")]))
