"""For men: a section for regular guys. Training (body, friends, skills, the hard stuff, dads), mutual aid (how it works,
how to take part, real directories) and being a good ally to the groups his other guides serve.
Asked for by the owner (Travis Vought, December 5, 2026): "training for men, but also explaining mutual aid networks and
teaching men how to be a part of those and how to be a proper ally for different groups", built inside Earth Rules.
Plain and practical, not preachy. No crisis banner. Directories and registered organizations only, each read on CHECKED
from its own site; no partners are listed. Every number rests on a source below.
Imported by build.py. The hub sits in the People region; the four pages are its lessons."""

DIR = "men"
HUB = f"{DIR}/index.html"
CHECKED = "December 5, 2026"
KICKER = "EARTH RULES · FOR MEN"

PAGES = [
    ("training", "chart", "Training", "Body, friends, skills and the hard stuff"),
    ("mutual-aid", "heart", "Mutual aid", "Neighbors helping neighbors, and how to join in"),
    ("allies", "shield", "Being a good ally", "Back up the people around you"),
    ("struggling", "comfort", "When you're not okay", "Free counseling, recovery, someone to talk to"),
]

S = {
    "aei": ("https://www.americansurveycenter.org/commentary/american-men-suffer-a-friendship-recession/",
            "Survey Center on American Life: American men suffer a friendship recession (2021)"),
    "cdc-act": ("https://cdc.gov/physical-activity-basics/guidelines/adults.html", "CDC: adult activity, an overview"),
    "cdc-sui": ("https://www.cdc.gov/suicide/facts/data.html", "CDC: suicide data and statistics"),
    "nchs": ("https://www.cdc.gov/nchs/products/databriefs/db572.htm",
             "CDC National Center for Health Statistics: suicide rates, 2023 to 2024 (Data Brief 572)"),
    "sheds": ("https://usmenssheds.org/", "US Men's Shed Association"),
    "dads": ("https://www.fatherhood.gov/", "Fatherhood.gov"),
    "psi": ("https://www.postpartum.net/get-help/help-for-dads/", "Postpartum Support International: help for dads"),
    "hug": ("https://headsupguys.org/", "HeadsUpGuys: men's mental health (registered charity)"),
    "mt": ("https://mantherapy.org/", "Man Therapy"),
    "vetc": ("https://www.va.gov/files/2025-06/vawelcomekit-qsg-vet-center-services.pdf", "VA: getting started with Vet Center services (2025)"),
    "samhsa": ("https://www.samhsa.gov/find-help/helplines/national-helpline", "SAMHSA National Helpline"),
    "eap": ("https://www.opm.gov/frequently-asked-questions/work-life-faq/employee-assistance-program-eap/what-is-an-employee-assistance-program-eap/",
            "U.S. Office of Personnel Management: what is an Employee Assistance Program"),
    "warm": ("https://www.warmline.org/about", "Warmline.org: what is a warmline"),
    "va-rep": ("https://www.va.gov/get-help-from-accredited-representative/",
               "VA: get help from an accredited representative or VSO"),
    "fmla": ("https://www.dol.gov/agencies/whd/fact-sheets/28q-taking-leave-for-birth-placement-child",
             "U.S. Department of Labor: Fact Sheet 28Q, FMLA leave for birth and bonding"),
    "food": ("https://www.feedingamerica.org/find-your-local-foodbank", "Feeding America: find your local food bank"),
    "habitat": ("https://www.habitat.org/volunteer/near-you/find-your-local-habitat", "Habitat for Humanity: find your local Habitat"),
    "redcross": ("https://www.redcross.org/volunteer/become-a-volunteer.html", "American Red Cross: become a volunteer"),
    "rubicon": ("https://teamrubiconusa.org/news-and-stories/how-to-join-team-rubicon-disaster-relief-volunteer/",
                "Team Rubicon: how to join"),
    "fire": ("https://makemeafirefighter.org/about", "National Volunteer Fire Council: Make Me a Firefighter"),
    "nvfc": ("https://www.nvfc.org/wp-content/uploads/2026/02/volunteer-fire-service-fact-sheet.pdf",
             "National Volunteer Fire Council: volunteer fire service fact sheet"),
    "repair": ("https://www.repaircafe.org/en/about/", "Repair Café: about"),
    "bbbs": ("https://bbbs.org/get-involved/", "Big Brothers Big Sisters of America: get involved"),
    "americorps": ("https://americorps.gov/join", "AmeriCorps: join"),
    "legion": ("https://www.legion.org/about/organization/departments", "The American Legion: departments and Find a Post"),
    "rtb": ("https://righttobe.org/guides/bystander-intervention-training", "Right To Be: the 5Ds of bystander intervention"),
    "spinal": ("https://unitedspinal.org/top-10-disability-etiquette/", "United Spinal Association: top 10 disability etiquette tips"),
    "atus": ("https://www.bls.gov/news.release/atus.nr0.htm", "Bureau of Labor Statistics: American Time Use Survey, 2025 results"),
    "iacb": ("https://www.doi.gov/sites/doi.gov/files/iacb-consumer-brochure-2023.pdf",
             "U.S. Department of the Interior, Indian Arts and Crafts Board: buy authentic (brochure)"),
    "nld": ("https://native-land.ca/about/", "Native Land Digital: about"),
    "lep": ("https://www.hhs.gov/civil-rights/for-individuals/special-topics/limited-english-proficiency/index.html",
            "HHS Office for Civil Rights: limited English proficiency"),
    "esgr": ("https://www.esgr.mil/", "Employer Support of the Guard and Reserve (ESGR)"),
}

