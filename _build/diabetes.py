"""Diabetes: practical help for adults newly diagnosed, told they have prediabetes, or caring for a spouse or parent.
A topic in the Body region, right after Checkups. Linked from Checkups, First aid, Body basics, Aging and caregiving,
Cooking cheap, Health coverage, Get help and the home page's "What's going on?" tiles.

Asked for by the owner (Travis Vought, December 21, 2026): diabetes help "should probably go as part of both Earth Rules
and Yoga Mom Talk and related sites, like getting people help for dealing with or supporting somebody with diabetes."

Rules for this page:
- Every fact rests on a source in S below, with the date it was read. No insulin or medication doses anywhere.
- Emergencies (low blood sugar, DKA) sit in their own section near the end, not in a banner at the top
  (owner direction, November 28, 2026).
- Insulin help and state copay caps come from Ephraim's Law's research files, copied unchanged into
  _build/diabetes/help_programs.json and _build/diabetes/state_caps.json (from travisvought-byte/EphraimsLaw data/).
  Every field is kept; each row cites its own official source and check date (all 51 rows, cap or no cap). Refresh by copying them again.
Imported by build.py."""
import html
import json
import os

PATH = "diabetes.html"
TITLE = "Diabetes"
HINT = "Help after a diagnosis"
ICON = "medical"
HERE = os.path.dirname(os.path.abspath(__file__))
PROGRAMS = json.load(open(os.path.join(HERE, "diabetes", "help_programs.json")))
CAPS = json.load(open(os.path.join(HERE, "diabetes", "state_caps.json")))
EL = "https://travisvought.com/ephraimslaw/"
EL_HELP = EL + "help.html"

# key: (url, label, date read). A stored copy's date is the date that copy was taken.
S = {
    "cdc-basics": ("https://www.cdc.gov/diabetes/about/index.html", "CDC: Diabetes basics", "December 21, 2026"),
    "uspstf": ("https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/screening-for-prediabetes-and-type-2-diabetes",
               "U.S. Preventive Services Task Force: screening for prediabetes and type 2 diabetes (2021)", "December 20, 2026"),
    "a1c": ("https://www.niddk.nih.gov/health-information/diagnostic-tests/a1c-test", "NIH (NIDDK): The A1C test and diabetes", "November 11, 2026"),
    "dpp": ("https://www.cdc.gov/diabetes-prevention/lifestyle-change-program/index.html",
            "CDC: National Diabetes Prevention Program lifestyle change program", "December 19, 2026"),
    "dpp-find": ("https://www.cdc.gov/diabetes-prevention/lifestyle-change-program/find-a-program.html",
                 "CDC: Find a lifestyle change program", "December 21, 2026"),
    "mdpp": ("https://www.medicare.gov/coverage/medicare-diabetes-prevention-program", "Medicare.gov: Medicare Diabetes Prevention Program", "December 18, 2026"),
    "dsmes": ("https://www.cdc.gov/diabetes/education-support-programs/index.html",
              "CDC: About diabetes self-management education and support (DSMES)", "November 27, 2026"),
    "dsmes-find": ("https://www.cdc.gov/diabetes/education-support-programs/find-a-dsmes-program.html", "CDC: Find a DSMES program", "December 7, 2026"),
    "dsmt": ("https://www.medicare.gov/coverage/diabetes-self-management-training", "Medicare.gov: Diabetes self-management training", "December 21, 2026"),
    "mc-insulin": ("https://www.medicare.gov/coverage/insulin", "Medicare.gov: Insulin", "December 21, 2026"),
    "cms-faq": ("https://www.cms.gov/files/document/frequently-asked-questions-medicare-part-d-insulin-benefit.pdf",
                "CMS: Medicare insulin cost-sharing changes in the prescription drug law (FAQ)", "November 30, 2026"),
    "eeoc": ("https://www.eeoc.gov/laws/guidance/diabetes-workplace-and-ada", "EEOC: Diabetes in the workplace and the ADA", "December 21, 2026"),
    "nhtsa": ("https://www.nhtsa.gov/sites/nhtsa.gov/files/9201d_diabetesfs_010813_v1a.pdf",
              "NHTSA: Driver fitness medical guidelines, diabetes", "December 21, 2026"),
    "fmcsa": ("https://www.fmcsa.dot.gov/regulations/fmcsa-streamlines-process-allowing-individuals-properly-managed-diabetes-operate",
              "FMCSA: commercial drivers with insulin-treated diabetes", "December 21, 2026"),
    "fmcsa-form": ("https://www.fmcsa.dot.gov/regulations/medical/insulin-treated-diabetes-mellitus-assessment-form-mcsa-5870",
                   "FMCSA: Insulin-Treated Diabetes Mellitus Assessment Form, MCSA-5870", "December 21, 2026"),
    "tsa-med": ("https://www.tsa.gov/travel/frequently-asked-questions/i-am-traveling-medication-are-there-any-requirements-i-should-be",
                "TSA: traveling with medication", "December 21, 2026"),
    "tsa-supplies": ("https://www.tsa.gov/travel/security-screening/whatcanibring/items/insulin-supplies", "TSA: insulin supplies", "December 21, 2026"),
    "tsa-cares": ("https://www.tsa.gov/travel/frequently-asked-questions/i-need-special-assistance-during-screening-whom-can-i-contact",
                  "TSA Cares: help during screening", "December 21, 2026"),
    "plate": ("https://www.cdc.gov/diabetes/healthy-eating/diabetes-meal-planning.html", "CDC: Diabetes meal planning", "December 21, 2026"),
    "caring": ("https://www.cdc.gov/diabetes/caring/index.html", "CDC: Helping friends and family with diabetes", "December 11, 2026"),
    "far": ("https://www.cdc.gov/diabetes/caring/help-diabetes-when-you-live-apart.html",
            "CDC: Helping a loved one with diabetes when you live far apart (linked from CDC's caring page)", "December 11, 2026"),
    "low": ("https://www.cdc.gov/diabetes/about/low-blood-sugar-hypoglycemia.html", "CDC: Low blood sugar (hypoglycemia)", "December 20, 2026"),
    "low-tx": ("https://www.cdc.gov/diabetes/treatment/treatment-low-blood-sugar-hypoglycemia.html",
               "CDC: Treatment of low blood sugar", "December 20, 2026"),
    "dka": ("https://www.cdc.gov/diabetes/about/diabetic-ketoacidosis.html", "CDC: Diabetic ketoacidosis", "December 21, 2026"),
    "sdpi": ("https://www.ihs.gov/sdpi/", "Indian Health Service: Special Diabetes Program for Indians", "December 21, 2026"),
    "sdpi-fact": ("https://www.ihs.gov/newsroom/factsheets/diabetes/", "Indian Health Service: SDPI fact sheet", "December 21, 2026"),
    "el": (EL_HELP, "Ephraim's Law: Get insulin now (program and state cap research, each row with its own source)", "December 21, 2026"),
}

