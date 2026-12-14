"""Country fact cards: one JSON file per country in _build/countries/, refreshed once a year.
Each figure carries the year it describes and the page it came from."""
import json
import os
import re

DIR = os.path.join(os.path.dirname(__file__), "countries")
CARDS = {}
for _f in sorted(os.listdir(DIR)):
    if _f.endswith(".json"):
        _d = json.load(open(os.path.join(DIR, _f), encoding="utf-8"))
        CARDS[_d["slug"]] = _d

FIELDS = [("population", "peer_support", "People"), ("capital", "map_pin", "Capital city"),
          ("languages", "language", "Languages"), ("money", "dollar", "Money"),
          ("government", "ballot", "Government"), ("religions", "book", "Beliefs"),
          ("life_expectancy", "heart", "How long people live")]

MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August",
          "September", "October", "November", "December"]


def page_path(slug):
    return "places/us.html" if slug == "united-states" else f"places/{slug}.html"


def href(num):
    """tel: link for a local number. '119 ext. 8' dials 119, pauses, then 8. # is escaped."""
    m = re.match(r"(.*?)\s*ext\.?\s*(\d+)$", num)
    main, extn = (m.group(1), m.group(2)) if m else (num, "")
    d = "".join(c for c in main if c.isdigit() or c in "+*#").replace("#", "%23")
    return f"tel:{d}" + (f",{extn}" if extn else "")


def checked_on(c):
    y, m = c["checked"].split("-")
    return f"{MONTHS[int(m) - 1]} {y}"


def card(slug, ic, ext):
    """The at-a-glance card. Each row: picture, label, plain value, then the year and its source."""
    c = CARDS[slug]
    rows = ""
    for key, icon, label in FIELDS:
        f = c["facts"][key]
        if not f["value"]:
            continue
        url, src = f["src"]
        rows += (f'<li><span class="pic">{ic(icon)}</span><span class="fc-l">{label}</span>'
                 f'<span class="fc-v">{f["value"]}</span>'
                 f'<span class="fc-s">{f["year"]} · {ext(url, src)}</span></li>')
    return (f'<section aria-labelledby="fc-h" class="factcard-wrap"><h2 id="fc-h">{ic("chart")} {c["name"]} at a glance</h2>'
            f'<ul class="factcard">{rows}</ul>'
            f'<p class="fc-note">Each figure shows the year it describes and where it came from. We check these every year. Last checked {checked_on(c)}.</p></section>')


def sources(c, ext):
    seen, out = set(), []
    for f in c["facts"].values():
        url, label = f["src"]
        if url and url not in seen:
            seen.add(url)
            out.append(ext(url, label))
    for url, label in c["help_src"]:
        if url and url not in seen:
            seen.add(url)
            out.append(ext(url, label))
    return out


def by_continent(cont):
    return [c for c in CARDS.values() if c["continent"] == cont]


def tiles_for(cont, prefix=""):
    """Tiles for the continent page. The US keeps its full guide."""
    out = []
    for c in sorted(by_continent(cont), key=lambda c: c["name"]):
        if c["slug"] == "united-states":
            continue
        out.append((f'{prefix}{c["slug"]}.html', "map_pin", c["name"], "Fact card and numbers", ""))
    return out


# Sister guides' pages for each country, read from their repos by scripts/sister_pages.py (only pages that exist).
SISTER = json.load(open(os.path.join(os.path.dirname(__file__), "sister_pages.json"), encoding="utf-8"))["pages"]

# One heading per topic, in this order. Each links the sister guide's page for that country.
# (key in SISTER, heading, icon, big words, guide name). Black communities: Afromaps' country pages can't be checked
# from its repo yet, so that heading waits until they can.
HUB = [("veterans", "Veterans", "veterans", "Veterans in {}", "Veteran Resource Guide"),
       ("disability", "Disability", "equipment", "Disability help in {}", "Mobility Talk"),
       ("moms", "Moms and families", "children", "Help for moms in {}", "Yoga Mom Talk"),
       ("indigenous", "Indigenous peoples", "map_pin", "Indigenous peoples in {}", "Nina's Map"),
       ("cannabis", "Cannabis law", "medical", "Cannabis laws in {}", "The Reefer")]

# People from these countries in the US: Yoga Mom Talk lists groups run by and for them in every state. Spanish-speaking
# countries go to its Latino and Hispanic section, Asian countries to its Asian American and Pacific Islander section.
LATINO = ("argentina", "chile", "colombia", "mexico", "peru")
AAPI = ("bangladesh", "china", "india", "indonesia", "japan", "pakistan", "philippines", "south-korea")