# Earth Rules pages that already teach part of this, linked rather than repeated.
ALREADY = [
    ("{P}friends.html", "peer_support", "Making friends", "And keeping them"),
    ("{P}first-aid.html", "medical", "First aid", "Bleeding, choking, CPR"),
    ("{P}mental-health-first-aid.html", "chat_q", "Mental health first aid", "Help a buddy who's not okay"),
    ("{P}checkups.html", "calendar", "Checkups", "What to get and when"),
    ("{P}home-repairs.html", "wrench", "Home repairs", "Fix it yourself"),
    ("{P}cheap-cooking.html", "food", "Cheap cooking", "Feed yourself well"),
    ("{P}parenting.html", "children", "Parenting", "Raising kids"),
    ("{P}apologize.html", "yes", "Apologize", "Own it and fix it"),
]

# Directories and registered organizations, each read on CHECKED. (href, icon, big words, small words)
DIRECTORIES = [
    ("https://www.feedingamerica.org/find-your-local-foodbank", "food", "Food banks", "Feeding America: search by ZIP code"),
    ("https://www.habitat.org/volunteer/near-you/find-your-local-habitat", "ramps_home", "Build homes", "Habitat for Humanity near you"),
    ("https://www.redcross.org/volunteer/become-a-volunteer.html", "siren", "Disasters and blood drives", "American Red Cross"),
    ("https://teamrubiconusa.org/news-and-stories/how-to-join-team-rubicon-disaster-relief-volunteer/", "wrench",
     "Disaster relief crews", "Team Rubicon: veterans and civilians"),
    ("https://makemeafirefighter.org/about", "siren", "Volunteer fire and EMS", "Make Me a Firefighter"),
    ("https://www.repaircafe.org/en/visit/", "reuse", "Fix-it meetups", "Repair Café map"),
    ("https://usmenssheds.org/find-a-shed/", "peer_support", "A men's shed", "US Men's Shed Association"),
    ("https://bbbs.org/become-a-big", "children", "Mentor a kid", "Big Brothers Big Sisters"),
    ("https://americorps.gov/join", "search", "Volunteer search", "AmeriCorps"),
    ("https://mylegion.org/PersonifyEbusiness/Find-a-Post", "veterans", "A veterans post", "American Legion: Find a Post"),
]

# ---------------- Training ----------------
BODY = [
    ("clock", "<strong>150 minutes a week</strong> of moderate activity, like a brisk walk, is the CDC's floor for adults. Thirty minutes, five days."),
    ("wrench", "<strong>Two days a week</strong> of muscle work: weights, push-ups, carrying, digging. The CDC counts it separately."),
    ("calendar", 'Get the <a href="{P}checkups.html">checkups</a> for your age, even when you feel fine. Plenty of problems, like high blood pressure, give no warning until late.'),
    ("food", 'Sleep and food run everything else. The short version is on <a href="{P}body-basics.html">sleep and food</a>.'),
]
FRIENDS = [
    ("calendar", "Get a standing thing: the same night, the same people, every week or two. Friends come from repeat time, not one good talk."),
    ("wrench", "Side by side counts. A project, a pickup game, a shop, a fishing trip. A lot of men talk best with their hands busy."),
    ("send", "Text first. Most guys are waiting for someone else to do it. Be that guy, and do it again next month."),
    ("yes", "Say yes to the second invite, not just the first."),
    ("chat_q", "Ask one real question and listen to the answer. &ldquo;How's your dad doing?&rdquo; beats &ldquo;What's up?&rdquo;"),
]
SKILLS = [
    ("medical", '<a href="{P}first-aid.html">First aid and hands-only CPR</a>. You are the closest help most of the time.'),
    ("chat_q", '<a href="{P}mental-health-first-aid.html">Mental health first aid</a>: how to ask a buddy if he&rsquo;s okay, and what to do with the answer.'),
    ("wrench", '<a href="{P}home-repairs.html">Fix things</a> yourself, and learn more at a free Repair Café near you.'),
    ("food", '<a href="{P}cheap-cooking.html">Cook</a> five meals you can make without a recipe.'),
    ("phone", 'Make the <a href="{P}phone-calls.html">phone call</a>: the doctor, the landlord, the insurance company.'),
    ("dollar", 'Run your <a href="{P}money.html">money</a>: a budget, a credit score you check, no debt traps.'),
    ("yes", '<a href="{P}apologize.html">Apologize</a> and <a href="{P}disagree.html">disagree</a> without wrecking things.'),
]
HEAVY = [
    ("phone", "Call or text <strong>988</strong> any time, day or night, if you're in a dark place or worried about someone. Veterans can press 1."),
    ("peer_support", 'Drinking, drugs or betting getting ahead of you: <a href="{P}help-groups.html">help groups</a> are free, and full of guys who get it.'),
    ("chat_q", "Tell one person the real answer to &ldquo;How are you?&rdquo; It's a skill, and it gets easier with practice."),
    ("comfort", 'Counseling without money is possible: free through work, free at Vet Centers, cheap at health centers. <a href="{P}men/struggling.html">When you\'re not okay</a> has the list.'),
]