PICK = [
    ("calendar", "Just diagnosed", "First steps, free classes", "#after"),
    ("chart", "Told I have prediabetes", "Cut the risk in half", "#prevent"),
    ("dollar", "Can't afford insulin", "$35 and free programs", "#insulin"),
    ("heart", "Helping someone", "Spouse, parent, friend", "#support"),
    ("work_school", "Work, driving, flying", "Your rights", "#rights"),
    ("siren", "Lows and DKA", "Signs, what to do", "#emergency"),
]

TYPES = [
    ("clock", "Type 2", "The body doesn't use insulin well. It builds over years, often with no symptoms, and is about 90% to 95% of cases. Usually found in adults, more and more in young people too."),
    ("medical", "Type 1", "The immune system stops the body from making insulin, so insulin is needed every day. About 5% to 10% of cases. Often found in children and young adults, but it can start at any age. No one knows how to prevent it yet."),
    ("children", "Gestational", "Starts during pregnancy in someone who didn't have diabetes before. It usually goes away after birth, but raises the mother's chance of type 2 later."),
    ("chart", "Prediabetes", "Blood sugar higher than normal, but not high enough to be type 2. It raises the risk of type 2, heart disease and stroke. Lifestyle changes can lower that risk (see below)."),
]

A1C_SVG = """<figure class="dz-fig"><svg viewBox="0 0 640 120" width="100%" role="img" aria-labelledby="a1c-t a1c-d" focusable="false">
<title id="a1c-t">A1C test results</title><desc id="a1c-d">A bar in three parts. Below 5.7 percent is normal. 5.7 to 6.4 percent is prediabetes. 6.5 percent or above is diabetes.</desc>
<rect x="0" y="20" width="250" height="56" rx="8" fill="#d9ecdf" stroke="#2f6b4f" stroke-width="2"/>
<rect x="250" y="20" width="190" height="56" fill="#fbecc8" stroke="#8a5f10" stroke-width="2"/>
<rect x="440" y="20" width="200" height="56" rx="8" fill="#f6d9d6" stroke="#a3261b" stroke-width="2"/>
<text x="125" y="46" text-anchor="middle" font-size="20" font-weight="700" fill="#17423b">Normal</text>
<text x="125" y="68" text-anchor="middle" font-size="17" fill="#1f2d2a">below 5.7%</text>
<text x="345" y="46" text-anchor="middle" font-size="20" font-weight="700" fill="#5c3f0a">Prediabetes</text>
<text x="345" y="68" text-anchor="middle" font-size="17" fill="#1f2d2a">5.7% to 6.4%</text>
<text x="540" y="46" text-anchor="middle" font-size="20" font-weight="700" fill="#7a1c14">Diabetes</text>
<text x="540" y="68" text-anchor="middle" font-size="17" fill="#1f2d2a">6.5% or above</text>
<text x="0" y="104" font-size="16" fill="#4b5a55">Average blood sugar over about the last 3 months</text>
</svg></figure>"""

