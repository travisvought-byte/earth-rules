"""Counseling with no money: free and low-cost ways to get counseling or someone to talk to.
A topic in the Help now region, right after Help groups. Linked from Get help, Help groups and For men.
Asked for by the owner (Travis Vought, December 6, 2026) after a man posted that he'd been told he needs therapy
"with what money? with what resources?". Written for that man: real options, what each costs, how to start.
No crisis banner at the top (owner direction, November 28, 2026); 988 sits in its own section near the end.
Every number and rule rests on a source below, read on CHECKED.
Imported by build.py."""

PATH = "free-counseling.html"
TITLE = "Counseling, no money"
HINT = "Free and cheap options"
ICON = "chat_q"
CHECKED = "December 6, 2026"

S = {
    "eap": ("https://www.opm.gov/frequently-asked-questions/work-life-faq/employee-assistance-program-eap/what-is-an-employee-assistance-program-eap/",
            "U.S. Office of Personnel Management: what is an Employee Assistance Program"),
    "eap-nih": ("https://ors.od.nih.gov/sr/doms/EAP/Pages/eap-faqs.aspx", "NIH Employee Assistance Program: frequently asked questions"),
    "hrsa": ("https://bphc.hrsa.gov/about/what-is-a-health-center", "HRSA: what is a health center"),
    "hrsa-find": ("https://findahealthcenter.hrsa.gov/", "HRSA: find a health center"),
    "medicaid": ("https://www.medicaid.gov/medicaid/benefits/behavioral-health-services", "Medicaid.gov: behavioral health services"),
    "samhsa-low": ("https://www.samhsa.gov/find-support/how-to-pay-for-treatment/free-or-low-cost-treatment",
                   "SAMHSA: free or low-cost treatment"),
    "samhsa-line": ("https://www.samhsa.gov/find-help/helplines/national-helpline", "SAMHSA National Helpline"),
    "findtx": ("https://findtreatment.gov/", "FindTreatment.gov (SAMHSA)"),
    "openpath": ("https://openpathcollective.org/pricing-and-eligibility-for-affordable-therapy/",
                 "Open Path Collective: pricing and eligibility"),
    "usf": ("https://www.usf.edu/arts-sciences/news/2025/usf-psychological-services-center-filling-mental-health-services-gap-for-community.aspx",
            "University of South Florida: Psychological Services Center (2025)"),
    "psu": ("https://www.pdx.edu/transportation-lab/news/more-training-ground-psus-community-counseling-clinic-fills-critical-mental-health-gap",
            "Portland State University: Community Counseling Clinic"),
    "vetcenter": ("https://www.va.gov/files/2025-06/vawelcomekit-qsg-vet-center-services.pdf",
                  "VA: getting started with Vet Center services (2025)"),
    "vetcenter-home": ("https://www.vetcenter.va.gov/", "VA Vet Centers"),
    "nami": ("https://www.nami.org/support-education/nami-helpline/", "NAMI HelpLine"),
    "warm": ("https://www.warmline.org/about", "Warmline.org: what is a warmline"),
    "988": ("https://988lifeline.org/", "988 Suicide and Crisis Lifeline"),
}

PICK = [
    ("work_school", "I have a job", "Free sessions through work", "#eap"),
    ("veterans", "I served", "Free at a Vet Center", "#vet"),
    ("medical", "Low income or Medicaid", "Health centers, sliding fee", "#clinic"),
    ("dollar", "No insurance", "$40 to $70 a session", "#openpath"),
    ("school", "Near a college", "Training clinics, cheap", "#college"),
    ("phone", "Just need to talk", "Free lines, no crisis needed", "#talk"),
]