STRUG_RECOVERY = [
    ("peer_support", "<strong>AA</strong> for drinking and <strong>NA</strong> for drugs meet in almost every town and online at every hour. Free. You can sit in the back and just listen."),
    ("sliders", "<strong>SMART Recovery</strong> is the option for guys who don't want the 12 steps. Also free, also online."),
    ("dollar", "Betting or debt getting away from you: Gamblers Anonymous and state gambling helplines are free too."),
    ("search", 'Every one of them, by state: <a href="{P}help-groups.html">help groups near you</a>.'),
]
STRUG_COUNSEL = [
    ("work_school", "<strong>Got a job?</strong> Check for an Employee Assistance Program. It's free, confidential short-term counseling, and you call it yourself. Ask HR or look in your benefits for &ldquo;EAP.&rdquo;"),
    ("veterans", "<strong>Served?</strong> Vet Centers counsel veterans, service members and families for free. No VA enrollment or disability rating needed. Walk in and you're seen that day. <strong>877-927-8387</strong>."),
    ("medical", "<strong>Low income?</strong> Community health centers see everyone, even if you can't pay, and charge by income."),
    ("dollar", "<strong>No insurance?</strong> Open Path Collective therapists charge $40 to $70 a session."),
    ("search", 'Every option, with costs: <a href="{P}free-counseling.html">counseling with no money</a>.'),
]
STRUG_TALK = [
    ("phone", "<strong>SAMHSA Helpline, 1-800-662-4357.</strong> Free, any time. It finds treatment and groups near you, including sliding-scale and Medicaid places."),
    ("peer_support", "<strong>Warmlines</strong> are free, run by people who've been there, and made for when you need to talk but it isn't a crisis."),
    ("crisis", "<strong>988</strong>, call or text, any time, if it's darker than that. Veterans press 1."),
]
STRUG_HABITS = [
    ("chart", "Move. A walk counts. It's the cheapest thing on this page."),
    ("no", "Go easy on the drinking when you're low. It feels like it helps tonight and makes tomorrow worse."),
    ("clock", "Guard your sleep. Everything gets heavier on four hours."),
    ("medical", 'Get a <a href="{P}checkups.html">checkup</a>. Some low moods have a body cause a doctor can find.'),
    ("chat_q", "Text one guy and tell him the truth. Most of the time he's been there too."),
]
DADS = [
    ("search", 'Fatherhood.gov is a federal site with a {fatherhood} finder, plus tips and activities for dads.'),
    ("heart", "About <strong>1 in 10 dads</strong> gets depression after a baby comes, and some get anxiety, says Postpartum Support International. "
              "Its HelpLine is <strong>1-800-944-4773</strong> (press 2 for English, 1 for Spanish). Text it at <strong>800-944-4773</strong> in English or "
              "<strong>971-203-7773</strong> in Spanish."),
    ("calendar", "Under federal law, fathers have <strong>the same right as mothers</strong> to family leave for a birth or adoption: up to 12 weeks, "
                 "job-protected, taken within the first year. It can be unpaid unless your employer pays. You qualify after 12 months and 1,250 hours "
                 "at an employer with 50 or more workers within 75 miles."),
    ("children", 'More on raising kids is on <a href="{P}parenting.html">parenting</a>.'),
]