PLATE_SVG = """<figure class="dz-fig dz-plate"><svg viewBox="0 0 320 320" width="280" height="280" role="img" aria-labelledby="pl-t pl-d" focusable="false">
<title id="pl-t">The diabetes plate</title><desc id="pl-d">A 9-inch plate. Half is non-starchy vegetables such as salad, green beans and broccoli. One quarter is lean protein such as chicken, beans, tofu or eggs. One quarter is carb foods. Water or a low-calorie drink on the side.</desc>
<circle cx="160" cy="160" r="150" fill="#ffffff" stroke="#4b5a55" stroke-width="4"/>
<path d="M160 10 A150 150 0 0 0 160 310 Z" fill="#d9ecdf" stroke="#2f6b4f" stroke-width="3"/>
<path d="M160 160 L160 10 A150 150 0 0 1 310 160 Z" fill="#e3eef3" stroke="#1d5a72" stroke-width="3"/>
<path d="M160 160 L310 160 A150 150 0 0 1 160 310 Z" fill="#fbecc8" stroke="#8a5f10" stroke-width="3"/>
<text x="88" y="152" text-anchor="middle" font-size="20" font-weight="700" fill="#17423b">Vegetables</text>
<text x="88" y="176" text-anchor="middle" font-size="16" fill="#1f2d2a">half the plate</text>
<text x="226" y="100" text-anchor="middle" font-size="19" font-weight="700" fill="#123f52">Protein</text>
<text x="226" y="122" text-anchor="middle" font-size="16" fill="#1f2d2a">one quarter</text>
<text x="226" y="218" text-anchor="middle" font-size="19" font-weight="700" fill="#5c3f0a">Carbs</text>
<text x="226" y="240" text-anchor="middle" font-size="16" fill="#1f2d2a">one quarter</text>
</svg><figcaption>Water or a low-calorie drink, such as unsweetened iced tea, on the side.</figcaption></figure>"""

CSS = """<style>
.dz-fig{margin:12px 0;max-width:660px}.dz-plate{text-align:center;max-width:320px}.dz-fig figcaption{color:var(--muted);font-size:16px}
.dz-types{list-style:none;padding:0}.dz-types h3{margin:0}
.dz-small{font-size:16px}.dz-tbl td,.dz-tbl th{vertical-align:top}
</style>"""


def page_icons():
    return {PATH: ICON}


def _iso(d):
    """2026-12-21 -> December 21, 2026."""
    import datetime
    try:
        return datetime.date.fromisoformat(d).strftime("%B %-d, %Y")
    except (ValueError, TypeError):
        return d


