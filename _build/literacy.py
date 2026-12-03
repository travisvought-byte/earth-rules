"""Institutional Literacy 101: how power really works, in nine lessons. A section of Earth Rules, linked from Tardy School
and the Civic region. The lesson names and one-line questions, the principle and the opening paragraphs are the owner's
own words (Travis Vought, December 3, 2026); keep them as written. Every legal claim in the examples has a source below
it, read on the date in CHECKED. Imported by build.py."""

DIR = "institutional-literacy"
HUB = DIR + "/index.html"
CHECKED = "December 3, 2026"
KICKER = "EARTH RULES · INSTITUTIONAL LITERACY 101"

# Owner's words, verbatim.
PRINCIPLE = "Never confuse someone’s position of authority with their actual scope of authority."
WHY = [
    "Institutional literacy should be a fundamental part of public education. Understanding how power operates "
    "shouldn’t be reserved for lawyers, executives, compliance officers and politicians.",
    "Teaching people to understand institutional power is considerably more empowering than simply teaching them to respect it.",
]

# The six parts of life every lesson draws its examples from: key, icon, label.
AREAS = [("work", "work_school", "Work"), ("bank", "dollar", "Banking"), ("gov", "ballot", "Government"),
         ("health", "medical", "Health care"), ("school", "school", "School"), ("nonprofit", "peer_support", "Nonprofits")]

# Sources, read and confirmed on CHECKED. (url, label)
def _cfr(t, s):
    return (f"https://www.law.cornell.edu/cfr/text/{t}/{s}", f"{t} CFR § {s}")


def _usc(t, s):
    return (f"https://www.law.cornell.edu/uscode/text/{t}/{s}", f"{t} U.S. Code § {s}")


S = {
    "iep_team": (_cfr(34, "300.321")[0], "34 CFR § 300.321: who is on a child's IEP team (the parents first)"),
    "reg_e_errors": (_cfr(12, "1005.11")[0], "12 CFR § 1005.11: how banks must handle errors you report, within 60 days of the statement"),
    "overdraft": (_cfr(12, "1005.17")[0], "12 CFR § 1005.17: banks need your opt-in for ATM and one-time debit card overdraft fees"),
    "billing": (_usc(15, "1666")[0], "15 U.S. Code § 1666: credit card billing errors, 60 days to report in writing"),
    "records": (_cfr(45, "164.524")[0], "45 CFR § 164.524: your right to see and copy your health records"),
    "ferpa": (_cfr(34, "99.10")[0], "34 CFR § 99.10: parents' right to see school records within 45 days"),
    "ada_hardship": (_usc(42, "12112")[0], "42 U.S. Code § 12112: reasonable accommodation unless undue hardship"),
    "ada_employer": (_usc(42, "12111")[0], "42 U.S. Code § 12111: the ADA covers employers with 15 or more employees"),
    "disability": (_usc(42, "12102")[0], "42 U.S. Code § 12102: what counts as a disability, including learning, reading and concentrating"),
    "exempt": (_cfr(29, "541.2")[0], "29 CFR § 541.2: a job title alone doesn't make someone exempt from overtime"),
    "appeals": (_cfr(45, "147.136")[0], "45 CFR § 147.136: health plan appeals and independent external review"),
    "drug_exception": (_cfr(45, "156.122")[0], "45 CFR § 156.122: asking a plan to cover a drug that isn't on its list"),
    "c3": (_usc(26, "501")[0], "26 U.S. Code § 501(c)(3): charities may not campaign for or against candidates"),
    "990": (_usc(26, "6104")[0], "26 U.S. Code § 6104: charities must let the public see their annual returns"),
    "foia": (_usc(5, "552")[0], "5 U.S. Code § 552: the Freedom of Information Act"),
    "ohio_records": ("https://codes.ohio.gov/ohio-revised-code/section-149.43", "Ohio Revised Code 149.43: Ohio public records"),
    "ohio_meetings": ("https://codes.ohio.gov/ohio-revised-code/section-121.22", "Ohio Revised Code 121.22: Ohio open meetings"),
    "rulemaking": (_usc(5, "553")[0], "5 U.S. Code § 553: federal agencies take public comment on proposed rules"),
    "snap_hearing": (_cfr(7, "273.15")[0], "7 CFR § 273.15: SNAP fair hearings"),
    "medicaid_hearing": (_cfr(42, "431.220")[0], "42 CFR § 431.220: Medicaid fair hearings"),
    "ssa_waiver": (_cfr(20, "404.506")[0], "20 CFR § 404.506: Social Security overpayment waivers"),
    "ocr": (_cfr(34, "100.7")[0], "34 CFR § 100.7: civil rights complaints about schools, within 180 days"),
    "state_complaint": (_cfr(34, "300.153")[0], "34 CFR § 300.153: special education state complaints"),
    "due_process": (_cfr(34, "300.507")[0], "34 CFR § 300.507: special education due process complaints"),
    "medicare_ncd": (_usc(42, "1395y")[0], "42 U.S. Code § 1395y(l): Medicare coverage decisions and public comment"),
    "med_board": ("https://codes.ohio.gov/ohio-revised-code/chapter-4731", "Ohio Revised Code Chapter 4731: the State Medical Board of Ohio"),
    "eeoc": ("https://www.eeoc.gov/how-file-charge-employment-discrimination", "EEOC: How to file a charge of employment discrimination"),
    "ohio_charities": ("https://www.ohioattorneygeneral.gov/Business/Services-for-Charities", "Ohio Attorney General: Charitable Ohio"),
    "aoo": ("https://abuseofoffice.org/offices/", "Abuse of Office: what public officials must do, and who holds them to it"),
}