# ---------------- Mutual aid ----------------
HOW_IT_WORKS = [
    ("peer_support", "<strong>Neighbors, not a charity.</strong> Nobody's on top. The people who get help this month give help next month."),
    ("chat_q", "<strong>The people with the need say what's needed.</strong> Not the helpers, not a board somewhere else."),
    ("map_pin", "<strong>Small and local.</strong> A ride list, a tool library, a meal train after a surgery, a snow-shoveling crew, a group chat for the block."),
    ("clock", "<strong>It runs on showing up.</strong> Ten guys who come every month beat a hundred who came once."),
]
YOU_BRING = [
    ("transportation", "A truck or a car: rides to appointments, moving day, hauling."),
    ("wrench", "Tools and know-how: a leaky faucet, a ramp, a car that won't start."),
    ("ramps_home", "A strong back: carrying, yard work, storm cleanup, shoveling for an older neighbor."),
    ("food", "Cooking: a pan of something for a family with a new baby or a death."),
    ("children", "Time with a kid who needs a steady adult around."),
    ("document", "Paperwork and phone calls: plenty of people need someone patient on hold with them."),
    ("dollar", "Money, when you have it. Small and regular helps more than big and once."),
]
FIND_LOCAL = [
    ("search", "Search the name of your town or county with the words <strong>mutual aid</strong>. Many groups live on social media, not websites."),
    ("chat_q", "Ask at the library, the food bank, a place of worship, a barbershop or the VFW. Someone always knows who's doing what."),
    ("phone", 'Call <strong>211</strong>. It knows the local pantries and help groups, and they usually need hands.'),
]
START_ONE = [
    ("chat_q", "Pick one need you've actually seen, and ask five neighbors if they'd pitch in."),
    ("document", "Keep it simple: a shared sign-up list and one group chat. No logo, no bylaws to start."),
    ("calendar", "Set a regular time. The second Saturday of every month is easier to keep than &ldquo;whenever.&rdquo;"),
    ("dollar", "If money moves, do it in the open: two people count it, keep the receipts, post what came in and what went out."),
    ("lock", "Keep people's business private. Who needed groceries is nobody else's news."),
    ("no", "Don't promise what you can't do, and don't play professional. Point people to the real help when it's past you."),
]
GOOD_AT_IT = [
    ("chat_q", "Ask what would help. Don't decide for people."),
    ("clock", "Show up when you said you would. That's most of it."),
    ("wrench", "Take the boring jobs: setup, cleanup, the ride at 6 a.m."),
    ("no", "Don't take over. If someone else started it, help them run it their way."),
    ("camera", "No photos of people being helped. Let them keep their dignity."),
    ("heart", "Let people help you too. Giving without ever taking can feel like charity to the other guy."),
]

# ---------------- Allies ----------------
BASICS = [
    ("chat_q", "<strong>Ask, then listen.</strong> &ldquo;What would help?&rdquo; works better than your best guess."),
    ("navigation", "<strong>Follow their lead.</strong> It's their fight. You're backup, not the captain."),
    ("megaphone", "<strong>Speak up in the rooms they're not in.</strong> The joke at the bar, the comment at work. Other men hear it different from you."),
    ("no", "<strong>Don't make it about you.</strong> No speech about how good an ally you are."),
    ("yes", "<strong>Take a correction like a man.</strong> Say thanks, fix it, move on."),
    ("clock", "<strong>Do it when nobody's watching.</strong> That's the part that counts."),
]
FIVE_DS = [
    ("chat_q", "<strong>Distract.</strong> Interrupt the moment sideways: ask the person being bothered for directions, spill something, start a conversation."),
    ("peer_support", "<strong>Delegate.</strong> Get someone else to help: a manager, a bartender, a bus driver. Call police only if the person being harassed asks you to."),
    ("camera", "<strong>Document.</strong> Record or take notes, from a safe distance, if someone else is already helping. Then ask the person what they want done with it. Never post it without their okay."),
    ("clock", "<strong>Delay.</strong> If you couldn't act in the moment, check on the person after: &ldquo;Are you okay? Can I do anything?&rdquo;"),
    ("megaphone", "<strong>Direct.</strong> Name it, short: &ldquo;That's not okay. Back off.&rdquo; Only if you're safe, the other person is safe, it's unlikely to blow up, and they want someone to speak up. Don't argue."),
]
WOMEN = [
    ("no", "Take no the first time. Not after a second ask, not after a few drinks."),
    ("megaphone", "When a friend is being a creep, say something to him. It lands better from you than from her."),
    ("chat_q", "In a meeting, back her point by name: &ldquo;Like Dana said.&rdquo; Don't talk over, don't repeat it as yours."),
    ("heart", 'Know the signs of abuse, and how to help a friend who&rsquo;s in it: <a href="{P}leaving-abuse.html">leaving abuse</a>, '
              '<a href="{P}dating-red-flags.html">dating red flags</a>, <a href="{P}sex-ed-consent.html">consent</a>.'),
]
VETERANS = [
    ("document", "Help with a VA claim is <strong>always free</strong> from an accredited VSO representative. Lawyers and claims agents can charge fees, so send a buddy to a VSO first."),
    ("work_school", "Hire one, and give the Guard and Reserve members who work for you their drill time. ESGR, a Defense Department program, helps employers and service members sort out the rules, and its volunteers mediate when there's a conflict."),
    ("chat_q", "Ask about their service if they want to talk. Skip &ldquo;Did you kill anyone?&rdquo; and the movie questions."),
]
DISABILITY = [
    ("chat_q", "Ask before you help. Then help the way you're asked."),
    ("no", "Don't touch, pat or grab a person, a wheelchair or a cane."),
    ("peer_support", "Talk to the person, not the person with them."),
    ("search", "Don't assume. Some disabilities don't show."),
    ("service_dog", "Welcome service animals, and leave them to work."),
    ("ramps_home", "Keep paths, ramps and accessible parking clear. Don't park in the striped space beside it either."),
]
PARENTS = [
    ("chart", "On an average day in 2025, 87 in 100 women and 75 in 100 men did some housework. In homes with kids under 6, "
              "women spent 2.8 hours a day on child care and men 1.7."),
    ("yes", "Close the gap without being asked. Know the pediatrician's name, the school pickup time and what's for dinner."),
    ("calendar", "Take the leave you're owed when a baby comes. Your partner needs you home, and your kid does too."),
    ("heart", "Watch her, and yourself, in the months after a birth. Depression after a baby is common in moms and dads, and it gets better with help."),
]
NATIVE = [
    ("store", "<strong>Buy real.</strong> It's against federal law to sell art or crafts as &ldquo;Indian made&rdquo; when they aren't. "
              "The Indian Arts and Crafts Board keeps a Source Directory of Native-owned businesses, and takes reports at <strong>1-888-ART-FAKE</strong>."),
    ("map_pin", "Learn whose land you're on. Native Land Digital, an Indigenous-led nonprofit, maps territories and languages, and says plainly its maps are not official sources."),
    ("no", "Leave the headdress and the &ldquo;Indian&rdquo; costume at the store."),
]
BLACK = [
    ("store", "Spend where it counts: Black-owned shops, barbers, restaurants and contractors in your town."),
    ("peer_support", "Back Black-led groups with your time and money, and let them lead. Don't take the credit."),
    ("megaphone", "When someone says &ldquo;those people,&rdquo; ask him which people he means. Make him say it."),
]
LANGUAGE = [
    ("language", "Hospitals, clinics, pharmacies and other programs that take federal health money must give language help <strong>free of charge</strong>. "
                 "Ask for an interpreter, so a kid doesn't have to translate a doctor's visit."),
    ("chat_q", "Learn to say people's names right. Ask once, then practice."),
    ("no", "&ldquo;Where are you really from?&rdquo; Don't. Ask where they grew up, same as anyone."),
]