def build(page, ic, ext, checklist, tiles, URLS):
    e = html.escape

    def src(k, text=None):
        u, label, _ = S[k]
        return ext(u, text or label)

    pick = '<ul class="tiles">' + "".join(
        f'<li><a class="tile" href="{h}"><span class="pic">{ic(i)}</span><span class="tl">{t}</span><span class="th">{d}</span></a></li>'
        for i, t, d, h in PICK) + "</ul>"

    types = '<ul class="grid dz-types">' + "".join(
        f'<li class="card"><div class="iconrow">{ic(i)}<h3>{t}</h3></div><p>{d}</p></li>' for i, t, d in TYPES) + "</ul>"

    # ---- insulin programs, from Ephraim's Law's help_programs.json (every field shown) ----
    prow = []
    for p in PROGRAMS["programs"]:
        srcs = "; ".join(ext(s["url"], e(s["label"])) for s in p["sources"])
        phone = e(p["phone"]) if p.get("phone") else "Not listed by the source"
        note = f'<br><span class="dz-small">Note: {e(p["notes"])}</span>' if p.get("notes") else ""
        prow.append(
            f'<tr><th scope="row">{ext(p["url"], e(p["name"]))}<br><span class="dz-small">{e(p["run_by"])}</span></th>'
            f'<td>{e(p["who_qualifies"])}</td><td><strong>{e(p["cost"])}</strong></td>'
            f'<td>{e(p["how"])}<br><span class="dz-small">Phone: {phone}</span>{note}</td>'
            f'<td class="dz-small">{srcs}. Checked {_iso(p["checked"])}.</td></tr>')
    ptable = ('<table class="dz-tbl"><caption>Insulin help programs, from Ephraim\'s Law research</caption><thead><tr>'
              '<th scope="col">Program</th><th scope="col">Who qualifies</th><th scope="col">What you pay</th>'
              '<th scope="col">How to get it</th><th scope="col">Source</th></tr></thead><tbody>' + "".join(prow) + "</tbody></table>")

    # ---- state caps, from Ephraim's Law's state_caps.json (every field shown) ----
    crow = []
    n_cap = sum(1 for s in CAPS["states"] if s.get("status") == "cap" and s["state"] != "District of Columbia")
    n_none = sum(1 for s in CAPS["states"] if s.get("status") != "cap")
    for s in CAPS["states"]:
        srcs = "; ".join(ext(x["url"], e(x["label"])) + (f' ({e(x["kind"])})' if x.get("kind") else "") for x in s["sources"])
        if s.get("places_checked"):
            srcs = (srcs + ". " if srcs else "") + "Official sites checked: " + e(s["places_checked"])
        extra = ""
        if s.get("notes"):
            extra += f'<br><span class="dz-small">{e(s["notes"])}</span>'
        if s.get("unconfirmed"):
            extra += f'<br><span class="dz-small"><strong>Not yet confirmed:</strong> {e(s["unconfirmed"])}</span>'
        if s.get("status") == "cap":
            capcell = f'<strong>{e(s["cap"])}</strong>'
            who = e(s.get("covers", ""))
            if s.get("plans"):
                who += f'<br><strong>Plans:</strong> {e(s["plans"])}'
            lawcell = e(s.get("law") or "Not named by the source") + f'<br><span class="dz-small">In effect: {e(s.get("effective") or "Not stated")}</span>'
            emerg = e(s.get("emergency_supply") or "None in the law")
        else:
            capcell = '<strong>No state cap</strong>'
            who = "Only federal rules apply (Medicare's $35 cap, and drugmaker programs above)."
            lawcell = e(s.get("law") or "No state law found")
            emerg = "None in state law"
        crow.append(
            f'<tr><th scope="row">{e(s["state"])}</th><td>{capcell}</td>'
            f'<td class="dz-small">{who}{extra}</td><td class="dz-small">{lawcell}</td>'
            f'<td class="dz-small">{emerg}</td>'
            f'<td class="dz-small">{srcs}. Checked {_iso(s["checked"])}.</td></tr>')
    ctable = ('<table class="dz-tbl"><caption>Insulin copay caps in all 50 states and D.C., each from the state\'s own law</caption><thead><tr>'
              '<th scope="col">State</th><th scope="col">Cap</th><th scope="col">What it covers and which plans</th>'
              '<th scope="col">Law</th><th scope="col">Emergency supply</th><th scope="col">Source</th></tr></thead><tbody>'
              + "".join(crow) + "</tbody></table>")

    made_for = tiles([
        ("https://www.yogamomtalk.com/help/diabetes.html", "children", "Mom or parent", "Yoga Mom Talk", ""),
        ("https://guide.vethomeguard.org/diabetes.html", "veterans", "Veteran or military family", "Veteran Resource Guide", ""),
        ("https://mobilitytalk.org/diabetes-disability.html", "equipment", "Amputation, vision loss or disability", "Mobility Talk", ""),
        ("https://ninas-map.com/help.html#health", "map_pin", "Native American or Indigenous", "Nina's Map: Native health care", ""),
        ("https://afromaps.org/", "independent_living", "Black, or building Black community", "Afromaps", ""),
        (EL, "dollar", "Insulin prices and votes", "Ephraim's Law", ""),
    ])

    srclist = "".join(f"<li>{ext(u, t)}. Read {d}.</li>" for u, t, d in S.values())

    body = CSS + f"""<section class="tensec rg-body" aria-labelledby="q-h"><h2 id="q-h">In 10 seconds</h2>
<p><strong>What it is:</strong> Diabetes means your blood sugar runs too high because your body doesn't make enough insulin or can't use it well. More than 40 million Americans have it, and more than 1 in 4 of them don't know.</p>
<p><strong>What to do:</strong> Get tested if you're at risk, take the free or covered classes after a diagnosis, and never ration insulin: $35 and free programs exist. Tap what fits you below.</p></section>
<section aria-labelledby="pk-h"><h2 id="pk-h">Start with what fits you</h2>{pick}</section>

<section aria-labelledby="types"><h2 id="types">{ic("book")} The kinds of diabetes</h2>{types}
<p>About 2 in 5 adults have prediabetes, and about 8 in 10 of them don't know it.</p></section>

<section aria-labelledby="test"><h2 id="test">{ic("search")} Who should get tested, and the A1C</h2>{checklist([
 ("calendar", "The U.S. Preventive Services Task Force says adults <strong>35 to 70 who are overweight or have obesity</strong> should be screened for prediabetes and type 2 diabetes. For Asian Americans, doctors may use a lower weight threshold (a BMI of 23 instead of 25). Ask at your next <a href=\"{{P}}checkups.html\">checkup</a>."),
 ("chart", "The most common test is the <strong>A1C</strong>, a blood test that shows your average blood sugar over about the last 3 months."),
 ("yes", "A diagnosis needs a second test to confirm it, unless there are clear symptoms."),
])}{A1C_SVG}
<p class="note">The A1C can read wrong for some people: after blood loss or a transfusion, with very low iron, kidney or liver disease, or for people of African, Mediterranean or Southeast Asian descent who carry certain blood traits (like sickle cell or thalassemia in the family). If that's you, ask your doctor whether a different test fits better.</p></section>

<section aria-labelledby="prevent"><h2 id="prevent">{ic("chart")} Prediabetes: cut your risk in half</h2>
<p>CDC's National Diabetes Prevention Program is a year-long class with a coach and a group, built to stop type 2 before it starts. Research shows the lifestyle changes it teaches can cut the risk of type 2 diabetes in half. It covers eating, stress and moving more, and it runs in person and online, live or on your own time.</p>{checklist([
 ("search", "Find a class near you, or online, with CDC's " + src("dpp-find", "find a program search") + ". You can search by city, state or ZIP and pick a language."),
 ("medical", "<strong>On Medicare?</strong> The Medicare Diabetes Prevention Program costs nothing if you qualify: an A1C of 5.7% to 6.4% (or a matching glucose test) in the past year, a BMI of 25 or more (23 or more if you're Asian), and no diabetes diagnosis. It's 16 weekly sessions over 6 months, then 6 monthly sessions."),
 ("dollar", "Not on Medicare? Ask the program what it costs and whether your insurance or employer covers it."),
])}</section>

<section aria-labelledby="after"><h2 id="after">{ic("calendar")} After a diagnosis: first steps</h2>
<ol class="steps">
<li>Ask your doctor for a referral to <strong>diabetes self-management education and support (DSMES)</strong>. CDC says right after a diagnosis is one of the key times to get it.</li>
<li>Write down your questions: what your numbers mean, what your targets are, how and when to check your blood sugar, and what to do if it goes too low.</li>
<li>Find out what your plan covers for medicine, meters and supplies before you fill prescriptions. Help paying is <a href="#insulin">below</a>.</li>
<li>Tell the people you live with how to spot a low and what to do. See <a href="#emergency">emergencies</a>.</li>
<li>Keep your checkups. CDC says regular checkups help catch eye, kidney and nerve problems early.</li>
</ol>
<h3>{ic("school")} What DSMES is</h3>{checklist([
 ("chat_q", "A diabetes care and education specialist helps you build a plan around healthy eating, being active, taking medicine as prescribed, checking blood sugar, lowering the risk of problems, coping, and solving problems as they come up."),
 ("clock", "CDC says the key times to get it are right after a diagnosis, at doctor visits, when new problems show up, and when life changes make diabetes harder to manage."),
 ("medical", "<strong>Medicare covers it</strong> (Medicare calls it diabetes self-management training): up to 10 hours at first, 1 hour one-on-one and 9 hours in a group, then up to 2 hours each year after. You need an order from your doctor. You pay 20% of the Medicare-approved amount after the Part B deductible."),
 ("dollar", "Many private plans cover diabetes education too. Call the number on your insurance card and ask."),
 ("search", "Find a program with CDC's " + ext("https://dsmes-program-locator.cdc.gov/", "DSMES program locator") + ": search by state, city or ZIP, and filter by language and age."),
])}</section>

<section aria-labelledby="insulin"><h2 id="insulin">{ic("dollar")} Paying for insulin and supplies</h2>
<p class="panel"><strong>Never cut back on insulin to make it last.</strong> There are $35 programs, free programs and emergency supplies. Ephraim's Law keeps the full, up-to-date list: <a href="{EL_HELP}">Get insulin now</a>.</p>
<h3>{ic("medical")} On Medicare</h3>{checklist([
 ("yes", "You pay <strong>no more than $35 for a one-month supply</strong> of each insulin covered by Part D, or by Part B if you use an insulin pump covered as medical equipment. A 3-month supply is capped the same way, month by month."),
 ("yes", "There's no deductible for insulin, and the cap applies to everyone on Medicare who takes insulin, including people with Extra Help."),
 ("document", "The cap comes from the Inflation Reduction Act of 2022 (CMS calls it the prescription drug law). It started January 1, 2023 for Part D and July 1, 2023 for Part B."),
])}
<h3>{ic("funding")} Drugmaker programs and other help</h3>
<p>Each row comes from Ephraim's Law's research, with its own source and check date. Programs change, so confirm with the program before you count on it.</p>{ptable}
<p class="dz-small">Not yet covered in Ephraim's Law's research: {e("; ".join(x for x in PROGRAMS.get("not_researched", []) if not x.startswith("State insulin copay caps")))}.</p></section>

<section aria-labelledby="caps"><h2 id="caps">{ic("map_pin")} Insulin copay caps by state</h2>
<p>{n_cap} states and D.C. cap what you pay for insulin at the pharmacy; {n_none} states have no state cap. Each row below comes from the state's own law or insurance regulator, read on the date shown. <strong>Who these caps cover:</strong> state-regulated (fully insured) health plans. In plain words: if your job's health plan is <strong>self-funded</strong> (the employer pays the claims itself), a state cap usually doesn't reach it. Ask HR which kind you have. On Medicare, the federal $35 cap above applies in every state.</p>{ctable}
<p>Ohio, the Heart of America, has no state insulin cap; Ephraim's Law tracks the <a href="{EL_HELP}">bills waiting in the Ohio General Assembly</a>.</p></section>

<section aria-labelledby="rights"><h2 id="rights">{ic("rights_legal")} Your rights: work, driving, flying</h2>
<h3>{ic("work_school")} At work</h3>{checklist([
 ("yes", "The EEOC says people with diabetes should easily be found to have a disability under the Americans with Disabilities Act (ADA), even when insulin, pills or diet keep it under control. The ADA covers private employers with 15 or more workers and state and local governments. Some states reach smaller employers."),
 ("chat_q", "To ask for a change at work, you only have to tell your employer you need it because of diabetes. No special words or form. A family member, friend or doctor can ask for you."),
 ("wrench", "Examples the EEOC gives: a private place to test blood sugar or take insulin, a place to rest until your blood sugar is back to normal, breaks to eat, drink, test or take medicine, leave for treatment or diabetes classes, a changed schedule, a stool if nerve damage makes standing hard, or moving to an open job."),
 ("lock", "Before a job offer, an employer can't ask whether you have diabetes or use insulin."),
 ("clock", "To file a discrimination charge, you generally have <strong>180 days</strong>, or 300 days where a state or local agency also handles it. Federal workers have 45 days to contact an EEO counselor. More in <a href=\"{{P}}rights/workers.html\">your rights at work</a>."),
])}
<h3>{ic("transportation")} Driving</h3>{checklist([
 ("map_pin", "Each state's motor vehicle agency sets its own medical rules. Federal driver guidelines say insulin by itself is not a reason to take away a license; agencies focus mostly on low blood sugar episodes that needed someone else's help. Check your state's rules before you renew."),
 ("food", "Don't drive during a bad low or high. Keep fast sugar within reach in the car, take breaks and snacks on long drives, and learn your early warning signs."),
 ("idcard", "<strong>Commercial drivers:</strong> since 2018, drivers who take insulin can be certified for interstate driving without a federal exemption. Your treating clinician fills out " + src("fmcsa-form", "form MCSA-5870") + " for the medical examiner, and the certificate lasts up to 12 months."),
])}
<h3>{ic("plane")} Flying</h3>{checklist([
 ("yes", "TSA lets you bring medically necessary liquids, medicines and creams over 3.4 ounces in your carry-on. Take them out to be screened separately."),
 ("chat_q", "Tell the officer you have medical supplies, or an insulin pump or glucose monitor on your body."),
 ("document", "Labels aren't required, but clearly labeled medicine makes screening faster."),
 ("phone", "Want help at the checkpoint? Call TSA Cares at <a href=\"tel:18557872227\">(855) 787-2227</a> or use its online form, 72 hours before your flight."),
])}</section>

<section aria-labelledby="food"><h2 id="food">{ic("food")} Food, on a budget</h2>
<p>CDC's simplest way to build a meal is the plate method. Start with a 9-inch dinner plate, about the length of a business envelope.</p>{PLATE_SVG}
{checklist([
 ("food", "Half the plate: non-starchy vegetables like salad, green beans and broccoli. Frozen bags are cheap and keep."),
 ("chart", "One quarter: lean protein like chicken, beans, tofu or eggs."),
 ("chart", "One quarter: carb foods like rice, potatoes, bread or fruit."),
 ("search", "Some people also count carbs at each meal to help manage blood sugar. A DSMES class can teach it."),
 ("dollar", "Cheap staples, meal planning and food safety are on <a href=\"{{P}}cheap-cooking.html\">cooking cheap</a>. To compare sugar and carbs, see <a href=\"{{P}}nutrition-labels.html\">food labels</a>. For SNAP and food banks, see <a href=\"{{P}}basics.html\">basics</a>."),
])}</section>

<section aria-labelledby="support"><h2 id="support">{ic("heart")} Supporting a spouse, parent or friend</h2>
<p>CDC's advice for family and friends:</p>{checklist([
 ("book", "Learn the basics: why and when blood sugar gets checked, how to spot highs and lows, and where to get help."),
 ("chat_q", "Ask how you can help, then listen. What they need can change over time."),
 ("calendar", "Go to appointments, if it's OK with them. Make room in the day for checks, cooking and being active."),
 ("no", "Don't blame. Weight is only one part of it, and blood sugar can be hard to control even with good habits."),
 ("lock", "Respect their privacy. They may not want to talk through every part of their care."),
 ("peer_support", "Make healthy changes together. Shared habits are easier to keep, and they help you too."),
 ("comfort", "Watch for low moods. If they feel sad most days, encourage them to tell their care team; it can be depression."),
 ("cane", "Older adults may not notice a high or low as easily. Regular checkups catch eye, kidney and nerve problems early."),
])}
<p>Living far apart? CDC has tips for {src("far", "helping from a distance")}. Caring for an aging parent, getting a break, and the papers to fill out ahead of time are on <a href="{{P}}aging-caregiving.html">aging and caregiving</a>. If you're worn out, the Eldercare Locator at <a href="tel:18006771116">1-800-677-1116</a> can point you to caregiver support.</p></section>

<section aria-labelledby="mfy"><h2 id="mfy">More help made for you</h2>
<p class="lead2">Free guides, each made for one group of people. Tap the one that fits you.</p>{made_for}
{checklist([
 ("map_pin", "<strong>American Indian and Alaska Native people:</strong> Congress created the " + src("sdpi", "Special Diabetes Program for Indians") + " in 1997. Run by the Indian Health Service, it funds diabetes treatment and prevention at IHS, Tribal and Urban Indian health programs across the country. Ask your clinic about its diabetes program, or find clinics on <a href=\"https://ninas-map.com/help.html#health\">Nina's Map</a>."),
 ("veterans", "<strong>Veterans:</strong> VA health care, benefits and local help in every state are in the <a href=\"https://guide.vethomeguard.org/diabetes.html\">Veteran Resource Guide's diabetes page</a>. Coverage options are on <a href=\"{{P}}coverage.html#va\">health coverage</a>."),
 ("equipment", "<strong>Living with amputation, nerve damage or vision loss:</strong> <a href=\"https://mobilitytalk.org/diabetes-disability.html\">Mobility Talk's diabetes and disability guide</a> lists equipment, disability benefits and help in every state."),
 ("children", "<strong>Moms and parents:</strong> <a href=\"https://www.yogamomtalk.com/help/diabetes.html\">Yoga Mom Talk: Diabetes in the family</a> covers kids with type 1, school rights, camps and gestational diabetes."),
])}</section>

<section aria-labelledby="emergency"><h2 id="emergency">{ic("siren")} Emergencies: lows and DKA</h2>
<h3>{ic("food")} Low blood sugar</h3>
<p>Blood sugar below 70 mg/dL is low. Common signs: a fast heartbeat, shaking, sweating, nervousness, irritability or confusion, dizziness and hunger. A severe low can bring weakness, trouble walking or seeing, acting strange, seizures or passing out. Some people, especially after years with diabetes, feel no warning at all.</p>
<p><strong>CDC's 15-15 rule</strong> for someone awake and able to swallow:</p>
<ol class="steps">
<li>Have 15 grams of fast carbs: half a cup (4 ounces) of juice or regular (not diet) soda, 1 tablespoon of sugar, honey or syrup, glucose tablets or gel as the package says, or hard candy or jellybeans (check the label).</li>
<li>Wait 15 minutes, then check blood sugar again.</li>
<li>Still under 70? Repeat. Keep going until it's back in range.</li>
<li>Then eat a snack or meal with protein and carbs, like crackers and cheese.</li>
</ol>
<p><strong>If they pass out, can't swallow or have a seizure:</strong> don't put food or drink in their mouth. Use their glucagon if they have a prescription kit and you've been shown how, and get emergency care right away: call <a href="tel:911">911</a>. Young children may need less than 15 grams; ask their doctor.</p>
<h3>{ic("crisis")} Diabetic ketoacidosis (DKA)</h3>
<p>DKA is an emergency in which ketones build up in the blood. It's most common with type 1, but people with type 2 can get it too, and sometimes it's the first sign anyone has diabetes. Early signs are being very thirsty and urinating much more than usual. Later signs come fast: fast deep breathing, dry skin and mouth, a flushed face, fruity-smelling breath, headache, muscle aches, being very tired, nausea and vomiting, and stomach pain. Over-the-counter ketone test kits are cheap and easy to find.</p>
<p><strong>Call <a href="tel:911">911</a> or go to the emergency room if:</strong></p>{checklist([
 ("siren", "Blood sugar stays at 300 mg/dL or above."),
 ("siren", "Their breath smells fruity."),
 ("siren", "They're vomiting and can't keep food or drinks down."),
 ("siren", "They're having trouble breathing."),
 ("siren", "They have several signs of DKA at once."),
])}
<p>More on emergencies in general: <a href="{{P}}first-aid.html">first aid</a>.</p></section>
<p class="note">General information from the official sources below, not medical advice. Your own care team sets your targets, medicines and doses.</p>
<section aria-labelledby="src-h"><h2 id="src-h">Sources</h2><ul class="src">{srclist}</ul>
<p class="checked">Each source shows the date it was read. Insulin program and state cap rows show their own check dates.</p></section>
"""
    body = body.replace("{{P}}", "{P}")
    URLS.append(page(PATH, "Diabetes: help after a diagnosis, paying for insulin, your rights | Earth Rules",
                     "Plain help with diabetes and prediabetes: the types, who should get tested, free and covered classes, $35 and free insulin "
                     "programs, state insulin caps, rights at work and on planes, lows and DKA, and how to support someone.",
                     "EARTH RULES · BODY", "Diabetes.",
                     "For anyone newly diagnosed, told they have prediabetes, or helping someone they love. What to do first, how to pay for it, and your rights.",
                     body))
