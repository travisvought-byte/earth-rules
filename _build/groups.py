"""Help groups: a finder for free support groups (recovery, family, grief, mental health, caregivers, veterans,
parents, disability) with one page per state listing the official local offices that keep the meeting lists.
Owner direction, December 6, 2026: people should be able to find AA, NA and other help groups from any of the
guides, with one home for it. Earth Rules holds it; the sister guides link here.

State data lives in support_groups.json: AA offices from AA's own directory, NA regions from NA's service
listings, Al-Anon areas from Al-Anon's directory, NAMI state organizations from NAMI's directory and problem
gambling councils from the National Council on Problem Gambling. Every link was read on the date below; sites that
did not load were left out. Imported by build.py."""
import json
import os

CHECKED_ON = "December 6, 2026"
SITE = "https://earthrules.org"
DATA = json.load(open(os.path.join(os.path.dirname(__file__), "support_groups.json")))
STATES = DATA["states"]


def page_icons():
    return {f"help-groups/{v['slug']}.html": "peer_support" for v in STATES.values()}


# National groups by need: (anchor, icon, heading, intro, [(name, url, what it is, phone shown, phone digits)])
# Phones are each group's own published line, read on the checked date.
SECTIONS = [
    ("alcohol", "peer_support", "Drinking", "Alcoholics Anonymous meets in almost every town, and online at every hour.", [
        ("Alcoholics Anonymous: find A.A.", "https://www.aa.org/find-aa", "local A.A. offices by state, town or ZIP. Your state page below lists them all.", "", ""),
        ("Meeting Guide app", "https://www.aa.org/meeting-guide-app", "A.A.'s free phone app with in-person and online meetings near you.", "", ""),
        ("Online Intergroup of A.A.", "https://aa-intergroup.org/", "online A.A. meetings happening right now, any time of day.", "", ""),
        ("A.A. en español", "https://www.aa.org/es", "A.A. in Spanish, with the same finder.", "", ""),
    ]),
    ("drugs", "medical", "Drugs", "Groups for any drug, and groups for one drug in particular.", [
        ("Narcotics Anonymous", "https://www.na.org/meetingsearch/", "any drug, alcohol included. Find meetings near you or online.", "", ""),
        ("Virtual NA", "https://virtual-na.org/", "NA meetings online and by phone.", "", ""),
        ("Cocaine Anonymous", "https://ca.org/meetings/", "in-person, online and phone meetings.", "", ""),
        ("Crystal Meth Anonymous", "https://www.crystalmeth.org/", "meetings by city or online, and a helpline.", "(855) 638-4373", "8556384373"),
        ("Marijuana Anonymous", "https://marijuana-anonymous.org/", "online and phone meetings, and a short self-check.", "", ""),
    ]),
    ("any", "independent_living", "Any addiction, your way", "Not every group uses the 12 steps or a higher power. Pick the one that fits you.", [
        ("SMART Recovery", "https://meetings.smartrecovery.org/", "science-based, for any addiction, no higher power. In person and online.", "", ""),
        ("LifeRing Secular Recovery", "https://lifering.org/meetings/", "secular groups, local and online.", "", ""),
        ("Women for Sobriety", "https://womenforsobriety.org/", "groups for women, in person and online, many times a week.", "", ""),
        ("Recovery Dharma", "https://recoverydharma.org/meetings", "recovery built on meditation.", "", ""),
        ("Celebrate Recovery", "https://www.celebraterecovery.com/", "Christian recovery groups, mostly at churches.", "", ""),
        ("Wellbriety Movement", "https://wellbrietymovement.com/", "recovery rooted in Native American culture, with talking circles.", "", ""),
        ("Recovery community organizations", "https://facesandvoicesofrecovery.org/arco-members-on-the-map/", "local centers run by people in recovery, listed by city and state, from Faces & Voices of Recovery.", "", ""),
    ]),
    ("family", "heart", "Someone I love drinks or uses", "You can get support even if they don't want help yet.", [
        ("Al-Anon and Alateen", "https://al-anon.org/al-anon-meetings/find-an-al-anon-meeting/", "for family and friends of someone who drinks. Alateen is for teens.", "", ""),
        ("Nar-Anon", "https://www.nar-anon.org/find-a-meeting", "for family and friends of someone who uses drugs.", "", ""),
        ("Families Anonymous", "https://www.familiesanonymous.org/", "for parents and relatives of someone using drugs or alcohol.", "", ""),
        ("SMART Recovery Family and Friends", "https://smartrecovery.org/family/", "science-based meetings for families.", "", ""),
        ("Adult Children of Alcoholics", "https://adultchildren.org/", "for adults who grew up with drinking or a hard home.", "", ""),
        ("GRASP", "https://grasphelp.org/", "for people who lost someone to drugs or alcohol.", "", ""),
    ]),
    ("gambling", "dollar", "Gambling, spending and debt", "Betting apps made this easy to fall into. The help is free and private.", [
        ("Gamblers Anonymous", "https://gamblersanonymous.org/", "in-person, online and phone meetings, and a 20-question self-test.", "855-222-5542", "8552225542"),
        ("Gam-Anon", "https://www.gam-anon.org/", "for family and friends of someone who gambles.", "844-475-4213", "8444754213"),
        ("National Council on Problem Gambling", "https://www.ncpgambling.org/", "the national helpline, 1-800-MY-RESET, by call or text, and help in your state.", "1-800-697-3738", "18006973738"),
        ("Debtors Anonymous", "https://debtorsanonymous.org/", "for spending and debt. In person, by phone and online.", "", ""),
    ]),
    ("more", "food", "Food, smoking, relationships and feelings", "Twelve-step groups exist for most things people get stuck on.", [
        ("Overeaters Anonymous", "https://oa.org/find-a-meeting/", "for compulsive eating, in person and online.", "", ""),
        ("Nicotine Anonymous", "https://nicotine-anonymous.org/", "for quitting smoking, vaping and chewing.", "", ""),
        ("Co-Dependents Anonymous", "https://coda.org/find-a-meeting/quick-search-meetings-list", "for relationships that take more than they give.", "", ""),
        ("Emotions Anonymous", "https://emotionsanonymous.org/", "for anyone struggling with their emotions, in person and online.", "", ""),
    ]),
    ("grief", "comfort", "Grief", "Losing someone is lonely. These groups are full of people who know.", [
        ("GriefShare", "https://www.griefshare.org/", "weekly grief groups, mostly at churches, by ZIP code.", "", ""),
        ("The Compassionate Friends", "https://www.compassionatefriends.org/find-support/chapters/", "for families after a child dies, any age, by state and ZIP.", "", ""),
        ("American Foundation for Suicide Prevention", "https://afsp.org/find-a-support-group/", "groups for people who lost someone to suicide.", "", ""),
        ("TAPS", "https://www.taps.org/", "for anyone grieving a military death. Open 24/7.", "800-959-8277", "8009598277"),
        ("The Dougy Center", "https://www.dougy.org/", "grief support for children and teens.", "", ""),
        ("Share Pregnancy and Infant Loss Support", "https://nationalshare.org/", "for parents after a miscarriage, stillbirth or infant death.", "", ""),
        ("GRASP", "https://grasphelp.org/", "for people who lost someone to drugs or alcohol.", "", ""),
    ]),
    ("mental", "chat_q", "Mental health", "Peer groups run by people living with the same thing. Your state's NAMI is on your state page.", [
        ("Depression and Bipolar Support Alliance", "https://www.dbsalliance.org/support/chapters-and-support-groups/", "free peer groups in person and online, including groups for specific communities.", "", ""),
        ("Mental Health America", "https://mhanational.org/", "free screening tests and local affiliates.", "", ""),
        ("Recovery International", "https://recoveryinternational.org/", "peer meetings in person, by Zoom, phone and chat, some in Spanish.", "312-448-9387", "3124489387"),
        ("Anxiety and Depression Association of America", "https://adaa.org/supportgroups", "support groups near you and online.", "", ""),
        ("International OCD Foundation", "https://iocdf.org/ocd-finding-help/supportgroups/", "OCD groups, local, online and by phone.", "", ""),
        ("BEAM", "https://beam.community/", "Black mental health directory and healing circles.", "", ""),
        ("Postpartum Support International", "https://postpartum.net/", "for depression and anxiety around pregnancy and birth. Call or text.", "1-800-944-4773", "18009444773"),
    ]),
    ("caregivers", "daily_living", "Caring for someone", "Caregivers burn out quietly. These groups help.", [
        ("Alzheimer's Association", "https://www.alz.org/help-support/community/support-groups", "groups for dementia caregivers, and a 24/7 helpline.", "800-272-3900", "8002723900"),
        ("Family Caregiver Alliance", "https://www.caregiver.org/", "caregiver services by state, and support groups.", "", ""),
        ("Eldercare Locator", "https://eldercare.acl.gov/", "the government's finder for local help for older adults.", "1-800-677-1116", "18006771116"),
        ("Well Spouse Association", "https://wellspouse.org/", "for people caring for a husband, wife or partner.", "", ""),
        ("VA Caregiver Support", "https://www.caregiver.va.gov/", "for people caring for a veteran.", "1-855-260-3274", "18552603274"),
    ]),
    ("veterans", "veterans", "Veterans and military families", "Talk to someone who served. Most of this is free and doesn't need VA enrollment.", [
        ("Vet Centers", "https://www.vetcenter.va.gov/", "free counseling and groups for veterans and families, close to home.", "1-877-927-8387", "18779278387"),
        ("Vets4Warriors", "https://www.vets4warriors.com/", "24/7 peer support from veterans, by phone, chat or email.", "855-838-8255", "8558388255"),
        ("Military OneSource", "https://www.militaryonesource.mil/", "24/7 free, private counseling for service members and families.", "800-342-9647", "8003429647"),
        ("The American Legion", "https://mylegion.org/PersonifyEbusiness/Find-a-Post", "find a post near you.", "", ""),
        ("VFW", "https://www.vfw.org/find-a-post", "find a post near you.", "", ""),
        ("TAPS", "https://www.taps.org/", "for anyone grieving a military death.", "800-959-8277", "8009598277"),
    ]),
    ("parents", "children", "Parents and families", "Raising kids is hard. Nobody should do it alone.", [
        ("Postpartum Support International online groups", "https://postpartum.net/get-help/psi-online-support-meetings/", "free online groups for new and expecting parents.", "", ""),
        ("La Leche League", "https://llli.org/get-help/", "free breastfeeding help from a local leader or group.", "", ""),
        ("The MomCo", "https://www.themom.co/groupsearch", "local and online groups for moms.", "", ""),
        ("Parents Anonymous", "https://parentsanonymous.org/", "a 24/7 free helpline for parents and kids.", "855-427-2736", "8554272736"),
        ("Parent to Parent USA", "https://www.p2pusa.org/", "connects parents of kids with disabilities or health needs to a parent who's been there.", "", ""),
        ("PFLAG", "https://pflag.org/find-a-chapter/", "for LGBTQ+ people and their families. Find a chapter or a virtual meeting.", "", ""),
    ]),
    ("disability", "equipment", "Disability and illness", "People living with the same condition are the best guides to it.", [
        ("Centers for Independent Living", "https://www.ilru.org/projects/cil-net/cil-center-and-association-directory", "run by and for people with disabilities, in every state.", "", ""),
        ("Hearing Loss Association of America", "https://www.hearingloss.org/find-support/hlaa-chapters/", "local chapters.", "", ""),
        ("National Federation of the Blind", "https://nfb.org/about-us/state-affiliates", "affiliates in every state.", "", ""),
        ("Brain Injury Association of America", "https://biausa.org/find-bia", "your state's affiliate.", "1-800-444-6443", "18004446443"),
        ("Amputee Coalition", "https://amputee-coalition.org/service/find-a-support-group", "local groups and monthly online ones.", "", ""),
        ("United Spinal Association", "https://unitedspinal.org/support/chapter-network/", "chapters for wheelchair users and spinal cord injury.", "800-962-9629", "8009629629"),
        ("Autism Society", "https://autismsociety.org/local-support/", "local affiliates by state.", "1-800-328-8476", "18003288476"),
        ("Epilepsy Foundation", "https://www.epilepsy.com/local", "your local office.", "1-800-332-1000", "18003321000"),
        ("Parkinson's Foundation", "https://www.parkinson.org/your-area", "local groups and events.", "1-800-473-4636", "18004734636"),
        ("American Stroke Association", "https://www.stroke.org/SupportGroup", "stroke groups by ZIP code.", "", ""),
        ("Cancer Support Community", "https://www.cancersupportcommunity.org/find-location-near-you", "local centers, including Gilda's Club.", "", ""),
        ("American Cancer Society", "https://www.cancer.org/support-programs-and-services/resource-search.html", "free and low-cost support near you.", "1-800-227-2345", "18002272345"),
    ]),
]