# Earth Rules pages to read next: path, icon, title, hint.
P = {
    "laws": ("how-laws-are-made.html", "document", "How laws are made", "Bills, votes, ballot issues"),
    "rights": ("rights/index.html", "rights_legal", "Your rights", "Federal and Ohio"),
    "fine": ("fine-print.html", "search", "Fine print", "Read before you sign"),
    "workers": ("rights/workers.html", "work_school", "Worker rights", "Pay, safety, fair treatment"),
    "patients": ("rights/patients.html", "medical", "Patient rights", "Records, consent, bills"),
    "consumers": ("rights/consumers.html", "store", "Consumer rights", "Refunds, disputes, debt"),
    "students": ("rights/students.html", "school", "Student rights", "School records, discipline"),
    "disability": ("rights/disability.html", "service_dog", "Disability rights", "Access and accommodations"),
    "critical": ("critical-thinking.html", "chat_q", "Critical thinking", "Who says so? How?"),
    "tricks": ("manipulation.html", "megaphone", "Spot the trick", "Persuasion, propaganda, bias"),
    "coverage": ("coverage.html", "medical", "Health coverage", "Medicaid, Medicare, VA"),
    "rep": ("contact-representative.html", "send", "Contact your representative", "Make your voice count"),
    "voting": ("voting.html", "ballot", "Voting", "Register, ID, where to vote"),
    "papers": ("papers.html", "idcard", "Papers", "ID, birth certificate"),
    "bill": ("reading-a-bill.html", "document", "Reading a bill", "What you really owe"),
    "money": ("money.html", "dollar", "Money", "Interest, credit, debt traps"),
}

