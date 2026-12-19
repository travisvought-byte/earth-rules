"""Tardy School: Instruction for the Tardy. The front door of Earth Rules for neurodivergent minds, unconventional
thinkers and anyone who missed the practical lessons school should have taught. The description, the five principles
and the closing line are the owner's own words (Travis Vought, December 3, 2026); keep them as written.
Imported by build.py."""

import literacy
import phone
import whyfirst

PATH = "tardy-school/index.html"

# Owner's words, verbatim.
WHAT = ("An Earth Rules educational initiative designed for neurodivergent minds, unconventional thinkers, and anyone "
        "who missed the practical lessons that traditional education should have taught.")
PRINCIPLES = [
    ("chat_q", "Teach reasoning, not obedience."),
    ("navigation", "Teach independence, not conformity."),
    ("peer_support", "Explain social rules rather than assume everyone understands them."),
    ("sliders", "Accommodate different minds rather than demand identical behavior."),
    ("clock", "Recognize that learning late is better than never learning."),
]
CLOSING = "No deadlines. No judgment. No compulsory conformity."

# Earth Rules pages that fit each principle, as (path, short hint). Titles and icons come from the explore map.
GROUPS = [
    ("The unwritten rules, written down", [
        ("phone-calls.html", "What to say, with scripts"),
        ("greetings-manners.html", "Handshakes, gifts, tips"),
        ("friends.html", "Making and keeping them"),
        ("apologize.html", "Saying sorry, letting go"),
        ("disagree.html", "Argue without wrecking it"),
        ("how-people-work.html", "Why people do what they do"),
        ("whats-normal.html", "Real numbers on real life"),
    ]),
    ("Think it through yourself", [
        ("institutional-literacy/index.html", "How power really works"),
        ("critical-thinking.html", "Who says so? How?"),
        ("manipulation.html", "Persuasion, propaganda, bias"),
        ("learn.html", "Study your way, free classes"),
        ("learn-why-first.html", "Purpose before steps"),
        ("fine-print.html", "Read before you sign"),
        ("attention.html", "Your feed is built to hook you"),
    ]),
    ("What school skipped", [
        ("money.html", "Interest, credit, debt traps"),
        ("taxes.html", "Filing, step by step"),
        ("calendar.html", "What's due each month"),
        ("cheap-cooking.html", "Healthy food, small budget"),
        ("home-repairs.html", "Fixes anyone can do"),
        ("turning-18.html", "What changes at 18"),
    ]),
]

# Help built for neurodivergent people and their families on the sister guides (each page checked to exist).
MADE_FOR_YOU = [
    ("https://www.yogamomtalk.com/help.html#kids-differently", "children", "My child learns or grows differently",
     "Autism, ADHD, delays: Yoga Mom Talk"),
    ("https://mobilitytalk.org/special-education.html", "school", "School rights: IEPs and 504 plans", "Mobility Talk"),
    ("https://mobilitytalk.org/", "equipment", "Living with a disability", "Mobility Talk"),
]

HOME_DOOR = "tardy-school/index.html"


def front_door(ic):
    """The Tardy School panel on the Earth Rules home page."""
    return (f'<section aria-labelledby="tsd-h" class="panel"><h2 id="tsd-h">Tardy School</h2>'
            f'<p class="lead2">Instruction for the Tardy.</p>'
            f'<p>For neurodivergent minds, unconventional thinkers, and anyone who missed the practical lessons school '
            f'should have taught. {CLOSING}</p>'
            f'<div class="finder"><a href="{HOME_DOOR}">{ic("school")}<span>Start Tardy School</span></a></div></section>')