# Guides made for one group of people (the same family of free guides).
MADE_FOR = [
    ("https://guide.vethomeguard.org/", "veterans", "Veteran or military family", "Veteran Resource Guide"),
    ("https://mobilitytalk.org/", "service_dog", "Living with a disability", "Mobility Talk"),
    ("https://www.yogamomtalk.com/", "children", "Mom or parent", "Yoga Mom Talk"),
    ("https://ninas-map.com/", "map_pin", "Native American or Indigenous", "Nina's Map"),
    ("https://afromaps.org/", "independent_living", "Black, or building Black community", "Afromaps"),
    ("https://the-reefer.com/", "medical", "Medical cannabis patient", "The Reefer"),
    ("https://abuseofoffice.org/rights.html", "shield", "Arrested or jailed in Ohio", "Abuse of Office"),
]


def build(page, ic, ext, checklist, tiles, URLS):
    def tel(display, digits):
        return f'<a href="tel:{digits}">{display}</a>'

    def entry(name, url, what, phone, digits):
        t = f"<strong>{ext(url, name)}</strong>: {what}"
        if phone:
            t += f" {tel(phone, digits)}."
        return t

    def sources(items, extra=""):
        lis = "".join(f"<li>{s}</li>" for s in items)
        return (f'<section aria-labelledby="src-h"><h2 id="src-h">Sources</h2><ul class="src">{lis}</ul>{extra}'
                f'<p class="checked">Checked {CHECKED_ON}.</p></section>')

    def cols(items):
        return '<ul style="columns:2 280px;column-gap:28px;padding-left:1.25em">' + "".join(
            f'<li style="break-inside:avoid;margin:0 0 10px">{x}</li>' for x in items) + "</ul>"

    def made_for(P, hid):
        tl = "".join(f'<li><a class="tile" href="{h}" target="_blank" rel="noopener"><span class="pic">{ic(i)}</span><span class="tl">{w}</span>'
                     f'<span class="th">{g}</span><span class="sr"> (opens in a new tab)</span></a></li>' for h, i, w, g in MADE_FOR)
        return (f'<section aria-labelledby="{hid}"><h2 id="{hid}">Help made for who you are</h2>'
                f'<p class="lead2">Free guides, each made for one group of people.</p><ul class="tiles">{tl}</ul></section>')

    talk_now = [
        ("tel:18006624357", "phone", "1-800-662-4357", "Drugs or alcohol, 24/7", "tile-blue"),
        ("tel:988", "crisis", "988", "Call when it's too heavy", "tile-calm"),
        ("sms:988", "text_msg", "Text 988", "Same help, by text", "tile-calm"),
        ("tel:18006973738", "dollar", "1-800-MY-RESET", "Gambling, call or text", ""),
        ("tel:18007848669", "no", "1-800-QUIT-NOW", "Your state's quitline", ""),
        ("tel:211", "phone", "211", "Groups and help near you", ""),
    ]

    by_name = sorted(STATES.values(), key=lambda v: v["name"])
    state_pills = '<div class="finder">' + "".join(
        f'<a href="help-groups/{v["slug"]}.html">{ic("map_pin")}<span>{v["name"]}</span></a>' for v in by_name) + "</div>"

    jump = [(f"#{a}", i, h, "", "") for a, i, h, _, _ in SECTIONS]
    hints = {"alcohol": "AA", "drugs": "NA and more", "any": "Non-12-step too", "family": "Al-Anon, Nar-Anon",
             "gambling": "Betting, debt", "more": "Food, smoking", "grief": "After a loss", "mental": "Depression, anxiety",
             "caregivers": "Burned out", "veterans": "Talk to a vet", "parents": "Moms, dads", "disability": "Living with it"}
    short = {"alcohol": "Drinking", "drugs": "Drugs", "any": "Any addiction", "family": "Someone I love", "gambling": "Gambling",
             "more": "Food and more", "grief": "Grief", "mental": "Mental health", "caregivers": "Caregiving",
             "veterans": "Veterans", "parents": "Parents", "disability": "Disability"}
    jump = [(h, i, short[h[1:]], hints[h[1:]], c) for h, i, t, _, c in jump]

    secs = "".join(
        f'<section aria-labelledby="{a}-h" id="{a}"><h2 id="{a}-h">{ic(i)} {h}</h2><p>{intro}</p>'
        f'{checklist([(i, entry(*e)) for e in items])}</section>' for a, i, h, intro, items in SECTIONS)

    hub = f"""
<section aria-labelledby="sg-states"><h2 id="sg-states">{ic("map_pin")} Groups in your state</h2>
<p class="lead2">Every state has local offices that keep the meeting lists. Pick yours.</p>{state_pills}</section>
<section aria-labelledby="sg-what"><h2 id="sg-what">What's going on?</h2><p class="lead2">Tap the one closest to you.</p>{tiles(jump)}</section>
<section aria-labelledby="sg-first" class="panel"><h2 id="sg-first">Your first meeting</h2>{checklist([
 ("yes", "It's free. Nobody asks for money, insurance or ID."),
 ("peer_support", "You can sit in the back and just listen. Nobody makes you talk."),
 ("door_out", "<strong>Open</strong> meetings welcome anyone, including family and the curious. <strong>Closed</strong> meetings are for people who have the problem."),
 ("clock", "Online meetings run at every hour, so there's one tonight."),
 ("differs", "Every group feels different. Try a few before you decide."),
 ("lock", "What's said there stays there. You can use only your first name."),
])}
<p>An addiction is anything you keep doing after it starts costing you money, health, work or people. It isn't a moral failing, and you don't have to hit bottom to get help.</p></section>
{secs}
{made_for("", "sg-you")}
<section aria-labelledby="sg-now"><h2 id="sg-now">{ic("phone")} Talk to someone today</h2><p>Free and private. A person answers.</p>{tiles(talk_now)}
{checklist([
 ("phone", "<strong>1-800-662-4357</strong> is SAMHSA's National Helpline: free treatment referrals, 24/7, in English and Spanish."),
 ("crisis", "<strong>988</strong> is the Suicide and Crisis Lifeline. Veterans, press 1."),
 ("search", ext("https://findtreatment.gov/", "FindTreatment.gov") + " lists every licensed treatment place, searchable by insurance and cost."),
 ("medical", "Treatment is real medicine. For opioids and alcohol, there are medicines that cut the risk of relapse and death. Ask a doctor."),
 ("clock", "Stopping heavy drinking or some drugs suddenly can be dangerous. Get medical help to stop safely."),
 ("phone", "<strong>211</strong> knows the groups and services near you. Call it or search " + ext("https://www.211.org/", "211.org") + "."),
])}</section>
{sources([ext(u, n) for n, u in [("Alcoholics Anonymous", "https://www.aa.org/find-aa"), ("Narcotics Anonymous", "https://www.na.org/meetingsearch/"),
           ("Al-Anon", "https://al-anon.org/al-anon-meetings/find-an-al-anon-meeting/"), ("SMART Recovery", "https://meetings.smartrecovery.org/"),
           ("National Council on Problem Gambling", "https://www.ncpgambling.org/"), ("SAMHSA National Helpline", "https://www.samhsa.gov/find-help/helplines/national-helpline"),
           ("988 Lifeline", "https://988lifeline.org/"), ("FindTreatment.gov", "https://findtreatment.gov/"), ("211", "https://www.211.org/"),
           ("Smokefree.gov: 1-800-QUIT-NOW", "https://smokefree.gov/talk-to-an-expert"), ("Veterans Crisis Line", "https://www.veteranscrisisline.net/")]],
          "<p>Each group above is linked to its own site, read on the date below. We list groups; we don't run them or vouch for any one meeting.</p>")}
"""
    URLS.append(page("help-groups.html", "Help groups near you: AA, NA, Al-Anon, grief and mental health groups in every state | Earth Rules",
                     "Free support groups in every state: AA and NA offices, Al-Anon, SMART Recovery, gambling, grief, mental health, caregivers, veterans, parents and disability groups.",
                     "EARTH RULES · HELP GROUPS", "Help groups.",
                     "Free groups where people who've been there help each other. For drinking, drugs, family, grief, mental health and more, in every state.",
                     hub))

    # ---------- one page per state ----------
    for c, v in STATES.items():
        n, s = v["name"], v["slug"]
        P = "../"
        aa, na, al, nami, gam = v["aa"], v["na"], v["alanon"], v["nami"], v["gambling"]
        aa_sorted = sorted(aa, key=lambda e: e["name"].lower())
        if aa_sorted:
            aa_html = (f'<p>Each office below keeps the meeting list for its part of {n}. Pick the one nearest you.</p>'
                       + cols([ext(e["url"], e["name"]) for e in aa_sorted]))
        else:
            aa_html = (f'<p>A.A.\'s offices in {n} list phone numbers only, with no websites. Find their numbers on '
                       + ext("https://www.aa.org/find-aa", "A.A.'s finder") + ".</p>")
        aa_html += checklist([
            ("device", "All meetings on your phone: the free " + ext("https://www.aa.org/meeting-guide-app", "Meeting Guide app") + "."),
            ("clock", "Online now, any hour: " + ext("https://aa-intergroup.org/", "Online Intergroup of Alcoholics Anonymous") + "."),
        ])
        na_html = (cols([ext(e["url"], e["name"]) for e in na]) if na else "") + checklist([
            ("search", "Search every NA meeting: " + ext("https://www.na.org/meetingsearch/", "NA meeting search") + "."),
            ("clock", "Online and by phone: " + ext("https://virtual-na.org/", "Virtual NA") + "."),
            ("independent_living", "Want another way? " + ext("https://meetings.smartrecovery.org/", "SMART Recovery") + " and "
             + f'<a href="{P}help-groups.html#any">other groups</a> meet in {n} and online.'),
        ])
        fam = [ext(e["url"], e["name"].replace(" (area)", "")) for e in al]
        fam_html = (f"<p>Al-Anon is for family and friends of someone who drinks. Alateen is for teens.</p>" + cols(fam) if fam else
                    f'<p>Al-Anon is for family and friends of someone who drinks. Find meetings in {n} on '
                    + ext("https://al-anon.org/al-anon-meetings/find-an-al-anon-meeting/", "Al-Anon's finder") + ".</p>")
        fam_html += checklist([
            ("heart", "Someone using drugs: " + ext("https://www.nar-anon.org/find-a-meeting", "Nar-Anon") + " and "
             + ext("https://www.familiesanonymous.org/", "Families Anonymous") + "."),
            ("dollar", "Someone gambling: " + ext("https://www.gam-anon.org/", "Gam-Anon") + "."),
        ])
        if nami:
            e = nami[0]
            m = f"<strong>{ext(e['url'], e['name'])}</strong>: free classes and peer support groups for people living with mental illness and their families."
            if e.get("phone"):
                d = "".join(ch for ch in e["phone"] if ch.isdigit())
                m += f" HelpLine: {tel(e['phone'], d)}."
            mental = [("chat_q", m)]
        else:
            mental = []
        mental += [
            ("peer_support", ext("https://www.dbsalliance.org/support/chapters-and-support-groups/", "Depression and Bipolar Support Alliance") + ": peer groups in person and online."),
            ("crisis", "Too heavy to carry tonight? Call or text <a href=\"tel:988\">988</a>."),
        ]
        g = []
        for e in gam:
            g.append(("dollar", f"<strong>{ext(e['url'], e['name'])}</strong>: {n}'s problem gambling council, with local help and treatment."))
        if c == "OH":
            g.append(("phone", "Ohio's Problem Gambling Helpline, call or text: " + tel("1-800-589-9966", "18005899966") + ", 24/7."))
        g += [("phone", "National helpline, call or text: " + tel("1-800-MY-RESET (1-800-697-3738)", "18006973738") + "."),
              ("peer_support", ext("https://gamblersanonymous.org/", "Gamblers Anonymous") + ": meetings in person, online and by phone.")]
        more = tiles([(f"{P}help-groups.html#{a}", i, short[a], hints[a], "") for a, i, h, _, _ in SECTIONS
                      if a in ("grief", "caregivers", "veterans", "parents", "disability", "more")])
        guides = checklist([(i, f"<strong>{who}:</strong> <a href=\"{u}\">{label}</a>") for i, who, label, u in v["guides"]])
        if c == "OH":
            guides += f'<p>More Ohio rules and help: <a href="{P}states/ohio.html">Earth Rules: Ohio</a>.</p>'
        onpage = '<div class="finder">' + "".join(f'<a href="#{a}">{ic(i)}<span>{t}</span></a>' for a, i, t in [
            ("aa", "peer_support", "Drinking"), ("na", "medical", "Drugs"), ("family", "heart", "Family"),
            ("mental", "chat_q", "Mental health"), ("gambling", "dollar", "Gambling"), ("more", "comfort", "Grief and more")]) + "</div>"
        src = [ext("https://www.aa.org/find-aa/world?cc=US", "Alcoholics Anonymous: offices in the United States"),
               ext("https://www.na.org/meetingsearch/", "Narcotics Anonymous: find NA near you"),
               ext("https://al-anon.org/al-anon-meetings/find-an-al-anon-meeting/", "Al-Anon Family Groups")]
        if nami:
            src.append(ext(nami[0]["url"], nami[0]["name"]))
        if gam:
            src.append(ext("https://www.ncpgambling.org/", "National Council on Problem Gambling: state affiliates"))
        if c == "OH":
            src.append(ext("https://pausebeforeyouplay.org/get-help/", "Ohio Problem Gambling Helpline"))
        body = f"""
<section aria-labelledby="st-jump"><h2 id="st-jump" class="sr">On this page</h2>{onpage}</section>
<section aria-labelledby="aa-h" id="aa"><h2 id="aa-h">{ic("peer_support")} Drinking: A.A. in {n}</h2>{aa_html}</section>
<section aria-labelledby="na-h" id="na"><h2 id="na-h">{ic("medical")} Drugs: NA in {n}</h2>{na_html}</section>
<section aria-labelledby="fam-h" id="family"><h2 id="fam-h">{ic("heart")} Someone you love: Al-Anon in {n}</h2>{fam_html}</section>
<section aria-labelledby="mh-h" id="mental"><h2 id="mh-h">{ic("chat_q")} Mental health</h2>{checklist(mental)}</section>
<section aria-labelledby="gb-h" id="gambling"><h2 id="gb-h">{ic("dollar")} Gambling</h2>{checklist(g)}</section>
<section aria-labelledby="mo-h" id="more"><h2 id="mo-h">{ic("comfort")} Grief, caregivers, veterans, parents and more</h2>
<p>These groups meet in {n} and online. Tap one to see them.</p>{more}</section>
<section aria-labelledby="gd-h" id="guides"><h2 id="gd-h">{ic("book")} More free guides for {n}</h2>{guides}</section>
<p><a href="{P}help-groups.html">All help groups</a> · <a href="{P}help-groups.html#sg-states">Another state</a></p>
{sources(src, "<p>Each office is linked as its organization lists it. We list groups; we don't run them or vouch for any one meeting.</p>")}
"""
        url = f"{SITE}/help-groups/{s}.html"
        URLS.append(page(f"help-groups/{s}.html", f"Help groups in {n}: AA, NA, Al-Anon and NAMI near you | Earth Rules",
                         f"Free support groups in {n}: every A.A. office and NA region, Al-Anon, NAMI, gambling help, and groups for grief, caregivers, veterans and parents.",
                         f"EARTH RULES · HELP GROUPS · {n.upper()}", f"Help groups in {n}.",
                         f"The local offices that keep the meeting lists, plus groups for families, mental health and more.",
                         body, crumbs=[("Earth Rules", SITE + "/"), ("Help groups", SITE + "/help-groups.html"), (n, url)]))