EAP = [
    ("yes", "Many employers offer an Employee Assistance Program, and every federal agency has one. It's easy to miss in the benefits papers."),
    ("yes", "It gives free, confidential short-term counseling, plus referrals. It often covers people in your household too."),
    ("clock", "The number of sessions is set by the plan. Federal workers at NIH, for example, get up to six sessions per issue."),
    ("search", "Look in your benefits papers or your HR site for &ldquo;EAP,&rdquo; or ask HR for the number. You call the EAP yourself, and it's confidential."),
]
CLINIC = [
    ("medical", "Community health centers treat mental health and substance use, along with regular checkups and dental."),
    ("dollar", "Every federally funded health center serves everyone, even people who can't pay, and charges on a sliding scale by income."),
    ("search", 'Find one near you with HRSA&rsquo;s {find}. Call and ask: &ldquo;Do you have counseling, and what is your sliding fee?&rdquo;'),
    ("idcard", 'Low income? Apply for Medicaid. It is the single largest payer for mental health care in the country. More on <a href="{P}coverage.html">health coverage</a>.'),
]
SLIDING = [
    ("chat_q", "Many counselors who treat mental health and drinking or drug use offer a sliding scale, where the price depends on what you earn. SAMHSA says to ask when you call."),
    ("phone", 'The words to use: &ldquo;Do you have a sliding scale or a lower-cost option?&rdquo; Nervous about calling? Use the <a href="{P}phone-calls.html">call scripts</a>.'),
]
OPENPATH = [
    ("dollar", "<strong>$40 to $70</strong> a session with a licensed therapist, after a one-time <strong>$65</strong> membership. Couples and family sessions are $40 to $80. Sessions with a student intern are $30."),
    ("yes", "Who qualifies: household income under <strong>$100,000</strong>, and no health insurance or insurance that doesn't cover mental health well."),
    ("reuse", "Membership is for life. You can keep seeing your therapist as long as money stays tight."),
]
COLLEGE = [
    ("school", "Universities with counseling or psychology graduate programs run training clinics for the public. Graduate students see clients, and licensed psychologists supervise every case."),
    ("dollar", "Prices run low. The University of South Florida charges $15 to $50 an hour on a sliding scale. Portland State charges $20 a session, as low as $5 if money is tight."),
    ("search", "Search your nearest state university's name plus &ldquo;psychology clinic&rdquo; or &ldquo;counseling clinic.&rdquo;"),
]
VET = [
    ("veterans", "Vet Centers give free, confidential counseling to eligible veterans, service members and their families. That includes individual, group, couples and family counseling."),
    ("yes", "You don't have to be enrolled in VA health care, and you don't need a disability rating."),
    ("clock", "Walk in and you'll be seen that day."),
    ("phone", "Vet Center Call Center: <strong>877-927-8387</strong>, any time, day or night."),
]
TALK = [
    ("phone", "<strong>SAMHSA National Helpline, 1-800-662-4357.</strong> Free, any time. It doesn't do counseling, but it finds you local treatment, support groups and sliding-scale or Medicaid places. If you have no insurance, it sends you to your state's funded programs. Or text your ZIP code to <strong>435748</strong>."),
    ("chat_q", "<strong>NAMI HelpLine, 800-950-6264.</strong> Monday to Friday, 10 a.m. to 10 p.m. Eastern. Or text &ldquo;helpline&rdquo; to <strong>62640</strong>. Answers, a listening ear and where to go next."),
    ("peer_support", "<strong>Warmlines</strong> are free phone lines run by people who've been through it themselves. They're for when you need to talk but you're not in crisis. Most states have one. {warm}."),
    ("search", "Looking for treatment yourself? {findtx} lists state-licensed places for mental health and drinking or drug use."),
]


def page_icons():
    return {PATH: ICON}