def page_icons():
    return {HUB: "peer_support"} | {f"{DIR}/{p[0]}.html": p[1] for p in PAGES}


def front_door(ic):
    """The For men panel on the Earth Rules home page."""
    return (f'<section aria-labelledby="men-h" class="panel"><h2 id="men-h">For men</h2>'
            f'<p class="lead2">Training, mutual aid and being a good ally.</p>'
            f'<p>For regular guys: keep yourself in working order, plug into the people around you, and back up the ones who need it.</p>'
            f'<div class="finder"><a href="{HUB}">{ic("peer_support")}<span>Start here</span></a></div></section>')


def build(page, ic, ext, checklist, tiles, URLS):
    crumb0 = [("Earth Rules", "https://earthrules.org/"), ("For men", "https://earthrules.org/" + HUB)]

    def ext_tiles(items, cls="tile-blue"):
        return '<ul class="tiles">' + "".join(
            f'<li><a class="tile {cls}" href="{h}" target="_blank" rel="noopener"><span class="pic">{ic(i)}</span>'
            f'<span class="tl">{w}</span><span class="th">{g}</span><span class="sr"> (opens in a new tab)</span></a></li>'
            for h, i, w, g in items) + "</ul>"

    def sources(keys):
        items = "".join(f"<li>{ext(*S[k])}</li>" for k in keys)
        return (f'<section aria-labelledby="src-h"><h2 id="src-h">Sources</h2><ul class="src">{items}</ul>'
                f'<p class="checked">Checked {CHECKED}.</p></section>')

    def nextup(n):
        if n < len(PAGES):
            nx = PAGES[n]
            return (f'<nav class="nextup rg-people" aria-label="Next up"><a class="nx" href="{nx[0]}.html">'
                    f'<small>Part {n + 1} of {len(PAGES)}</small><b>{nx[2]}</b>{ic("bigarrow")}</a>'
                    f'<a class="all" href="index.html">For men: all parts</a></nav>')
        return (f'<nav class="nextup rg-people" aria-label="Back to the start"><a class="nx" href="index.html">'
                f'<small>That&rsquo;s all {len(PAGES)} parts</small><b>Back to For men</b>{ic("bigarrow")}</a>'
                f'<a class="all" href="../explore.html">Explore everything else</a></nav>')

    part_tiles = tiles([(f"{{P}}{DIR}/{p[0]}.html", p[1], p[2], p[3], "") for p in PAGES])

    # ---------- hub ----------
    hub = f"""<section class="tensec rg-people" aria-labelledby="q-h"><h2 id="q-h">In 10 seconds</h2>
<p><strong>What it is:</strong> A section for regular guys. Four parts: keep yourself in working order, plug into the people around you, back up the people who need it, and what to do when you're not okay.</p>
<p><strong>What to do:</strong> Pick one part. Do one thing from it this week.</p></section>
<section aria-labelledby="mp-h"><h2 id="mp-h">The four parts</h2><p class="lead2">Tap a picture. Any order.</p>{part_tiles}</section>
<section aria-labelledby="mw-h" class="panel"><h2 id="mw-h">Why a section for men</h2>
<p>Most free help is built for a group: veterans, moms, people with disabilities. Plenty of men are in those groups too, and there are guides for them below. But the regular guy in the middle mostly gets jokes or lectures. This is neither. It's the practical stuff, and how to be useful.</p>
<p>A lot of men are short on friends. In a 2021 survey by the Survey Center on American Life, 15 in 100 men said they had no close friends at all, a fivefold jump. Men with six or more close friends fell by half since 1990. Men also die by suicide at about four times the rate of women, says the CDC. Both get better the same way: more people in your corner, and you in theirs.</p></section>
<section aria-labelledby="ma-h"><h2 id="ma-h">Already on Earth Rules</h2><p class="lead2">Skills worth having, each on its own page.</p>
{tiles([(h, i, t, d, "") for h, i, t, d in ALREADY])}</section>
<section aria-labelledby="mg-h"><h2 id="mg-h">If you're one of these too</h2>{ext_tiles([
        ("https://guide.vethomeguard.org/", "veterans", "Veteran or military family", "Veteran Resource Guide"),
        ("https://mobilitytalk.org/", "equipment", "Living with a disability", "Mobility Talk"),
        ("https://www.yogamomtalk.com/", "children", "A dad, or raising kids", "Yoga Mom Talk"),
    ])}</section>
{sources(["aei", "cdc-sui"])}
"""
    URLS.append(page(HUB, "For men: training, mutual aid and being a good ally | Earth Rules",
                     "A plain, practical section for regular guys: keep your body and friendships in working order, learn the skills, "
                     "join or start mutual aid in your town, and back up veterans, people with disabilities, moms, and Native, Black, "
                     "Latino and Asian American neighbors.",
                     KICKER, "For men.", "Training, mutual aid and being a good ally. Practical, not preachy.", hub, crumbs=crumb0))

    # ---------- training ----------
    dads = [(i, t.replace("{fatherhood}", ext("https://www.fatherhood.gov/", "find a fatherhood program near you"))) for i, t in DADS]
    body = f"""<section class="tensec rg-people" aria-labelledby="q-h"><h2 id="q-h">In 10 seconds</h2>
<p><strong>What it is:</strong> The upkeep: your body, your friends, the skills people count on you for, and what to do when it gets heavy.</p>
<p><strong>What to do:</strong> Thirty minutes of moving five days a week, one standing plan with friends, and one new skill this month.</p></section>
<section aria-labelledby="tb-h"><h2 id="tb-h">{ic("chart")} Your body</h2>{checklist(BODY)}</section>
<section aria-labelledby="tf-h"><h2 id="tf-h">{ic("peer_support")} Your friends</h2>
<p>Close friendships among men have been shrinking for decades. In 2021, 15 in 100 men told the Survey Center on American Life they had no close friends. Friends don't just happen after school ends. You build them on purpose.</p>
{checklist(FRIENDS)}
<p>A men's shed is a workshop where guys build, fix and talk shoulder to shoulder. {ext("https://usmenssheds.org/find-a-shed/", "Find a shed near you")}. More on <a href="{{P}}friends.html">making friends</a>.</p></section>
<section aria-labelledby="ts-h"><h2 id="ts-h">{ic("wrench")} Skills people count on you for</h2>{checklist(SKILLS)}</section>
<section aria-labelledby="th-h"><h2 id="th-h">{ic("heart")} When it gets heavy</h2>
<p>In 2024 the suicide rate for men was 22.3 per 100,000, against 5.6 for women, says the CDC. Hard stretches are normal. Carrying them alone is the part that goes wrong.</p>
{checklist(HEAVY)}</section>
<section aria-labelledby="td-h"><h2 id="td-h">{ic("children")} If you're a dad</h2>{checklist(dads)}</section>
<section aria-labelledby="tv-h"><h2 id="tv-h">{ic("veterans")} If you served</h2>
<p>Help with a VA claim is always free from an accredited Veterans Service Organization representative. {ext("https://www.va.gov/get-help-from-accredited-representative/", "Find one on VA.gov")}. Everything else for veterans and families is in the {ext("https://guide.vethomeguard.org/", "Veteran Resource Guide")}.</p></section>
{nextup(1)}
{sources(["cdc-act", "aei", "sheds", "nchs", "cdc-sui", "dads", "psi", "fmla", "va-rep"])}
"""
    URLS.append(page(f"{DIR}/training.html", "Training for men: body, friends, skills and the hard stuff | Earth Rules",
                     "Plain upkeep for regular guys: how much exercise, how to make and keep friends as a man, the skills people count "
                     "on you for, what to do when it gets heavy, and help for dads and veterans.",
                     f"{KICKER} · PART 1 OF {len(PAGES)}", "Training.", "Keep yourself in working order, so you're worth something to the people around you.",
                     body, crumbs=crumb0 + [("Training", f"https://earthrules.org/{DIR}/training.html")]))

    # ---------- mutual aid ----------
    body = f"""<section class="tensec rg-people" aria-labelledby="q-h"><h2 id="q-h">In 10 seconds</h2>
<p><strong>What it is:</strong> Mutual aid is neighbors pooling time, skills and stuff to cover each other's needs directly, as equals.</p>
<p><strong>What to do:</strong> Pick one thing you can give. Find the group already doing it near you. Show up on schedule.</p></section>
<section aria-labelledby="mh-h"><h2 id="mh-h">{ic("heart")} How it works</h2>{checklist(HOW_IT_WORKS)}
<p>Food banks, volunteer fire departments and disaster crews are its bigger cousins: the same instinct with more structure. Volunteers are 62 in 100 firefighters in the United States, says the National Volunteer Fire Council.</p></section>
<section aria-labelledby="mb-h"><h2 id="mb-h">{ic("wrench")} What you can bring</h2><p class="lead2">You don't need a cause. You need one thing you're good at.</p>{checklist(YOU_BRING)}</section>
<section aria-labelledby="mf-h"><h2 id="mf-h">{ic("search")} Find a group near you</h2>{checklist(FIND_LOCAL)}
<p>These are national directories and registered organizations. Each one finds you a local chapter or opening.</p>
{ext_tiles(DIRECTORIES)}</section>
<section aria-labelledby="mo-h"><h2 id="mo-h">{ic("map_pin")} Nothing near you? Start one</h2>{checklist(START_ONE)}</section>
<section aria-labelledby="mg-h"><h2 id="mg-h">{ic("yes")} How to be good at it</h2>{checklist(GOOD_AT_IT)}</section>
{nextup(2)}
{sources(["food", "habitat", "redcross", "rubicon", "fire", "nvfc", "repair", "sheds", "bbbs", "americorps", "legion"])}
"""
    URLS.append(page(f"{DIR}/mutual-aid.html", "Mutual aid for men: how it works and how to join in | Earth Rules",
                     "What mutual aid is, what a regular guy can bring to it, how to find a group near you, real national directories "
                     "for food banks, disaster crews, volunteer fire, fix-it meetups and men's sheds, and how to start one.",
                     f"{KICKER} · PART 2 OF {len(PAGES)}", "Mutual aid.", "Neighbors helping neighbors, and how to be one of them.",
                     body, crumbs=crumb0 + [("Mutual aid", f"https://earthrules.org/{DIR}/mutual-aid.html")]))

    # ---------- allies ----------
    def group(gid, icon, title, intro, items, links, src_note=""):
        return (f'<section id="{gid}" aria-labelledby="{gid}-h"><h2 id="{gid}-h">{ic(icon)} {title}</h2>'
                + (f"<p>{intro}</p>" if intro else "") + checklist(items)
                + (f"<p>{src_note}</p>" if src_note else "") + ext_tiles(links) + "</section>")

    jump = "".join(f'<li><a href="#{g}">{t}</a></li>' for g, t in [
        ("harassment", "When you see harassment"), ("women", "Women"), ("veterans", "Veterans"), ("disability", "People with disabilities"),
        ("parents", "Moms and partners"), ("native", "Native people"), ("black", "Black communities"), ("language", "Latino and Asian American families")])
    body = f"""<section class="tensec rg-people" aria-labelledby="q-h"><h2 id="q-h">In 10 seconds</h2>
<p><strong>What it is:</strong> Being an ally means using what you've got, your size, your voice, your truck, your seat at the table, to back up people who get pushed around, the way they ask to be backed up.</p>
<p><strong>What to do:</strong> Ask what helps. Then speak up in the rooms they're not in.</p></section>
<nav aria-label="On this page" class="panel"><h2>Jump to</h2><ul>{jump}</ul></nav>
<section aria-labelledby="ab-h"><h2 id="ab-h">{ic("shield")} The basics, for anyone</h2>{checklist(BASICS)}</section>
<section id="harassment" aria-labelledby="harassment-h"><h2 id="harassment-h">{ic("megaphone")} When you see harassment: the 5 Ds</h2>
<p>Right To Be, a nonprofit that trains bystanders, teaches five ways to step in. You pick the one that fits the moment. Your safety, and theirs, comes first.</p>
{checklist(FIVE_DS)}
<p>Right To Be runs {ext("https://righttobe.org/guides/bystander-intervention-training", "free online bystander trainings")}.</p></section>
<section id="women" aria-labelledby="women-h"><h2 id="women-h">{ic("heart")} Women</h2>{checklist(WOMEN)}</section>
{group("veterans", "veterans", "Veterans", "", VETERANS, [
        ("https://guide.vethomeguard.org/", "veterans", "For veterans and families", "Veteran Resource Guide"),
        ("https://www.esgr.mil/", "work_school", "Employers of Guard and Reserve", "ESGR")])}
{group("disability", "equipment", "People with disabilities", "From United Spinal Association's disability etiquette tips:", DISABILITY, [
        ("https://mobilitytalk.org/", "equipment", "Equipment, rides, rights", "Mobility Talk"),
        ("https://unitedspinal.org/top-10-disability-etiquette/", "book", "All 10 etiquette tips", "United Spinal Association")])}
{group("parents", "children", "Moms, partners and parents", "From the Bureau of Labor Statistics time-use survey:", PARENTS, [
        ("https://www.yogamomtalk.com/", "children", "Help for moms and families", "Yoga Mom Talk"),
        ("https://www.postpartum.net/get-help/help-for-dads/", "heart", "Help for new dads", "Postpartum Support International")])}
{group("native", "map_pin", "Native and Indigenous people", "", NATIVE, [
        ("https://ninas-map.com/", "map_pin", "Native community help", "Nina's Map"),
        ("https://www.doi.gov/sites/doi.gov/files/iacb-consumer-brochure-2023.pdf", "store", "How to buy authentic", "Indian Arts and Crafts Board"),
        ("https://native-land.ca/about/", "globe", "Whose land is this", "Native Land Digital")])}
{group("black", "independent_living", "Black communities", "", BLACK, [
        ("https://afromaps.org/", "independent_living", "Organizing, land, funding and help", "Afromaps")])}
{group("language", "language", "Latino, Hispanic, Asian American and Pacific Islander families", "", LANGUAGE, [
        ("https://www.yogamomtalk.com/latino/", "language", "Latino and Hispanic families", "Yoga Mom Talk"),
        ("https://www.yogamomtalk.com/aapi/", "globe", "Asian American and Pacific Islander families", "Yoga Mom Talk"),
        ("https://www.hhs.gov/civil-rights/for-individuals/special-topics/limited-english-proficiency/index.html", "language", "Free interpreters", "HHS Office for Civil Rights")])}
{nextup(3)}
{sources(["rtb", "va-rep", "esgr", "spinal", "atus", "fmla", "psi", "iacb", "nld", "lep"])}
"""
    URLS.append(page(f"{DIR}/allies.html", "Being a good ally, for men | Earth Rules",
                     "How a regular guy can back up the people around him: the 5 Ds of stepping in on harassment, and practical ways "
                     "to show up for women, veterans, people with disabilities, moms, and Native, Black, Latino and Asian American neighbors.",
                     f"{KICKER} · PART 3 OF {len(PAGES)}", "Being a good ally.", "Back up the people around you, the way they ask to be backed up.",
                     body, crumbs=crumb0 + [("Being a good ally", f"https://earthrules.org/{DIR}/allies.html")]))

    # ---------- when you're not okay ----------
    body = f"""<section class="tensec rg-people" aria-labelledby="q-h"><h2 id="q-h">In 10 seconds</h2>
<p><strong>What it is:</strong> Where a guy goes when he's not okay: recovery groups, counseling that doesn't cost a fortune, and someone to talk to tonight.</p>
<p><strong>What to do:</strong> Pick one thing on this page and do it today. One call, one meeting or one honest text.</p></section>
<section aria-labelledby="sw-h"><h2 id="sw-h">{ic("heart")} Why this page exists</h2>
<p>Men die by suicide at about four times the rate of women, says the CDC: 22.3 per 100,000 in 2024, against 5.6. A lot of guys wait until it's bad, because help looks expensive, slow or soft. Most of what's here is free, and none of it requires you to explain yourself to anybody first.</p></section>
<section aria-labelledby="sr-h"><h2 id="sr-h">{ic("peer_support")} Drinking, drugs or betting</h2>{checklist(STRUG_RECOVERY)}</section>
<section aria-labelledby="sc-h"><h2 id="sc-h">{ic("chat_q")} Counseling you can afford</h2>{checklist(STRUG_COUNSEL)}</section>
<section aria-labelledby="sm-h"><h2 id="sm-h">{ic("search")} Made for men</h2>
<p>Built for guys who don't want the usual pamphlet.</p>{ext_tiles([
        ("https://headsupguys.org/", "search", "HeadsUpGuys", "Depression check, free courses, real stories from men"),
        ("https://mantherapy.org/", "wrench", "Man Therapy", "2-minute Head Inspection, plus a therapist finder"),
        ("https://usmenssheds.org/find-a-shed/", "peer_support", "Men's sheds", "Build, fix and talk, shoulder to shoulder"),
    ])}</section>
<section aria-labelledby="st-h"><h2 id="st-h">{ic("phone")} Someone to talk to</h2>{checklist(STRUG_TALK)}</section>
<section aria-labelledby="sh-h"><h2 id="sh-h">{ic("yes")} What helps while you get there</h2>{checklist(STRUG_HABITS)}</section>
<section aria-labelledby="sb-h"><h2 id="sb-h">{ic("shield")} If it's your buddy</h2>
<p>Ask him straight, listen, and stay. <a href="{{P}}mental-health-first-aid.html">Helping someone struggling</a> walks you through it.</p></section>
{nextup(4)}
{sources(["nchs", "cdc-sui", "hug", "mt", "sheds", "eap", "vetc", "samhsa", "warm"])}
"""
    URLS.append(page(f"{DIR}/struggling.html", "When you're not okay: help for men | Earth Rules",
                     "For men going through it: free recovery groups (AA, NA, SMART), counseling you can afford (EAP, Vet Centers, "
                     "health centers, Open Path), sites built for men, and someone to talk to tonight.",
                     f"{KICKER} · PART 4 OF {len(PAGES)}", "When you're not okay.", "Free help that doesn't make you explain yourself first.",
                     body, crumbs=crumb0 + [("When you're not okay", f"https://earthrules.org/{DIR}/struggling.html")]))
