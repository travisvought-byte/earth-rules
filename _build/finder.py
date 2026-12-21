"""Ways in on the home page (December 19, 2026, owner direction to make the most-visited pages easier to use).

Benchmarked against USA.gov, state "new resident" checklists and other life-skills guides, which all let people start
from what is happening to them, search, and pick their state once. This module adds those three to Earth Rules:

- life_events(): "What's going on?" tiles, each opening the page that covers that moment. Only pages that exist.
- search_box(): a search over every page's title, description and section headings. The index is written by
  write_search_index() after the build, to assets/search.json, and searched on the device (assets/find.js). Nothing
  typed is sent anywhere. Without JavaScript the box stays hidden and a link to the full map of topics shows.
- state_picker(): pick a state once and it is remembered on this device; it lists this site's pages for that state
  and each sister guide's page for it, from _build/state_pages.json (written by scripts/state_pages.py).
"""
import html
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
STATES = json.load(open(os.path.join(HERE, "genealogy_states.json")))["states"]
BUSINESS = json.load(open(os.path.join(HERE, "business_states.json")))
_SP = os.path.join(HERE, "state_pages.json")
SISTER = json.load(open(_SP))["pages"] if os.path.exists(_SP) else {}

# (page, icon, words on the tile, small words). Each page is one Earth Rules already has.
LIFE_EVENTS = [
    ("moving.html", "transportation", "I'm moving", "Address, license, utilities"),
    ("turning-18.html", "idcard", "I just turned 18", "What changes, what to do"),
    ("work.html", "work_school", "Starting a job", "Forms, pay, your rights"),
    ("taxes.html", "dollar", "Taxes are due", "File free, deadlines"),
    ("rights/police.html", "shield", "Pulled over or arrested", "What to say and do"),
    ("rights/tenants.html", "housing", "Renting a place", "Lease, deposit, repairs"),
    ("credit.html", "chart", "Fixing my credit", "Reports, scores, debt"),
    ("coverage.html", "medical", "Need health coverage", "Medicaid, Marketplace, work"),
    ("pregnancy-birth.html", "children", "Having a baby", "Care, leave, paperwork"),
    ("diabetes.html", "medical", "Diagnosed with diabetes", "First steps, insulin costs"),
    ("marriage.html", "heart", "Getting married", "License, names, money"),
    ("when-someone-dies.html", "comfort", "Someone died", "First days, papers, estate"),
    ("scams.html", "lock", "Scammed or hacked", "Stop it, report it"),
    ("jury-duty.html", "rights_legal", "Jury duty notice", "What happens, pay, excuses"),
    ("business/index.html", "store", "Starting a business", "From idea to open"),
]


def life_events(ic, tiles):
    missing = [p for p, *_ in LIFE_EVENTS if not os.path.exists(os.path.join(os.path.dirname(HERE), p))]
    if missing:
        raise SystemExit(f"finder.LIFE_EVENTS points at pages that don't exist: {missing}")
    return ('<section aria-labelledby="le-h"><h2 id="le-h">What\'s going on?</h2>'
            '<p class="lead2">Start from what\'s happening. Each one opens a plain checklist with official sources.</p>'
            + tiles([(p, i, t, d, "") for p, i, t, d in LIFE_EVENTS]) + "</section>")


def search_box(ic, hid="find-h", heading="Search Earth Rules"):
    return (f'<section class="findbox" aria-labelledby="{hid}"><h2 id="{hid}">{ic("search")}<span>{heading}</span></h2>'
            f'<form class="find" role="search" data-find hidden onsubmit="return false">'
            f'<label for="{hid}-q">What do you need to know?</label>'
            f'<div class="findrow"><input id="{hid}-q" type="search" autocomplete="off" spellcheck="true" '
            f'placeholder="Try: W-2, eviction, passport" aria-describedby="{hid}-n">'
            f'</div><p id="{hid}-n" class="findn" role="status" aria-live="polite"></p>'
            f'<ul class="findres"></ul></form>'
            f'<p class="findalt">Or browse <a href="{{P}}explore.html">every topic on one map</a>.</p></section>')