def build(page, ic, ext, checklist, tiles, URLS):
    def fill(items):
        return [(i, t.replace("{find}", ext(*S["hrsa-find"][:1], "find a health center tool"))
                     .replace("{warm}", ext("https://www.warmline.org/directory", "Find a warmline in your state"))
                     .replace("{findtx}", ext("https://findtreatment.gov/", "FindTreatment.gov")))
                for i, t in items]

    pick = '<ul class="tiles">' + "".join(
        f'<li><a class="tile" href="{h}"><span class="pic">{ic(i)}</span><span class="tl">{t}</span><span class="th">{d}</span></a></li>'
        for i, t, d, h in PICK) + "</ul>"
    src = "".join(f"<li>{ext(u, t)}</li>" for u, t in S.values())
    more = tiles([
        ("{P}help-groups.html", "peer_support", "Help groups", "AA, NA, SMART, grief: free", ""),
        ("{P}men/struggling.html", "heart", "For men", "When you're not okay", ""),
        ("{P}mental-health-first-aid.html", "chat_q", "Helping a friend", "What to say, what to do", ""),
    ])
    body = f"""<section class="tensec rg-survival" aria-labelledby="q-h"><h2 id="q-h">In 10 seconds</h2>
<p><strong>What it is:</strong> Counseling doesn't have to cost $150 an hour. There are free and cheap ways in, and most people never hear about them.</p>
<p><strong>What to do:</strong> Tap the one that fits you below. Make one call this week.</p></section>
<section aria-labelledby="pk-h"><h2 id="pk-h">Start with the one that fits you</h2>{pick}</section>
<section aria-labelledby="eap"><h2 id="eap">{ic("work_school")} Through your job: free</h2>{checklist(EAP)}</section>
<section aria-labelledby="vet"><h2 id="vet">{ic("veterans")} If you served: free</h2>{checklist(VET)}
<p>{ext(S["vetcenter-home"][0], "Find a Vet Center")}. More for veterans and families is in the {ext("https://guide.vethomeguard.org/", "Veteran Resource Guide")}.</p></section>
<section aria-labelledby="clinic"><h2 id="clinic">{ic("medical")} Community health centers and Medicaid</h2>{checklist(fill(CLINIC))}</section>
<section aria-labelledby="sl-h"><h2 id="sl-h">{ic("dollar")} Ask for the sliding scale</h2>{checklist(SLIDING)}</section>
<section aria-labelledby="openpath"><h2 id="openpath">{ic("dollar")} No insurance: Open Path</h2>
<p>Open Path Collective is a nonprofit network of therapists who set aside lower-cost spots.</p>{checklist(OPENPATH)}
<p>{ext(S["openpath"][0], "Open Path pricing and sign-up")}.</p></section>
<section aria-labelledby="college"><h2 id="college">{ic("school")} College training clinics</h2>{checklist(COLLEGE)}</section>
<section aria-labelledby="talk"><h2 id="talk">{ic("phone")} Someone to talk to, free</h2>{checklist(fill(TALK))}</section>
<section aria-labelledby="gr-h"><h2 id="gr-h">{ic("peer_support")} Groups cost nothing</h2>
<p>AA, NA, SMART Recovery, grief groups and mental health groups are free, every day, in person and online. Nobody asks for insurance.</p>{more}</section>
<section aria-labelledby="dk-h"><h2 id="dk-h">{ic("crisis")} If it's more than a rough day</h2>
<p>Call or text <a href="tel:988"><strong>988</strong></a>, any time, day or night. It's free. Veterans, press 1. You can call for yourself or for someone you're worried about.</p></section>
<section aria-labelledby="src-h"><h2 id="src-h">Sources</h2><ul class="src">{src}</ul><p class="checked">Checked {CHECKED}.</p></section>
"""
    URLS.append(page(PATH, "Counseling with no money: free and low-cost therapy options | Earth Rules",
                     "Told you need therapy but can't pay for it? Free counseling through work, Vet Centers, community health centers, "
                     "Medicaid, sliding scales, Open Path ($40 to $70), college training clinics and free talk lines.",
                     "EARTH RULES · HELP NOW", "Counseling with no money.",
                     "Free and cheap ways to talk to a counselor, and what each one costs.", body))