# Words in a country's "Beliefs" fact -> Earth Rules belief pages (beliefs/<slug>.html) that describe them.
BELIEF_WORDS = [("Christian", ("catholic", "evangelical", "mainline-protestant", "orthodox-christian")),
                ("Muslim", ("sunni-islam", "shia-islam")),
                ("Hindu", ("hinduism",)),
                ("Buddhist", ("buddhism",)),
                ("no religion", ("atheism", "agnosticism", "humanism"))]


def belief_pages(c):
    """Belief pages that match the religions in this country's facts, in the order the facts name them."""
    import beliefs
    text = c["facts"]["religions"]["value"]
    hits = sorted(((text.find(w), pages) for w, pages in BELIEF_WORDS if w in text), key=lambda x: x[0])
    return [beliefs.BY[s] for _, pages in hits for s in pages if s in beliefs.BY]


def hub(slug, ic, tiles):
    """Help for people in this country on the sister guides, one heading per topic. Empty topics are left out."""
    c = CARDS[slug]
    name = c["name"]
    out = []

    def ext_tiles(items):
        return '<ul class="tiles">' + "".join(
            f'<li><a class="tile" href="{h}" target="_blank" rel="noopener"><span class="pic">{ic(i)}</span>'
            f'<span class="tl">{t}</span><span class="th">{d}</span><span class="sr"> (opens in a new tab)</span></a></li>'
            for h, i, t, d in items) + "</ul>"

    for key, head, icon, words, guide in HUB:
        url = SISTER.get(key, {}).get(slug)
        if url:
            out.append((key, head, icon, ext_tiles([(url, icon, words.format(name), guide)])))
    if slug in LATINO or slug in AAPI:
        if slug in LATINO:
            url, words = "https://www.yogamomtalk.com/latino/index.html", "Latino and Hispanic family groups"
        else:
            url, words = "https://www.yogamomtalk.com/aapi/index.html", "Asian American and Pacific Islander family groups"
        out.append(("diaspora", "Diaspora groups in the US", "peer_support",
                    f'<p>From {name} and living in the United States? These groups are run by and for your community, in every state.</p>'
                    + ext_tiles([(url, "peer_support", words, "Yoga Mom Talk")])))
    bel = belief_pages(c)
    if bel:
        out.append(("beliefs", "Beliefs", "book",
                    f'<p>What the main faiths in {name} teach, in plain words.</p>'
                    + tiles([(f'../beliefs/{b["slug"]}.html', "book", b["name"], b["family"], "") for b in bel]
                            + [("../religions.html", "globe", "All world religions", "Compare them side by side", "")])))
    if not out:
        return ""
    body = "".join(f'<h3 id="hub-{k}">{ic(i)} {h}</h3>{t}' for k, h, i, t in out)
    return (f'<section aria-labelledby="hub-h"><h2 id="hub-h">{ic("link")} More for people in {name}</h2>'
            f'<p class="lead2">Free guides made for one group of people each, opened at their page for {name}.</p>{body}</section>')


def build(page, ic, ext, checked, tiles, URLS, continent_names):
    for slug, c in sorted(CARDS.items()):
        if slug == "united-states":
            continue  # its card goes on the existing US guide
        name = c["name"]
        em = tiles([(href(n), "siren", n, l, "tile-help") for n, l in c["emergency"]])
        if c["help"]:
            hl = tiles([(href(n), "crisis", n, l, "tile-calm") for n, l in c["help"]])
        else:
            hl = ""
        hl += (f'<p>{ext("https://findahelpline.com/", "Find A Helpline")} lists free, checked help lines here and in more than 150 other countries.</p>')
        note = f'<p class="lead2">{c["note"]}</p>' if c["note"] else ""
        cont = c["continent"]
        body = f"""{note}{card(slug, ic, ext)}
<section aria-labelledby="em-h"><h2 id="em-h">{ic("siren")} Emergency numbers</h2>{em}
<p>Save these in your phone when you arrive.</p></section>
<section aria-labelledby="hl-h"><h2 id="hl-h">{ic("crisis")} If you're struggling or not safe</h2>{hl}</section>
{hub(slug, ic, tiles)}
<section aria-labelledby="mr-h"><h2 id="mr-h">{ic("globe")} More about this part of the world</h2>{tiles([
            (f"{cont}.html", "globe", continent_names[cont], "Rights and numbers nearby", ""),
            ("../world-almanac.html", "chart", "World at a glance", "People, cities, languages", ""),
            ("world.html", "rights_legal", "True everywhere", "Rights every person has", "")])}</section>
{checked(sources(c, ext))}"""
        URLS.append(page(page_path(slug), f"{name}: facts, emergency numbers and help lines | Earth Rules",
                         f"{name} at a glance: people, capital, languages, money, government, beliefs and life expectancy, with the year and source for each, plus emergency and help numbers.",
                         f"EARTH RULES · {name.upper()}", f"{name}.", f"The basics on {name}, in plain words, with the numbers to call.", body))
