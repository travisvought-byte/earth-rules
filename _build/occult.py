"""Witchcraft, tarot, astrology and the occult: what each practice is, how its practitioners say it works, how people
learn it, what outside research has found, why some people object to it, and where to find real groups, schools, shops,
museums and gatherings, Ohio first.
Asked for by the owner (Travis Vought, December 11, 2026): "map out witchcraft, tarot card readers, the occult,
information, resources, access, what each of them is really doing per outside sources or previous inside sources ...
horoscopes, tarot reading, how it all works, training, how to do it, why it's considered a cult, why people don't like it
or not." Built as an Earth Rules section (he prefers no new non-commercial sites); it can move to its own domain later.
Neutral and factual: practitioners' own words, outside research and critics side by side, each with its source. No paid
placement. Every source below was read on CHECKED; the facts used are in occult/sources.json. The directory is
occult/places.json (every field each source gave; pins only on real street addresses, geocoded by
scripts/geocode_occult.py in the Geocode occult places workflow)."""

import json, os, html

DIR = "occult"
HUB = f"{DIR}/index.html"
CHECKED = "December 11, 2026"
KICKER = "EARTH RULES · WITCHCRAFT, TAROT AND ASTROLOGY"
HERE = os.path.dirname(os.path.abspath(__file__))

PAGES = [
    ("witchcraft", "heart", "Witchcraft and Wicca", "Covens, solitaries, Pagan churches"),
    ("tarot", "book", "Tarot", "The cards, readings, what studies say"),
    ("astrology", "globe", "Astrology and horoscopes", "Signs, charts, the science"),
    ("ceremonial", "lock", "The occult orders", "Golden Dawn, Thelema, Rosicrucians, Satanism"),
    ("folk", "reuse", "Folk magic and Spiritualism", "Hoodoo, powwowing, mediums"),
    ("learn", "school", "How people learn it", "Books, classes, exams, seminaries"),
    ("research", "chart", "What the research says", "Tests, surveys, the Forer effect"),
    ("criticism", "differs", "Why people object", "Religion, the word cult, scams, insiders"),
    ("map", "map_pin", "Map and directory", "Groups, schools, shops, festivals"),
]

S = {k: (v["url"], v["title"] + ("" if v.get("primary") else " (secondary source)"))
     for k, v in json.load(open(os.path.join(HERE, DIR, "sources.json"))).items()}
PLACES = json.load(open(os.path.join(HERE, DIR, "places.json")))

KINDS = {"church": "Church or religious group", "org": "Organization", "association": "Professional association",
         "school": "School or course", "shop": "Shop", "museum": "Museum", "gathering": "Festival or gathering",
         "camp": "Camp or retreat"}
PRACTICES = {"pagan-wicca": "Witchcraft, Wicca and Paganism", "tarot": "Tarot", "astrology": "Astrology",
             "ceremonial": "Ceremonial magic and Thelema", "rosicrucian": "Rosicrucian", "theosophy": "Theosophy",
             "spiritualism": "Spiritualism and mediums", "satanism": "Satanism", "folk": "Folk magic and hoodoo",
             "general": "Several practices"}


def page_icons():
    d = {HUB: "globe"}
    d.update({f"{DIR}/{p[0]}.html": p[1] for p in PAGES})
    return d


def front_door(ic):
    return (f'<section aria-labelledby="oc-h" class="panel"><h2 id="oc-h">Witchcraft, tarot and astrology</h2>'
            f'<p class="lead2">3 in 10 Americans consult a horoscope, tarot or a fortune teller each year.</p>'
            f'<p>How each practice works by its own account, what tests have found, why critics object, and a map of real groups, '
            f'schools, shops and festivals.</p>'
            f'<div class="finder"><a href="{HUB}">{ic("globe")}<span>Start here</span></a>'
            f'<a href="{DIR}/criticism.html">{ic("differs")}<span>Why people object</span></a>'
            f'<a href="{DIR}/map.html">{ic("map_pin")}<span>Map</span></a></div></section>')


def esc(s):
    return html.escape(s or "", quote=True)