def build(page, ic, checklist, tiles, URLS, all_topics):
    known = {t[0]: t for t in all_topics}

    # Each tile shows "Learned" once the visitor marks that topic learned (assets/dex.js, kept on the device only),
    # and the bar above the tiles counts them, so people can see how far they've come.
    def group_tiles(items):
        return '<ul class="tiles">' + "".join(
            f'<li><a class="tile" href="{{P}}{path}" data-slug="{path}"><span class="pic">{ic(known[path][3])}</span>'
            f'<span class="tl">{known[path][1]}</span><span class="th">{hint}</span>'
            f'<span class="dx-done" hidden>{ic("yes")}<span>Learned</span></span></a></li>' for path, hint in items) + "</ul>"

    slugs = [path for _, items in GROUPS for path, _ in items]
    slugs = list(dict.fromkeys(slugs))
    progress = (f'<div class="dxprog" data-slugs="{" ".join(slugs)}"><p id="ts-prog"><strong>You\'ve learned '
                f'<span class="dx-n">0</span> of {len(slugs)}</strong> <span class="dx-hint">Open a lesson and tap '
                f'"Mark as learned" near the top to fill this up. It\'s saved on this device only.</span></p>'
                f'<progress max="{len(slugs)}" value="0" aria-labelledby="ts-prog"></progress></div>')

    def ext_tiles(items):
        return '<ul class="tiles">' + "".join(
            f'<li><a class="tile tile-blue" href="{h}" target="_blank" rel="noopener"><span class="pic">{ic(i)}</span>'
            f'<span class="tl">{w}</span><span class="th">{g}</span><span class="sr"> (opens in a new tab)</span></a></li>'
            for h, i, w, g in items) + "</ul>"

    groups = "".join(f'<h3>{g}</h3>{group_tiles(items)}' for g, items in GROUPS)
    body = f"""
<section aria-labelledby="ts-a" class="panel"><h2 id="ts-a">What this is</h2><p>{WHAT}</p></section>
<section aria-labelledby="ts-b"><h2 id="ts-b">Our philosophy</h2>{checklist(PRINCIPLES)}
<div class="panel"><p class="lead2" style="margin:0">{CLOSING}</p></div></section>
<section aria-labelledby="ts-e" class="panel"><h2 id="ts-e">Institutional Literacy 101</h2><p class="lead2">{literacy.PRINCIPLE}</p><p>Nine lessons on how power really works: who has it, what limits it, how to read the rules for yourself, and how to push back when an institution gets it wrong.</p><div class="finder"><a href="{{P}}{literacy.HUB}">{ic("rights_legal")}<span>Start Institutional Literacy 101</span></a></div></section>
<section aria-labelledby="ts-f" class="panel"><h2 id="ts-f">Phone calls without the freeze</h2><p class="lead2">Pick it up. Say who you are. Say what you're calling about.</p><p>What a phone is for, a short history from Bell to the cell phone, and fill-in-the-blank scripts for appointments, questions, voicemail and answering.</p><div class="finder"><a href="{{P}}{phone.PATH}">{ic("phone")}<span>Open the phone guide</span></a></div></section>
<section aria-labelledby="ts-g" class="panel"><h2 id="ts-g">Learn the why first</h2><p class="lead2">Know what it's for before you learn the steps.</p><p>Why being taught backwards makes things slide off, what that may mean for attention, and how to ask for the purpose first.</p><div class="finder"><a href="{{P}}{whyfirst.PATH}">{ic("navigation")}<span>Learn the why first</span></a></div></section>
<section aria-labelledby="ts-c"><h2 id="ts-c">Start anywhere</h2><p class="lead2">Tap a picture. Any order, any speed.</p>{progress}{groups}
<p>Or <a href="{{P}}explore.html">explore the whole manual</a>: {len(all_topics)} topics, learned in any order.</p></section>
<section aria-labelledby="ts-d"><h2 id="ts-d">Help made for you</h2><p>Free guides with help for neurodivergent kids, adults and families.</p>{ext_tiles(MADE_FOR_YOU)}</section>
"""
    URLS.append(page(PATH, "Tardy School: Instruction for the Tardy | Earth Rules",
                     "For neurodivergent minds, unconventional thinkers, and anyone who missed the practical lessons school "
                     "should have taught. No deadlines. No judgment.",
                     "EARTH RULES · TARDY SCHOOL", "Tardy School.", "Instruction for the Tardy.", body,
                     crumbs=[("Earth Rules", "https://earthrules.org/"), ("Tardy School", "https://earthrules.org/" + PATH)]))