# The nine lessons. slug, icon, name, owner's one-line question (verbatim), the idea, questions to ask,
# extra section (heading, html) or None, examples by area, one thing to try, pages to read next, source keys.
LESSONS = [
    ("authority", "idcard", "Authority", "Who has power, who granted it, and what limits it?",
     "Power in an institution is always handed to someone by something: a law, a vote, a contract or a job description. "
     "Whatever handed over the power also sets its limits. Find where the power came from and you'll find what it can't do.",
     ["Who is actually making this decision?", "What gave them the power to make it: a law, a policy, a contract or a job title?",
      "What are they not allowed to do?", "Who can overrule them?"],
     ("Position is not scope", "<p>A title tells you where someone sits. It doesn't tell you what they're allowed to do. "
      "A manager, an officer or a director has power only over what their law, policy or contract gives them. Outside that, "
      "their say-so is an opinion.</p>"),
     {"work": "In many workplaces a shift supervisor can set your schedule but can't change your pay or fire you on their own. The handbook or HR policy says who can.",
      "bank": "A teller or phone rep follows bank policy and often can't reverse a fee. A supervisor or the disputes team may be able to. Asking who can approve it gets you further than asking the same person twice.",
      "gov": "A police officer enforces laws but can't make new ones. A permit clerk processes forms, while the council or zoning board sets the rules the clerk follows.",
      "health": "Your doctor recommends and orders care. Your insurance plan decides what it pays for, under the plan's terms and the law. Neither one decides for you whether you accept the treatment.",
      "school": "A teacher sets classroom rules, the school board sets district policy, and state and federal law sit above both. A student's IEP is decided by the IEP team, which includes the parents, not by one teacher.",
      "nonprofit": "The executive director runs the day-to-day work, but the board of directors holds final authority, and the bylaws say what the board itself can do."},
     "Next time someone says you must, or you can't, ask calmly: \"Can you show me the rule that says that, and who can approve an exception?\"",
     ["laws", "rights", "fine"], ["iep_team"]),

    ("rules", "document", "Rules", "Distinguish laws, regulations, policies, contracts and informal expectations.",
     "Not every rule carries the same weight. A law, a regulation, a contract, a policy and an unwritten expectation are "
     "different things, with different consequences and different ways to push back.",
     ["Is this a law, a regulation, a contract, a policy or just an expectation?", "Who wrote it, and who enforces it?",
      "What actually happens if it's broken?"],
     ("The five kinds of rules", "<ol class=\"steps\">"
      "<li><strong>Laws</strong> are passed by Congress, a state legislature, or a city or county council. Breaking one can mean fines or jail.</li>"
      "<li><strong>Regulations</strong> are written by government agencies, using power a law gives them. They carry the force of law.</li>"
      "<li><strong>Contracts</strong> are promises both sides agreed to, like a lease, a loan or a job offer. A court can enforce them.</li>"
      "<li><strong>Policies</strong> are an organization's own rules. They can cost you a job or an account, but they are not law.</li>"
      "<li><strong>Informal expectations</strong> are \"how we do things here.\" They matter socially, but on their own they enforce nothing.</li></ol>"
      "<p>The constitution sits above all of them. A higher rule beats a lower one: a policy or a contract can't require you "
      "to break the law, and many rights the law gives you can't be signed away.</p>"),
     {"work": "Minimum wage is law. The dress code is policy. A union contract or signed offer is a contract. Staying late without being asked is an expectation.",
      "bank": "A federal regulation sets the steps a bank must follow when you report an error or an unauthorized electronic transfer. The overdraft fee is the bank's own price, written into your account agreement, which is a contract.",
      "gov": "A law creates a benefit program. The agency writes regulations on who qualifies. The local office has its own procedures. When they clash, the law wins.",
      "health": "Federal privacy rules give you the right to see and get a copy of your medical records. The clinic's form for asking is its policy, and that policy can't take the right away.",
      "school": "State law sets the ages when school is required. The student handbook is school or district policy. A teacher's no-phones rule may be classroom policy.",
      "nonprofit": "Federal tax law bars a 501(c)(3) charity from campaigning for or against a candidate. Its bylaws are its own rules. A donor's written conditions on a gift limit how the charity may spend it."},
     "Pick one rule you follow at work or school and work out which of the five kinds it is.",
     ["laws", "fine", "workers"], ["reg_e_errors", "records", "c3"]),

    ("interpretation", "search", "Interpretation", "Understand what a rule actually says rather than what someone claims it says.",
     "People often describe a rule from memory, from habit, or in the way that suits them. What counts is the written text. "
     "Read it yourself before you accept someone's summary.",
     ["Can I see the actual text?", "Does it say must or may?", "Does it apply to my situation?", "Is this the current version?"],
     ("Words that change the meaning", "<ul>"
      "<li><strong>Must</strong> or <strong>shall</strong> means required. <strong>May</strong> means allowed, not required.</li>"
      "<li><strong>And</strong> means every condition has to be met. <strong>Or</strong> means any one of them is enough.</li>"
      "<li><strong>Including</strong> usually gives examples, not the whole list.</li>"
      "<li>Look for a <strong>definitions</strong> section. An everyday word can have a special meaning there.</li>"
      "<li>Check the <strong>date</strong>, so you're reading the current version.</li>"
      "<li>Check <strong>who it covers</strong>. Many rules apply only to some people, places or sizes of organization.</li></ul>"),
     {"work": "A manager says you get no overtime because you're salaried. Under federal rules a salary alone doesn't decide it: your pay level and your actual duties do, and a job title alone isn't enough.",
      "bank": "A rep says a fee can't be waived. If your account agreement says the bank may waive it, that's a choice the bank can make, not a ban.",
      "gov": "An office asks for a document the form's instructions don't list. Ask which rule requires it.",
      "health": "A denial letter quotes an exclusion in your plan. Read the plan's own words to see whether your care actually fits it.",
      "school": "A school says a student with good grades can't get a Section 504 plan. The legal test is whether a disability substantially limits a major life activity, such as learning, reading or concentrating. Good grades don't settle that on their own.",
      "nonprofit": "Someone says the board voted, so it's final. The bylaws say how many members must be present and how votes are taken. A vote that skipped those steps may not count."},
     "Find one rule someone has told you about. Get the written version and read it. Note any difference between what it says and what you were told.",
     ["fine", "critical", "tricks"], ["exempt", "disability"]),

    ("exceptions", "sliders", "Exceptions", "Identify exemptions, discretionary authority and conflicting requirements.",
     "Most rules have exceptions, most people who apply rules have some room to decide, and rules sometimes conflict. "
     "A first no often means \"not under the standard rule,\" not \"never.\"",
     ["Is there an exception, a waiver or a hardship process?", "Who has the discretion to say yes?",
      "Does another rule conflict with this one?"],
     ("Kinds of exceptions", "<ul>"
      "<li><strong>Exemptions:</strong> the rule doesn't apply to certain people, situations or sizes of organization.</li>"
      "<li><strong>Discretion:</strong> the person in charge is allowed to choose, within limits.</li>"
      "<li><strong>Waivers and hardship exceptions:</strong> you ask, and someone with authority says yes.</li>"
      "<li><strong>Conflicts:</strong> when two rules disagree, the higher rule usually wins, and a specific rule often beats a general one.</li></ul>"),
     {"work": "Employers with 15 or more employees must make reasonable accommodations for a disability unless it would cause undue hardship. Ask in writing.",
      "bank": "Many banks can refund a fee or offer a hardship plan on a loan, but front-line staff may not mention it. Ask who can approve it.",
      "gov": "Social Security can waive collecting an overpayment when you weren't at fault and collecting it would defeat the purpose of the benefits or be unfair. You have to ask.",
      "health": "Many health plans must have a way to ask them to cover a drug that isn't on their list. Your doctor usually backs the request.",
      "school": "Attendance and deadline rules often have exceptions for illness, disability or family emergencies, and a student's IEP or 504 plan can change how a rule applies to them.",
      "nonprofit": "A conflict-of-interest policy says when a board member with a personal stake must step out of a decision."},
     "When you're told no, ask: \"Is there an exception or a waiver, and who can approve it?\"",
     ["disability", "workers", "coverage"], ["ada_employer", "ada_hardship", "ssa_waiver", "drug_exception"]),

    ("accountability", "shield", "Accountability", "Understand who enforces the rules and who oversees the enforcers.",
     "Everyone who enforces rules should answer to someone. Find the chain: who enforces this rule, who watches them, and "
     "who watches the watchers.",
     ["Who enforces this rule?", "Who supervises that person or office?", "Is there an outside agency, inspector or court above them?",
      "Is any of this public?"],
     None,
     {"work": "Your manager answers to HR and their own boss. Outside the company, the U.S. Department of Labor enforces wage rules, OSHA enforces safety rules and the EEOC enforces job discrimination laws.",
      "bank": "Federal and state regulators examine banks, and the Consumer Financial Protection Bureau takes complaints about banks, lenders and debt collectors.",
      "gov": "Police answer to their chief, the mayor or council, prosecutors and the courts. Elected officials answer to voters. In Ohio, Abuse of Office shows <a href=\"https://abuseofoffice.org/offices/\">what each public office must do, and who holds it to it</a>.",
      "health": "A state medical board licenses doctors and can discipline them. The federal Office for Civil Rights enforces health privacy rules.",
      "school": "A principal answers to the superintendent, who answers to an elected school board. The U.S. Department of Education's Office for Civil Rights takes discrimination complaints.",
      "nonprofit": "The board oversees the executive director. The IRS oversees a charity's tax-exempt status, and in Ohio the attorney general oversees charities."},
     "For one institution you deal with, write down who runs it, who they answer to, and where an outside complaint would go.",
     ["rights", "rep", "voting"], ["eeoc", "med_board", "ocr", "ohio_charities", "aoo"]),

    ("documentation", "camera", "Documentation", "Preserve evidence, establish timelines and request written decisions.",
     "Memory fades, and people remember conversations differently. Records don't. Whoever has the paper trail usually has "
     "the stronger case.",
     ["What would I need to prove this later?", "Do I have it in writing?", "What's the deadline, and when did the clock start?"],
     ("How to keep a record", "<ol class=\"steps\">"
      "<li>Keep copies of everything you sign, send or receive.</li>"
      "<li>Right after a call or meeting, write down the date, the time, who you spoke with and what was said.</li>"
      "<li>Follow up a phone call with a short email or letter: \"To confirm what we discussed today...\"</li>"
      "<li>Ask for decisions in writing, with the reason and the rule they're based on.</li>"
      "<li>Keep a simple timeline of what happened when.</li>"
      "<li>Write down every deadline the moment you learn it.</li></ol>"),
     {"work": "Keep pay stubs, schedules and emails. After a verbal warning or promise, send a short email that sums it up.",
      "bank": "Report a wrong or unauthorized charge right away and keep a copy. For many problems, federal rules give you 60 days from the statement that shows the error.",
      "gov": "Ask for decisions in writing. A written notice usually explains how, and by when, you can appeal. Public records laws let you ask for government documents.",
      "health": "You have the right to a copy of your medical records, usually within 30 days of asking. Keep every Explanation of Benefits from your insurer.",
      "school": "Parents can ask to see their child's education records, and the school must allow it within 45 days. Put requests for special education evaluations in writing and keep a dated copy.",
      "nonprofit": "Board minutes are the official record of decisions. A charity must let the public see its recent annual tax returns, called Form 990."},
     "Start a simple log for anything that matters: the date, who, what happened and what's next.",
     ["papers", "fine", "bill"], ["reg_e_errors", "billing", "foia", "ohio_records", "records", "ferpa", "990"]),

    ("recourse", "megaphone", "Recourse", "Understand appeals, grievances, complaints and oversight mechanisms.",
     "A no is rarely the last word. Most institutions have a way to appeal, and most have someone outside who can review "
     "them. The catch is deadlines, so learn them early.",
     ["How do I appeal, and by when?", "Who outside this organization can review it?", "Do I have to finish the inside steps first?"],
     ("The usual ladder", "<ol class=\"steps\">"
      "<li>Ask again, in writing, and ask who can approve it.</li>"
      "<li>Use the internal appeal or grievance process.</li>"
      "<li>File a complaint with the outside agency that oversees them.</li>"
      "<li>Ask for an independent review or a hearing.</li>"
      "<li>Go to court, usually with a lawyer or legal aid.</li></ol>"
      "<p>Many steps have strict deadlines. Missing one can end your case, even when you're right.</p>"),
     {"work": "Use the grievance process in a union contract or handbook. For job discrimination, a charge with the EEOC usually must be filed within 180 days, or 300 days where a state or local agency enforces a similar law.",
      "bank": "Dispute it with the bank first. If that fails, file a complaint with the Consumer Financial Protection Bureau.",
      "gov": "If SNAP or Medicaid is denied or cut, you have the right to a fair hearing.",
      "health": "If your health plan denies a claim, you can file an internal appeal, then ask for an external review by an independent reviewer.",
      "school": "In a special education dispute, parents can file a state complaint or ask for a due process hearing. Discrimination complaints can go to the Office for Civil Rights, usually within 180 days.",
      "nonprofit": "Raise concerns with the board first. In Ohio, complaints about a charity can also go to the attorney general."},
     "Find the appeal deadline on the last official letter you got, and put it on your calendar.",
     ["rights", "patients", "consumers"], ["eeoc", "snap_hearing", "medicaid_hearing", "appeals", "state_complaint", "due_process", "ocr", "ohio_charities"]),

    ("governance", "ballot", "Governance", "Learn how rules are created, amended, challenged and repealed.",
     "Rules aren't laws of nature. People wrote them through a process, and the same process can change them, challenge "
     "them or end them.",
     ["Who owns this rule?", "How is it changed, and who gets a say?", "When is the next chance to change it?"],
     ("How each kind of rule changes", "<ul>"
      "<li><strong>Laws:</strong> lawmakers pass, amend or repeal them, and in Ohio voters can too, by ballot issue. Courts can strike down a law that breaks the constitution.</li>"
      "<li><strong>Regulations:</strong> federal agencies usually must publish a proposed rule and take public comments before it becomes final.</li>"
      "<li><strong>Policies:</strong> whoever owns the policy can change it: a board, a committee or management.</li>"
      "<li><strong>Contracts:</strong> they change when both sides agree, often at renewal or bargaining time.</li></ul>"),
     {"work": "A union contract is renegotiated at bargaining time. Workplace policy can change when enough employees raise it through HR or an employee group.",
      "bank": "Federal agencies post proposed banking rules for public comment, and anyone can comment.",
      "gov": "City councils and legislative committees hear from the public. Ohio voters can put a law or an amendment on the ballot by petition. See <a href=\"{P}how-laws-are-made.html\">how laws are made</a>.",
      "health": "Before Medicare makes a national decision on what it covers, it must post the proposed decision and take public comment.",
      "school": "School board meetings in Ohio are open to the public, and most boards set aside time for public comment before they vote on policy.",
      "nonprofit": "The bylaws say how they can be amended, usually by a board vote. In membership groups, members may get a vote too."},
     "Pick one rule that bothers you. Find out who owns it and when it can next be changed.",
     ["laws", "rep", "voting"], ["rulemaking", "medicare_ncd", "ohio_meetings"]),

    ("incentives", "dollar", "Incentives", "Understand who benefits from existing institutional arrangements.",
     "Institutions do what their incentives reward. Look at who gets paid, promoted or protected by things staying the way "
     "they are. It explains a lot of behavior that otherwise looks random.",
     ["Who benefits if nothing changes?", "What is this person measured or paid on?", "What would saying yes cost them?",
      "Who pays when the system fails?"],
     None,
     {"work": "A manager judged on labor costs has a reason to keep hours down. Knowing that tells you which argument will land: cost, risk or results.",
      "bank": "Overdraft fees earn banks money. That's why federal rules make banks get your permission before charging overdraft fees on ATM and one-time debit card purchases.",
      "gov": "An office with a fixed budget has a reason to move slowly on costly requests. Elected officials respond most to the voters who show up and call.",
      "health": "When providers are paid per service, more services mean more pay. Prior approval rules save insurers money. Both shape the care you're offered.",
      "school": "Schools are judged on test scores and attendance, which can shape how they handle students who struggle.",
      "nonprofit": "Grants reward results that funders can measure, which can pull a charity toward what funders want. A charity's Form 990 shows its top salaries and how it spends its money."},
     "Next time an institution tells you no, ask what a yes would cost them. Then look for a way to make the yes cheaper.",
     ["tricks", "critical", "money"], ["overdraft", "990"]),
]