def _state_data():
    out = {}
    for code, st in sorted(STATES.items(), key=lambda kv: kv[1]["name"]):
        row = {"n": st["name"], "s": st["slug"]}
        biz = BUSINESS.get(code)
        if biz and biz[2]:
            row["b"] = biz[2][0]
        for key in ("veterans", "disability", "moms", "native", "cannabis", "bingo"):
            u = SISTER.get(key, {}).get(code)
            if u:
                row[key[0:3]] = u
        out[code] = row
    return out


def state_picker(ic, hid="st-h"):
    """The state picker. {P} is replaced by the page builder with the path back to the site root."""
    opts = "".join(f'<option value="{c}">{html.escape(r["n"])}</option>' for c, r in _state_data().items())
    data = json.dumps(_state_data(), separators=(",", ":"))
    return (f'<section class="statepick" aria-labelledby="{hid}"><h2 id="{hid}">{ic("map_pin")}<span>Your state</span></h2>'
            f'<p>Some rules change at the state line. Pick your state once and this site remembers it on this device '
            f'(nothing is sent anywhere).</p>'
            f'<div class="stform" data-states hidden><label for="{hid}-sel">State</label>'
            f'<select id="{hid}-sel"><option value="">Choose a state</option>{opts}</select>'
            f'<div class="stout" aria-live="polite"></div></div>'
            f'<p class="stalt"><a href="{{P}}states/index.html">Rules by state</a> · '
            f'<a href="{{P}}help-groups.html#sg-states">Help groups in every state</a></p>'
            f'<script type="application/json" class="stdata">{data}</script></section>')


def _text(s):
    s = re.sub(r"<svg.*?</svg>", " ", s, flags=re.S)
    s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", html.unescape(s)).strip()


# Words too common to help a search; left out of each page's word list to keep the index small.
COMMON = set("""that this with from your have will they them their there what when where which while about would could
should than then into more most some such only also been being were does done each other many much make made very just
like over under after before because even every here know need want ways well work year years first take back call
help used uses using page pages read free sure said says still those these both same most once ever down make makes
yours keep goes going gets give gives good best right left long look looks lot lots mean means part people person
thing things time times today tell able away come comes else find found away into near next open says show shows""".split())


def write_search_index(root, urls, site):
    """assets/search.json: [path, title, description, headings, other words on the page] for every sitemap page."""
    rows = []
    for u in urls:
        path = u[len(site) + 1:] or "index.html"
        if path.endswith("/"):
            path += "index.html"
        full = os.path.join(root, path)
        if not os.path.exists(full) or path in ("index.html", "privacy.html"):
            continue
        s = open(full, encoding="utf-8").read()
        t = re.search(r"<title>(.*?)</title>", s, re.S)
        d = re.search(r'<meta name="description" content="([^"]*)"', s)
        main = s[s.find('<main id="main">'):s.find('<section class="email-signup"')]
        heads = [_text(h) for h in re.findall(r"<h2[^>]*>(.*?)</h2>", main, re.S)]
        heads = [h for h in heads if h and h not in ("Sources", "Get one short email a month")]
        heads += [_text(h) for h in re.findall(r"<h3[^>]*>(.*?)</h3>", main, re.S)][:30]
        body = main.split('aria-labelledby="src-h"')[0]
        seen, bag = set(), []
        for w in re.findall(r"[a-z][a-z0-9'-]{3,}", _text(body).lower()):
            if w not in seen and w not in COMMON:
                seen.add(w)
                bag.append(w)
        title = re.sub(r"\s*\|\s*Earth Rules\s*$", "", html.unescape(t.group(1)).strip()) if t else path
        # One-per-state pages repeat the same words, so they are found by title and headings only.
        if re.match(r"(genealogy/states|pets/states|help-groups)/", path):
            bag = []
        rows.append([path, title, html.unescape(d.group(1)) if d else "", " · ".join(heads)[:500], " ".join(bag[:130])])
    with open(os.path.join(root, "assets", "search.json"), "w", encoding="utf-8") as f:
        json.dump(rows, f, ensure_ascii=False, separators=(",", ":"))
    return len(rows)