def build(page, ic, ext, checklist, tiles, URLS):
    crumb0 = [("Earth Rules", "https://earthrules.org/"), ("Witchcraft, tarot and astrology", "https://earthrules.org/" + HUB)]

    def sources(keys):
        items = "".join(f"<li>{ext(*S[k])}</li>" for k in keys)
        return (f'<section aria-labelledby="src-h"><h2 id="src-h">Sources</h2><ul class="src">{items}</ul>'
                f'<p class="checked">Checked {CHECKED}. Secondary sources are marked; a source that would not load is left out, not counted.</p></section>')

    def nextup(n):
        if n < len(PAGES):
            nx = PAGES[n]
            return (f'<nav class="nextup rg-world" aria-label="Next up"><a class="nx" href="{nx[0]}.html">'
                    f'<small>Part {n + 1} of {len(PAGES)}</small><b>{nx[2]}</b>{ic("bigarrow")}</a>'
                    f'<a class="all" href="index.html">All parts</a></nav>')
        return (f'<nav class="nextup rg-world" aria-label="Next up"><a class="nx" href="index.html">'
                f'<small>That&rsquo;s all {len(PAGES)} parts</small><b>Back to the start</b>{ic("bigarrow")}</a></nav>')

    def tensec(what, todo):
        return (f'<section class="tensec rg-world" aria-labelledby="q-h"><h2 id="q-h">In 10 seconds</h2>'
                f'<p><strong>What it is:</strong> {what}</p><p><strong>What to know:</strong> {todo}</p></section>')

    def three(says, outside, critics):
        """The same three views on every practice, side by side, so the visitor decides."""
        return (f'<section aria-labelledby="v3-h"><h2 id="v3-h">{ic("differs")} Three views, side by side</h2>'
                f'<ul class="tiles oc-views"><li class="oc-view"><b>{ic("chat_q")} Practitioners say</b><span>{says}</span></li>'
                f'<li class="oc-view"><b>{ic("search")} Outside research found</b><span>{outside}</span></li>'
                f'<li class="oc-view"><b>{ic("megaphone")} Critics say</b><span>{critics}</span></li></ul></section>')

    def near(practices, title="Where to find it"):
        rows = [p for p in PLACES if p["practice"] in practices]
        rows.sort(key=lambda p: (p["state"] != "OH", p["state"], p["name"]))
        lis = "".join(f'<li><b>{esc(p["name"])}</b> ({esc(p["city"]) + ", " if p["city"] else ""}{esc(p["state"]) or "online"}): {esc(p["what"])}</li>'
                      for p in rows[:8])
        return (f'<section aria-labelledby="nr-h"><h2 id="nr-h">{ic("map_pin")} {title}</h2><ul>{lis}</ul>'
                f'<p><a href="map.html">See all {len(rows)} on the map and directory</a>, with addresses, websites and the source for each.</p></section>')

    def part(n, slug, title, desc, h1, lead, body, src):
        URLS.append(page(f"{DIR}/{slug}.html", f"{title} | Earth Rules", desc, f"{KICKER} · PART {n} OF {len(PAGES)}",
                         h1, lead, VIEW_CSS + body + nextup(n) + sources(src),
                         crumbs=crumb0 + [(PAGES[n - 1][2], f"https://earthrules.org/{DIR}/{slug}.html")]))

    VIEW_CSS = ('<style>.oc-views{grid-template-columns:repeat(auto-fit,minmax(min(250px,100%),1fr))}'
                '.oc-view{background:#fff;border:1px solid var(--line);border-top:5px solid #0f6b6b;border-radius:12px;padding:16px;display:flex;flex-direction:column;gap:8px}'
                '.oc-view b{display:flex;align-items:center;gap:8px;color:#0f6b6b}.oc-stat{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(170px,100%),1fr));gap:14px;list-style:none;padding:0}'
                '.oc-stat li{background:#fff;border:1px solid var(--line);border-radius:12px;padding:14px}.oc-stat .n{font:700 34px/1.1 Georgia,serif;color:#0f6b6b;display:block}</style>')

    def stats(items):
        return '<ul class="oc-stat">' + "".join(f'<li><span class="n">{n}</span>{t}</li>' for n, t in items) + "</ul>"

    # ---------------- hub ----------------
    hub_tiles = tiles([(f"{s}.html", i, t, d, "") for s, i, t, d in PAGES])
    hub = f"""{VIEW_CSS}
{tensec("Witchcraft, tarot, astrology and the occult are old and new practices that claim to read hidden patterns or work with unseen forces. Some are religions with churches and clergy; some are hobbies; some are businesses.",
        "Most Americans who use them say they do it for fun. Controlled tests have not found astrology or psychic readings to work better than chance, many religions forbid them, and fake psychics are a known scam. Several of these groups are legally recognized religions.")}
<section aria-labelledby="n-h"><h2 id="n-h">{ic("chart")} How many people do this</h2>
{stats([("30%", "of U.S. adults consult astrology, tarot or a fortune teller at least once a year (Pew, 2024 survey)"),
        ("28%", "read a horoscope or consult astrology yearly; 11% use tarot; 6% see a fortune teller"),
        ("Nearly 1 in 4", "adults under 30 consult tarot cards at least yearly, compared with 3% of those 65 and older"),
        ("1%", "say they rely a lot on these for major life decisions; 20% say they do it mostly for fun")])}
<p>Pew found 27% of Americans believe in astrology, including 35% of women and 18% of men. In a separate Pew survey, about six in ten adults, including six in ten Christians, held at least one of four &ldquo;New Age&rdquo; beliefs: astrology, psychics, reincarnation or spiritual energy in objects.
Pagans and Wiccans are a much smaller group: about 682,000 Americans called themselves Pagan or Wiccan in the 2008 American Religious Identification Survey, the last count of its kind, and Pew&rsquo;s 2014 survey put them near 0.3% of adults.</p></section>
<section aria-labelledby="p-h"><h2 id="p-h">{ic("book")} Pick a part</h2>{hub_tiles}</section>
<section aria-labelledby="h-h"><h2 id="h-h">{ic("shield")} How this guide works</h2>
{checklist([("chat_q", "<strong>Their own words first.</strong> Each practice is described the way its own groups describe it, linked to them."),
            ("search", "<strong>Then outside tests.</strong> What controlled studies and surveys found, with the numbers."),
            ("megaphone", "<strong>Then critics and former insiders.</strong> Religious objections, scams, and people who left and spoke out."),
            ("yes", "<strong>You decide.</strong> Nothing here is paid placement, and no group is ranked.")])}
<p>For the beliefs of modern Pagans as a religion, see the <a href="{{P}}beliefs/paganism.html">Modern Paganism and Wicca</a> profile. To spot a fake psychic or a pressure pitch, see <a href="{{P}}scams.html">Scams</a> and <a href="{{P}}manipulation.html">Spot the trick</a>.</p></section>"""
    URLS.append(page(HUB, "Witchcraft, tarot, astrology and the occult: how it works and what critics say | Earth Rules",
                     "A neutral guide to witchcraft and Wicca, tarot, astrology and horoscopes, occult orders, folk magic and Spiritualism: "
                     "how each works by its own account, how people learn it, what research found, why critics object, and a map of real groups.",
                     KICKER, "Witchcraft, tarot and astrology.",
                     "What each practice is, how its people say it works, what outside tests found, and why some people object.",
                     hub + sources(["pew_astro", "pew_newage", "pagan_count"]), crumbs=crumb0))

    # ---------------- 1 witchcraft ----------------
    body = f"""{tensec("Modern witchcraft is mostly Wicca and related Pagan religions: small groups called covens, or people practicing alone, who hold seasonal rituals and honor a Goddess and old gods.",
        "Wicca took its modern form in England in the 1950s. U.S. courts and the Department of Veterans Affairs treat it as a religion.")}
<section aria-labelledby="w1"><h2 id="w1">{ic("calendar")} Where it came from</h2>
<p>Gerald Gardner said in 1951 that a pagan witch religion had survived in secret and that he had been initiated into a coven in 1939. Historian Ronald Hutton says no evidence has confirmed that coven, that Gardner is the only known source for the religion, and that it kept changing through the 1950s. He calls Wicca &ldquo;a viable and successful&rdquo; new religion. A 2004 review of his work in <i>Christianity Today</i> reported that many educated Pagan leaders accept their religion is new.</p>
<p>Historians since the 1970s have also shown that the people accused in the old witch trials were not practicing a surviving pagan religion. In Salem, Massachusetts, in 1692, more than 200 people were accused and 20 were executed.</p></section>
<section aria-labelledby="w2"><h2 id="w2">{ic("peer_support")} How it is organized</h2>
<p>The Covenant of the Goddess, founded in California in 1975, describes itself as a confederation of covens and solitary practitioners who worship the Goddess and the old gods, and it issues ministerial credentials to qualified clergy. Circle Sanctuary in Wisconsin is an IRS-recognized church with a nature preserve and holds seasonal rituals and the yearly Pagan Spirit Gathering. Druid and Heathen (Norse) groups such as &Aacute;r nDra&iacute;ocht F&eacute;in and The Troth are related Pagan religions with local groups and clergy training.</p></section>
<section aria-labelledby="w3"><h2 id="w3">{ic("rights_legal")} Its legal standing</h2>
<p>In <i>Dettmer v. Landon</i> (1986), a federal appeals court agreed that the Church of Wicca&rsquo;s doctrine is a religion protected by the First Amendment, though it let a prison keep candles and incense from an inmate for security reasons. In 2007 the VA settled a lawsuit and added the Wiccan pentacle to the emblems allowed on veterans&rsquo; government headstones.</p></section>
{three("It is a nature religion of seasonal ritual, personal practice and the Goddess and old gods, led by its own clergy.",
       "Historians agree Wicca is modern, not ancient. Pew counts Pagans and Wiccans at about 0.3% of U.S. adults.",
       "The Catholic Catechism calls magic and sorcery gravely contrary to religion. Others object to borrowing sacred items such as white sage from Native tribes.")}
{near(["pagan-wicca"])}"""
    part(1, "witchcraft", "Witchcraft and Wicca: where it came from and how it works",
         "Modern witchcraft and Wicca explained: Gerald Gardner, covens and solitaries, Pagan churches, its legal standing as a religion, and what historians and critics say.",
         "Witchcraft and Wicca.", "Where modern witchcraft came from, how its groups work, and its legal standing.", body,
         ["wicca_history", "hutton_insider", "witch_trials", "cog", "dettmer", "va_pentacle", "pagan_count", "catechism", "appropriation"])

    # ---------------- 2 tarot ----------------
    body = f"""{tensec("Tarot is a deck of 78 cards first made for card games in 15th-century Italy. Since the 1800s, people have also used it for fortune-telling and, more recently, for self-reflection.",
        "About 11% of U.S. adults consult tarot each year, and nearly a quarter of adults under 30. Studies of psychic-style readings point to cold reading and the Barnum effect.")}
<section aria-labelledby="t1"><h2 id="t1">{ic("calendar")} Where the cards came from</h2>
<p>The Metropolitan Museum of Art traces the earliest tarot references to the 1440s and 1450s in Venice, Milan, Florence and Urbino. A deck had the four standard Italian suits (56 cards), plus a fool and 21 picture trump cards. The tie to fortune-telling and the occult came only in the 19th century.</p></section>
<section aria-labelledby="t2"><h2 id="t2">{ic("chat_q")} How a reading works</h2>
<ol class="ai-steps"><li>The reader or the person asking shuffles the deck while thinking of a question.</li>
<li>Cards are laid out in a pattern called a spread. Beginner spreads use one to three cards.</li>
<li>Each card has traditional meanings, and the reader also looks at its position and picture.</li>
<li>The reader ties the meanings to the question. Some readers, like the users in the 2009 study below, treat the cards as a prompt for reflection rather than a prediction.</li></ol>
<p>The Tarot Certification Board of America&rsquo;s first level, before it went inactive, tested upright card keywords and one- to three-card readings.</p></section>
{three("The cards open up a question, bring insight and help people think through choices.",
       "A 1988 review describes cold reading: a reader makes calculated guesses and adjusts to the client&rsquo;s reactions, which feels uniquely accurate. A 2009 University of Victoria study of four regular users found tarot helped them reflect in hard times; it was a small study, not a trial.",
       "Christian teaching forbids divination. Fortune-telling for money is a crime in New York unless it is only for entertainment.")}
{near(["tarot", "general"], "Where to find readers and classes")}"""
    part(2, "tarot", "Tarot cards: history, how a reading works, and what studies say",
         "Tarot explained: its 15th-century card game origins, how a reading works, how many Americans use it, cold reading research and where to learn.",
         "Tarot.", "Where the cards came from, how a reading works, and what researchers and critics say.", body,
         ["tarot_history", "golden_dawn", "pew_astro", "ata_tarot", "tarot_study", "tarot_therapy", "deut18", "fortune_law"])

    # ---------------- 3 astrology ----------------
    body = f"""{tensec("Astrology holds that the positions of the sun, moon and planets at your birth describe your character and the events in your life. A horoscope is a reading based on that chart; newspaper horoscopes go by sun sign alone.",
        "28% of U.S. adults consult astrology each year. Controlled tests since the 1980s have found astrologers do no better than chance. NASA says astrology is not a science.")}
<section aria-labelledby="a1"><h2 id="a1">{ic("globe")} How it works, by its own account</h2>
<p>More than 3,000 years ago the Babylonians split the zodiac, the band of sky the sun crosses, into 12 equal parts to match their 12-month calendar, NASA explains. Your &ldquo;sign&rdquo; is the part the sun was in when you were born.</p>
<p>Professional astrologers go much further. The American Federation of Astrologers&rsquo; professional exam covers drawing a birth chart, progressions, solar returns, horary (answering a question from the chart of the moment it is asked), rectification (working out an unknown birth time), mundane (world events) and composite charts for couples.</p></section>
<section aria-labelledby="a2"><h2 id="a2">{ic("search")} What astronomers point out</h2>
<p>The sky has shifted since the signs were set because Earth&rsquo;s axis wobbles, so people born July 23 to August 22 are no longer born under Leo. The Babylonians also left out a 13th constellation, Ophiuchus, and the sun spends about 45 days in Virgo but only about 7 in Scorpius. NASA says it did not change anyone&rsquo;s sign; &ldquo;we just did the math.&rdquo;</p></section>
{three("The chart is a map of the sky at birth that describes tendencies and timing, not fixed fate.",
       "In a 1985 double-blind test in <i>Nature</i>, astrologers matched birth charts to personality profiles correctly 34% of the time, about the 33% expected by chance. A 2003 review of more than 40 controlled studies found the same.",
       "Christian and Catholic teaching rejects horoscopes and astrology as divination.")}
{near(["astrology"], "Astrology groups and schools")}"""
    part(3, "astrology", "Astrology and horoscopes: how they work and what the science says",
         "Astrology explained: signs, birth charts and horoscopes, the 13th constellation and the shifting sky, astrology exams, and what double-blind tests found.",
         "Astrology and horoscopes.", "How a chart is built, why the signs have shifted, and what tests found.", body,
         ["pew_astro", "nasa_zodiac", "afa_cert", "carlson", "dean_kelly", "catechism"])

    # ---------------- 4 ceremonial ----------------
    body = f"""{tensec("Occult orders teach ritual magic, symbolism and mysticism through grades of study. The best known are the Golden Dawn, Aleister Crowley&rsquo;s Thelema (the O.T.O.), the Rosicrucians and Theosophy. Modern Satanism is a separate, mostly atheist movement.",
        "Several of these groups are registered nonprofits and churches. Most Satanists, by their own account, do not worship a devil.")}
<section aria-labelledby="c1"><h2 id="c1">{ic("lock")} The Golden Dawn and Thelema</h2>
<p>The Hermetic Order of the Golden Dawn was founded in London in 1888, with a ten-grade system based on Kabbalah symbolism. Its members included the poet W. B. Yeats and A. E. Waite, and Aleister Crowley, who joined in 1898 and was expelled after trying to take over the London lodge in 1900. The German adept the founders said had authorized them may never have existed. Crowley went on to found his own orders; Ordo Templi Orientis USA, which follows his teaching, is today an IRS-recognized church with local bodies, including two in Ohio.</p></section>
<section aria-labelledby="c2"><h2 id="c2">{ic("book")} Rosicrucians and Theosophy</h2>
<p>The Rosicrucian Order AMORC, based at Rosicrucian Park in San Jose, California, teaches a home-study course in mysticism and runs the Rosicrucian Egyptian Museum. The Theosophical Society dates to New York in 1875; its American section is in Wheaton, Illinois, and a lodge in Parma says it has been active in the Cleveland area since 1921.</p></section>
<section aria-labelledby="c3"><h2 id="c3">{ic("differs")} Satanism</h2>
<p>The Church of Satan says Satanists don&rsquo;t worship the Devil and reject belief in gods; Satan is a symbol of pride and independence. The Satanic Temple, an IRS-recognized church, runs religious-liberty campaigns from Salem, Massachusetts. In 2018 several of its chapters split from it after a dispute over leadership, Salon reported.</p></section>
{three("Ritual, study and symbolism are paths to self-knowledge; Satanic groups describe Satan as a symbol, not a being.",
       "An FBI study of &ldquo;ritual abuse&rdquo; claims in 1992 found no evidence of any well-organized satanic cult.",
       "Many churches see ritual magic and Satanism as spiritually dangerous, and the Catholic Catechism warns against all magic.")}
{near(["ceremonial", "rosicrucian", "theosophy", "satanism"], "Orders and societies")}"""
    part(4, "ceremonial", "Occult orders: the Golden Dawn, Thelema, Rosicrucians, Theosophy and Satanism",
         "The occult orders explained: the Golden Dawn, Aleister Crowley and the O.T.O., Rosicrucians, Theosophy and modern Satanism, with what critics and the FBI found.",
         "The occult orders.", "The Golden Dawn, Thelema, Rosicrucians, Theosophy and Satanism, in their own words and others&rsquo;.", body,
         ["golden_dawn", "satanism", "tst_inside", "satanic_panic", "catechism"])

    # ---------------- 5 folk ----------------
    body = f"""{tensec("Folk magic is everyday ritual for healing, luck and protection, handed down in families. Hoodoo comes from enslaved African Americans; powwowing comes from the Pennsylvania Dutch. Spiritualism is a religion built around contacting the dead through mediums.",
        "Each has its own history and museums. Spiritualism has well-documented frauds, including a famous confession from a former medium.")}
<section aria-labelledby="f1"><h2 id="f1">{ic("heart")} Hoodoo</h2>
<p>The National Park Service describes hoodoo, also called root work and conjure, as a spiritual tradition created by enslaved African Americans, inspired by Central and West African religions and blended with Christianity. Practices include herbal healing, honoring ancestors, divination and protective charms. It is distinct from Vodou, though the words have overlapped.</p></section>
<section aria-labelledby="f2"><h2 id="f2">{ic("wrench")} Powwowing (Braucherei)</h2>
<p>Pennsylvania Dutch powwowing is ritual healing that mixes Christian prayers, gestures and everyday objects, for people and livestock, Glencairn Museum explains. Examples include removing warts with a potato timed to the moon and stopping bleeding by reciting scripture. It came with 18th-century German-speaking immigrants and was passed down by word of mouth. Some clergy took part; others condemned it.</p></section>
<section aria-labelledby="f3"><h2 id="f3">{ic("peer_support")} Spiritualism and mediums</h2>
<p>Spiritualist camps such as Lily Dale in New York and Cassadaga in Florida have certified mediums, Sunday services and classes. M. Lamar Keene, a well-known medium of the 1960s and 70s who learned at Camp Chesterfield in Indiana, confessed in his 1976 book <i>The Psychic Mafia</i> that mediums shared clients&rsquo; private details to fake &ldquo;hot readings.&rdquo;</p></section>
{three("Folk healing and contact with spirits bring comfort, protection and help from ancestors.",
       "Studies of readings point to cold reading and people accepting general statements as personal.",
       "The Bible forbids mediums and consulting the dead. Fake psychics have taken millions from grieving people.")}
{near(["folk", "spiritualism"], "Museums, camps and shops")}"""
    part(5, "folk", "Folk magic and Spiritualism: hoodoo, powwowing and mediums",
         "Folk magic and Spiritualism explained: hoodoo and conjure, Pennsylvania Dutch powwowing, Spiritualist camps and mediums, and what former insiders exposed.",
         "Folk magic and Spiritualism.", "Hoodoo, powwowing and the mediums of Spiritualism, with their history and their critics.", body,
         ["hoodoo", "braucherei", "keene", "tarot_study", "deut18"])

    # ---------------- 6 learn ----------------
    body = f"""{tensec("People learn these practices from books and teachers, in covens and local groups, and through paid courses, exams and seminaries.",
        "Certificates in these fields come from private groups, not government licenses, so check who issues one and what it tested.")}
<section aria-labelledby="l1"><h2 id="l1">{ic("globe")} Astrology</h2>
<ul><li><b>American Federation of Astrologers:</b> three exams in order, Advanced, Professional and Teacher, $25 each for members and $50 for others. The professional exam is open book, proctored and up to 8 hours.</li>
<li><b>NCGR:</b> four levels, from chart calculation to client consultation, taken in order online with a live proctor. The title is C.A., PAA-NCGR.</li>
<li><b>Kepler College:</b> a 130-credit professional diploma over three to four years of Zoom classes. It granted degrees from 2004 to 2012 under Washington State authorization, then stopped because it could not complete federal accreditation.</li></ul></section>
<section aria-labelledby="l2"><h2 id="l2">{ic("book")} Tarot</h2>
<p>The Tarot Certification Board of America offered seven levels, from Certified Apprentice Tarot Reader to Grand Master, at $50 to $75 a level. Author Benebell Wen reported in 2016 that the board had gone inactive and that newer certifiers were for-profit with no track record. Many readers learn from books and classes instead.</p></section>
<section aria-labelledby="l3"><h2 id="l3">{ic("school")} Witchcraft and Pagan ministry</h2>
<ul><li><b>Covens and groves:</b> local groups train members in their own tradition; national bodies such as the Covenant of the Goddess credential clergy.</li>
<li><b>Cherry Hill Seminary:</b> an online Pagan seminary, a 501(c)(3) since 2007, offering Master of Divinity tracks of 69 to 81 credit hours and a 48-hour Master of Pagan Studies. Accreditation is not stated on its degree page.</li></ul></section>
{checklist([("search", "<strong>Ask who issues the certificate</strong> and whether it is a nonprofit, a business or a school with accreditation."),
            ("dollar", "<strong>Know the full cost</strong> before you start, including exams and later levels."),
            ("lock", "<strong>Never pay to remove a curse</strong> or to have money &ldquo;cleansed.&rdquo; That is a known scam.")])}"""
    part(6, "learn", "How people learn astrology, tarot and witchcraft: courses, exams and certificates",
         "How people learn astrology, tarot and witchcraft: astrology exams and diplomas, tarot certification, covens, Pagan seminaries, and what a certificate means.",
         "How people learn it.", "Exams, courses, seminaries and local groups, and what each certificate actually means.", body,
         ["afa_cert", "ncgr", "kepler", "ata_tarot", "cog", "cherry_hill", "psychic_fraud_case"])

    # ---------------- 7 research ----------------
    body = f"""{tensec("Scientists have tested astrology and psychic readings for decades.",
        "Controlled tests have found results no better than chance. Researchers explain why readings still feel accurate: the Barnum or Forer effect and cold reading.")}
<section aria-labelledby="r1"><h2 id="r1">{ic("chart")} The tests</h2>
{stats([("34%", "correct when astrologers matched birth charts to personality profiles in a 1985 double-blind test; chance was 33%"),
        ("40+", "controlled studies reviewed in 2003: astrologers did no better than chance"),
        ("4.26 of 5", "how accurate students rated one identical personality sketch, taken from an astrology book, in 1949")])}
<p>In the 1985 test, published in <i>Nature</i>, 28 astrologers had predicted they would be right at least half the time, and their confidence did not predict correct matches. A large study of &ldquo;time twins,&rdquo; people born minutes apart, found none of the likenesses astrology predicts.</p></section>
<section aria-labelledby="r2"><h2 id="r2">{ic("chat_q")} Why it feels right</h2>
<ul><li><b>The Forer or Barnum effect:</b> people accept general descriptions as personal. Psychologist Bertram Forer gave 39 students the same sketch and they rated it 4.26 out of 5.</li>
<li><b>Cold reading:</b> a reader makes calculated guesses and adjusts to the client&rsquo;s reactions, a 1988 review explains. It may convince the reader too.</li>
<li><b>Self-reflection:</b> a small 2009 study found regular tarot users valued it as a way to think through hard times, whether or not it predicts anything.</li></ul></section>
<section aria-labelledby="r3"><h2 id="r3">{ic("peer_support")} What people believe</h2>
<p>Gallup found in 2005 that 25% of Americans believed in astrology and 21% in witches. Pew found 27% believed in astrology in 2024, down slightly from 29% in 2017.</p></section>"""
    part(7, "research", "What research says about astrology, tarot and psychics",
         "Controlled tests of astrology and psychic readings, the Forer (Barnum) effect, cold reading, and survey data on what Americans believe.",
         "What the research says.", "The controlled tests, and why readings feel accurate anyway.", body,
         ["carlson", "dean_kelly", "forer", "tarot_study", "tarot_therapy", "gallup_paranormal", "pew_astro", "pew_newage"])

    # ---------------- 8 criticism ----------------
    body = f"""{tensec("People object to these practices for religious reasons, because they don&rsquo;t pass scientific tests, because of scams, and because of harm done in a few groups. Others defend them as religious freedom.",
        "&ldquo;Cult&rdquo; is a loaded word. Scholars say &ldquo;new religious movement.&rdquo; Most objections are religious or scientific. Fraud by fake psychics is a separate crime that gets prosecuted.")}
<section aria-labelledby="k1"><h2 id="k1">{ic("book")} Religious objections</h2>
<p>Deuteronomy 18:10-12 forbids divination, fortune-telling, sorcery, mediums and consulting the dead and calls them an abomination. The Catholic Catechism (paragraphs 2116 and 2117) rejects horoscopes, astrology, palm reading, clairvoyance and mediums, and calls magic and sorcery gravely contrary to religion, even for healing.</p></section>
<section aria-labelledby="k2"><h2 id="k2">{ic("differs")} Why some call it a cult</h2>
<p>Encyclopaedia Britannica says &ldquo;new religious movement&rdquo; is the generally accepted term for what is sometimes called, often as an insult, a cult. In the 1980s and early 1990s, claims of organized satanic ritual abuse drew wide attention; an FBI investigator&rsquo;s 1992 guide found no evidence of any well-organized satanic cult and no bodies in the cases he knew of. Wicca won recognition as a religion in federal court in 1986 and on VA headstones in 2007.</p></section>
<section aria-labelledby="k3"><h2 id="k3">{ic("siren")} Scams and crimes</h2>
<ul><li><b>Fake psychics:</b> in 2013 a federal jury convicted Rose Marks of Fort Lauderdale in a $25 million scheme. She and relatives posed as fortune tellers, said curses caused victims&rsquo; problems, and took money to be &ldquo;cleansed.&rdquo;</li>
<li><b>Psychic hotlines:</b> in 2002 the promoters of the &ldquo;Miss Cleo&rdquo; lines agreed with the FTC to forgive about $500 million in charges and pay $5 million.</li>
<li><b>Fortune-telling laws:</b> New York makes fortune-telling for a fee a class B misdemeanor unless it is for entertainment only, and a bill to repeal that law is in committee.</li>
<li><b>Abuse in a group:</b> in 2012 a British court convicted a man who called himself high priest of a coven of sexually abusing girls in the 1970s.</li></ul>
<p>Spot the signs: anyone who says you are cursed, asks you to pay to lift it, or wants cash or jewelry to &ldquo;cleanse.&rdquo; See <a href="{{P}}scams.html">Scams</a>.</p></section>
<section aria-labelledby="k4"><h2 id="k4">{ic("megaphone")} Former insiders</h2>
<ul><li><b>M. Lamar Keene,</b> a former medium, confessed in <i>The Psychic Mafia</i> (1976) to faking readings with shared client files.</li>
<li><b>Doreen Virtue,</b> who sold tarot and oracle decks and ran certification courses, became a Christian in 2017 and publicly denounced tarot and fortune-telling. Her publisher took a book and its cards out of print, and former students said they felt betrayed.</li>
<li><b>Satanic Temple chapters</b> in Los Angeles and Portland cut ties in 2018 over a leadership dispute.</li></ul></section>
<section aria-labelledby="k5"><h2 id="k5">{ic("globe")} Harm from witch accusations</h2>
<p>The opposite problem is real too. In 2021 the UN Human Rights Council condemned killings, burnings and torture of people accused of witchcraft, with special concern for women, children, older people, disabled people and people with albinism, while asking countries to protect lawful religion. Native spokespeople have also objected to outsiders buying and burning white sage, a plant sacred to several tribes; demand has led to shortages.</p></section>"""
    part(8, "criticism", "Why people object to witchcraft, tarot and astrology, and why some call it a cult",
         "Religious objections, the word cult, the Satanic Panic, fake psychic scams and prosecutions, fortune-telling laws, former insiders and harm from witch accusations.",
         "Why people object.", "Religious objections, the cult question, scams and the people who left and spoke out.", body,
         ["deut18", "catechism", "cult_def", "satanic_panic", "dettmer", "va_pentacle", "psychic_fraud_case", "ftc_psychic", "fortune_law",
          "abuse_in_groups", "cog", "keene", "doreen_virtue", "tst_inside", "un_witchcraft", "appropriation"])

    # ---------------- 9 map ----------------
    states = sorted({p["state"] for p in PLACES if p["state"]})
    opts_state = "".join(f'<option value="{s}">{s}</option>' for s in states)
    opts_prac = "".join(f'<option value="{k}">{v}</option>' for k, v in PRACTICES.items() if any(p["practice"] == k for p in PLACES))
    opts_kind = "".join(f'<option value="{k}">{v}</option>' for k, v in KINDS.items() if any(p["kind"] == k for p in PLACES))

    def card(p):
        addr = ", ".join(x for x in [p["street"], p["city"], " ".join(x for x in [p["state"], p["zip"]] if x)] if x)
        bits = [f'<span class="pk">{KINDS.get(p["kind"], p["kind"])} · {PRACTICES.get(p["practice"], p["practice"])}</span>',
                f'<h3>{esc(p["name"])}</h3>', f'<p>{esc(p["what"])}</p>', "<ul>"]
        if addr:
            bits.append(f'<li>{ic("map_pin")}<span>{esc(addr)}</span></li>')
        if p["online"]:
            bits.append(f'<li>{ic("device")}<span>Online</span></li>')
        if p["when"]:
            bits.append(f'<li>{ic("calendar")}<span>{esc(p["when"])}</span></li>')
        if p["phone"]:
            bits.append(f'<li>{ic("phone")}<span><a href="tel:{esc(p["phone"].replace(" ", "").replace("(", "").replace(")", "").replace("-", ""))}">{esc(p["phone"])}</a></span></li>')
        if p["email"]:
            bits.append(f'<li>{ic("send")}<span><a href="mailto:{esc(p["email"])}">{esc(p["email"])}</a></span></li>')
        if p["website"]:
            bits.append(f'<li>{ic("link")}<span>{ext(esc(p["website"]), "Website")}</span></li>')
        if p["founded"]:
            bits.append(f'<li>{ic("calendar")}<span>Since {esc(p["founded"])}</span></li>')
        if p["registration"] or p["ein"]:
            reg = esc(p["registration"]) + (f" EIN {esc(p['ein'])}." if p["ein"] and p["ein"] not in p["registration"] else "")
            bits.append(f'<li>{ic("idcard")}<span>{reg}</span></li>')
        bits.append("</ul>")
        if p["caveat"]:
            bits.append(f'<p class="pc">{esc(p["caveat"])}</p>')
        src = ext(esc(p["source_url"]), esc(p["source_title"]) or "Source")
        if p["source2_url"]:
            src += " · " + ext(esc(p["source2_url"]), esc(p["source2_title"]) or "Second source")
        bits.append(f'<p class="ps">Source: {src}. Checked {CHECKED}.</p>')
        return (f'<li class="pl" id="{esc(p["id"])}" data-state="{esc(p["state"])}" data-practice="{esc(p["practice"])}" data-kind="{esc(p["kind"])}">'
                + "".join(bits) + "</li>")

    rows = sorted(PLACES, key=lambda p: (p["state"] != "OH", p["state"] or "ZZ", p["name"]))
    pins = [{"id": p["id"], "n": p["name"], "lat": p["lat"], "lon": p["lon"], "a": ", ".join(x for x in [p["street"], p["city"], p["state"]] if x),
             "s": p["state"], "p": p["practice"], "k": p["kind"]} for p in PLACES if p["pin"] and p["lat"] is not None]
    n_oh = sum(p["state"] == "OH" for p in PLACES)
    body = f"""<link rel="stylesheet" href="{{P}}assets/vendor/leaflet.css"><link rel="stylesheet" href="{{P}}assets/vendor/markercluster.css">
<style>#oc-map{{height:440px;border-radius:12px;border:1px solid var(--line);margin:10px 0}}.oc-f{{display:flex;flex-wrap:wrap;gap:12px;align-items:end}}
.oc-f label{{display:flex;flex-direction:column;font-weight:600;gap:4px}}.oc-f select{{min-height:44px;font-size:17px;padding:6px 10px;border:2px solid #4a5568;border-radius:8px;background:#fff;color:var(--ink)}}
ul.places{{list-style:none;padding:0;display:grid;gap:14px}}.pl{{background:#fff;border:1px solid var(--line);border-left:5px solid #0f6b6b;border-radius:10px;padding:14px 18px}}
.pl h3{{margin:4px 0}}.pl ul{{list-style:none;padding:0;margin:8px 0}}.pl ul li{{display:flex;gap:8px;align-items:flex-start;margin:4px 0}}.pl .ic{{width:22px;height:22px}}
.pk{{font-size:14px;letter-spacing:.5px;text-transform:uppercase;color:#0f6b6b;font-weight:700}}.pc{{background:#fff8e6;border-left:4px solid var(--gold);padding:6px 10px;font-size:16px}}.ps{{font-size:15px;color:var(--muted)}}</style>
{tensec(f"A directory of {len(PLACES)} real groups, churches, schools, shops, museums and festivals tied to witchcraft, tarot, astrology and the occult, {n_oh} of them in Ohio.",
        "Each listing comes from the group&rsquo;s own site, a government or nonprofit record, or a named news or tourism source, linked on the listing. Pins go only on real street addresses; mailing addresses and possible homes are left off the map. Nobody paid to be here.")}
<section aria-labelledby="m1"><h2 id="m1">{ic("map_pin")} Map</h2>
<p id="oc-map-note">{f"The map shows {len(pins)} places with a street address." if pins else "Map pins are being added."} The full list below works without the map.</p>
<div id="oc-map" role="region" aria-label="Map of the places listed below"></div>
<script type="application/json" id="oc-pins">{json.dumps(pins, ensure_ascii=False).replace("</", "<\\/")}</script></section>
<section aria-labelledby="m2"><h2 id="m2">{ic("search")} Directory</h2>
<form class="oc-f" onsubmit="return false"><label>State<select id="f-state"><option value="">All states</option>{opts_state}</select></label>
<label>Practice<select id="f-prac"><option value="">All practices</option>{opts_prac}</select></label>
<label>Kind<select id="f-kind"><option value="">All kinds</option>{opts_kind}</select></label></form>
<p id="oc-count" role="status" aria-live="polite">{len(PLACES)} places</p>
<ul class="places">{"".join(card(p) for p in rows)}</ul></section>
<section aria-labelledby="m3"><h2 id="m3">{ic("chat_q")} Missing a place, or something wrong?</h2>
<p>Groups, shops and festivals change often. <a href="mailto:travis@vethomeguard.org?subject=Earth%20Rules%20occult%20directory">Email a correction or a new listing</a> with a link to the group&rsquo;s own page or an official record. Listings are free and never ranked.</p></section>
<script src="{{P}}assets/vendor/leaflet.js" defer></script><script src="{{P}}assets/vendor/leaflet.markercluster.js" defer></script><script src="{{P}}assets/occult-map.js" defer></script>"""
    URLS.append(page(f"{DIR}/map.html", "Map of witchcraft, Pagan, tarot and astrology groups, shops and festivals | Earth Rules",
                     f"A free, sourced directory and map of {len(PLACES)} Pagan and Wiccan churches, astrology groups, tarot schools, metaphysical shops, "
                     f"museums and festivals, {n_oh} in Ohio, with addresses, websites and the source for each.",
                     f"{KICKER} · PART 9 OF {len(PAGES)}", "Map and directory.",
                     "Real groups, schools, shops, museums and festivals, each with its source. Filter by state, practice or kind.",
                     body + nextup(9),
                     crumbs=crumb0 + [("Map and directory", f"https://earthrules.org/{DIR}/map.html")]))