def page_icons():
    return {HUB: "rights_legal"} | {f"{DIR}/{l[0]}.html": l[1] for l in LESSONS}


def build(page, ic, ext, checklist, tiles, URLS):
    import re
    _ext = re.compile(r'<a href="(https?://[^"]+)">(.*?)</a>', re.S)

    def links(h):
        return _ext.sub(lambda m: ext(m.group(1), m.group(2)), h)

    crumb0 = [("Earth Rules", "https://earthrules.org/"), ("Institutional Literacy 101", "https://earthrules.org/" + HUB)]

    def sources(keys):
        items = "".join(f"<li>{ext(*S[k])}</li>" for k in keys)
        return (f'<section aria-labelledby="src-h"><h2 id="src-h">Sources</h2><ul class="src">{items}</ul>'
                f'<p class="checked">Checked {CHECKED}.</p></section>')

    def read_next(keys):
        return tiles([("{P}" + P[k][0], P[k][1], P[k][2], P[k][3], "") for k in keys])

    lesson_tiles = tiles([(f"{{P}}{DIR}/{l[0]}.html", l[1], f"{n}. {l[2]}", l[3], "") for n, l in enumerate(LESSONS, 1)])

    # ---------- the hub ----------
    hub = f"""
<section aria-labelledby="il-p" class="panel"><h2 id="il-p">The principle</h2><p class="lead2" style="margin:0">{PRINCIPLE}</p></section>
<section aria-labelledby="il-w"><h2 id="il-w">Why this matters</h2>{"".join(f"<p>{p}</p>" for p in WHY)}</section>
<section aria-labelledby="il-l"><h2 id="il-l">The nine lessons</h2><p class="lead2">Tap a picture. Any order, any speed.</p>{lesson_tiles}</section>
<section aria-labelledby="il-h" class="panel"><h2 id="il-h">How each lesson works</h2><p>The idea in plain words, the questions to ask,
real examples from six parts of life, and one thing to try this week.</p>
{checklist([(i, w) for _, i, w in AREAS])}
<div class="finder"><a href="{{P}}{DIR}/{LESSONS[0][0]}.html">{ic(LESSONS[0][1])}<span>Start with lesson 1: {LESSONS[0][2]}</span></a></div></section>
<p>Part of <a href="{{P}}tardy-school/index.html">Tardy School</a>: instruction for the tardy. General information, not legal advice.</p>
"""
    URLS.append(page(HUB, "Institutional Literacy 101: how power really works | Earth Rules",
                     "Nine plain lessons on how institutions use power: authority, rules, interpretation, exceptions, accountability, "
                     "documentation, recourse, governance and incentives, with real examples.",
                     KICKER, "Institutional Literacy 101.", "How power really works, in nine plain lessons.", hub, crumbs=crumb0))

    # ---------- the lessons ----------
    for n, (slug, icon, name, line, idea, qs, extra, ex, tryit, nxt, src) in enumerate(LESSONS, 1):
        path = f"{DIR}/{slug}.html"
        examples = '<ul class="check">' + "".join(
            f'<li>{ic(i)}<span><strong>{w}.</strong> {links(ex[k])}</span></li>' for k, i, w in AREAS) + "</ul>"
        body = f"""
<section class="tensec" aria-labelledby="ls-q"><h2 id="ls-q">In 10 seconds</h2><p>{idea}</p></section>
<section aria-labelledby="ls-a"><h2 id="ls-a">{ic("chat_q")} Ask these questions</h2>{checklist([("chat_q", q) for q in qs])}</section>
{f'<section aria-labelledby="ls-x"><h2 id="ls-x">{extra[0]}</h2>{extra[1]}</section>' if extra else ""}
<section aria-labelledby="ls-e"><h2 id="ls-e">Real examples</h2>{examples}</section>
<section aria-labelledby="ls-t" class="panel"><h2 id="ls-t">{ic("yes")} Try it</h2><p>{tryit}</p></section>
<section aria-labelledby="ls-r"><h2 id="ls-r">Read next</h2>{read_next(nxt)}</section>
"""
        if n < len(LESSONS):
            nl = LESSONS[n]
            body += (f'<nav class="nextup rg-civic" aria-label="Next lesson"><a class="nx" href="{nl[0]}.html">'
                     f'<small>Lesson {n + 1} of {len(LESSONS)}</small><b>{nl[2]}</b>{ic("bigarrow")}</a>'
                     f'<a class="all" href="index.html">All nine lessons</a></nav>')
        else:
            body += (f'<nav class="nextup rg-civic" aria-label="Back to the start"><a class="nx" href="index.html">'
                     f'<small>You finished all {len(LESSONS)} lessons</small><b>Back to Institutional Literacy 101</b>{ic("bigarrow")}</a>'
                     f'<a class="all" href="../tardy-school/index.html">Tardy School</a></nav>')
        body += sources(src)
        URLS.append(page(path, f"{name}: Institutional Literacy 101, lesson {n} | Earth Rules",
                         f"{line} {idea}"[:300], f"{KICKER} · LESSON {n} OF {len(LESSONS)}", name + ".", line, body,
                         crumbs=crumb0 + [(name, "https://earthrules.org/" + path)]))
