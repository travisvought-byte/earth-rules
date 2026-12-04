"""Learn the why first: people learn better when they know what something is for before they learn the steps.
A topic in the Brain region, right after How to learn, and linked from Tardy School and the home page.
The idea is one the owner (Travis Vought, December 4, 2026) found insightful: "being taught backwards" is different from
being taught something boring; understanding the purpose creates the demand for knowledge, and school often supplies the
knowledge before it creates that demand; some apparent inattention, including in ADHD, may be a response to lessons that
never say why they matter, though that is not a full explanation of ADHD. No diagnosis claims and no clinical advice.
Every research claim rests on a source below, read on CHECKED.
Imported by build.py."""

PATH = "learn-why-first.html"
TITLE = "Learn the why first"
HINT = "Purpose before steps"
ICON = "navigation"
CHECKED = "December 4, 2026"

SOURCES = [
    ("https://fhwaapps.fhwa.dot.gov/nhit/LearnersFirst/knowles-adult-learning-principles.htm",
     "Federal Highway Administration, National Highway Institute: Knowles' adult learning principles"),
    ("https://pmc.ncbi.nlm.nih.gov/articles/PMC4610746",
     "Canning and Harackiewicz (2015), &ldquo;Teach It, Don't Preach It,&rdquo; Motivation Science (PubMed Central)"),
    ("https://www.cdc.gov/adhd/about/adhd-in-adults.html", "CDC: ADHD in adults"),
]

BACKWARDS = [
    ("no", "Steps first: hold it like this, turn it this way, memorize the sizes."),
    ("no", "The point shows up at the end, if it shows up at all."),
    ("no", "You're asked to pay attention to pieces that don't connect to anything yet."),
]
FORWARDS = [
    ("yes", "The goal first: here's the engine, and here's why it won't start."),
    ("yes", "Each step answers a question you already have."),
    ("yes", "You start figuring out steps on your own, because you know where you're headed."),
]

ON_YOUR_OWN = [
    ("chat_q", "Ask &ldquo;What is this for?&rdquo; before you start. If nobody can tell you, find that out first."),
    ("search", "Look at the finished thing first: the running engine, the filed tax return, the meal on the plate."),
    ("wrench", "Start with a real problem you want solved. Learn each piece when the problem asks for it."),
    ("document", "Write one line in your own words about why this matters to you. Reasons you find yourself stick better than reasons you're handed."),
    ("reuse", 'Then use the study habits on <a href="{P}learn.html">how to learn</a> to make it last.'),
]
TEACHING_KIDS = [
    ("children", "Start with something they want: the cookies, the game, the bike. Fractions show up in the recipe. Reading shows up in the rules of the game."),
    ("chat_q", "Treat &ldquo;Why do I have to learn this?&rdquo; as a fair question, and answer it."),
    ("peer_support", "Ask them where they'd use it. Their own answer works better than your speech about why it matters."),
    ("clock", "When they drift off, check whether they know the goal before you blame their attention."),
]
TEACHING_AT_WORK = [
    ("work_school", "Start with what the job produces and who it's for. Then show the steps."),
    ("yes", "Show what &ldquo;done right&rdquo; looks like before the first step."),
    ("rights_legal", "Give the reason behind each rule. A rule with a reason is easier to remember and easier to follow."),
    ("differs", "When someone keeps getting it wrong, explain the purpose again before you explain the steps again."),
]


def page_icons():
    return {PATH: ICON}


def build(page, ic, ext, checklist, tiles, URLS):
    help_tiles = tiles([
        ("{P}tardy-school/index.html", "school", "Tardy School", "Practical lessons, no judgment", ""),
        ("{P}learn.html", "book", "How to learn", "Study habits that work", ""),
    ]).replace("</ul>", "") + "".join(
        f'<li><a class="tile tile-blue" href="{h}" target="_blank" rel="noopener"><span class="pic">{ic(i)}</span>'
        f'<span class="tl">{w}</span><span class="th">{g}</span><span class="sr"> (opens in a new tab)</span></a></li>'
        for h, i, w, g in [
            ("https://mobilitytalk.org/special-education.html", "school", "School rights: IEPs and 504 plans", "Mobility Talk"),
            ("https://www.yogamomtalk.com/help.html#kids-differently", "children", "My child learns or grows differently",
             "Autism, ADHD, delays: Yoga Mom Talk"),
        ]) + "</ul>"

    src = "".join(f"<li>{ext(u, t)}</li>" for u, t in SOURCES)
    body = f"""<section class="tensec rg-brain" aria-labelledby="q-h"><h2 id="q-h">In 10 seconds</h2>
<p><strong>What it is:</strong> People learn better when they know what something is for before they learn how to do it. The purpose gives every step a place to go.</p>
<p><strong>What to do:</strong> Before you learn anything, ask &ldquo;What is this for?&rdquo; When you teach, show the goal first, then the steps.</p></section>
<section aria-labelledby="tb-h"><h2 id="tb-h">{ic("wrench")} Taught backwards</h2>
<p>Picture someone teaching you to use a wrench for an hour: how to hold it, which size fits which bolt, which way to turn it. Every word is right. But nobody mentions that you're there to fix an engine. With nothing to hang it on, most of it slides right off.</p>
<p>Now start with the engine. &ldquo;This won't start. We need this part off.&rdquo; Suddenly every step has a reason. You remember it, and you start guessing the next step before anyone shows you.</p>
<p>That's the difference between being taught something boring and being taught backwards. A lot of school runs backwards: it hands out answers before anyone has a question.</p>
<h3>{ic("no")} Backwards</h3>{checklist(BACKWARDS)}
<h3>{ic("yes")} Purpose first</h3>{checklist(FORWARDS)}</section>
<section aria-labelledby="ww-h"><h2 id="ww-h">{ic("chat_q")} Why it works</h2>
<p class="lead2">Knowing the purpose creates the need to know.</p>
<p>Once you need something, you go looking for it, and you hold on to it when you find it. Lessons that start with the steps ask you to store pieces before you have anywhere to put them.</p>
<p>Malcolm Knowles spent his career studying how adults learn. In the list of his principles that the Federal Highway Administration uses to train its instructors, the first one is that adults &ldquo;need to know why they should learn.&rdquo; Another is that adults are &ldquo;task-oriented rather than information-oriented.&rdquo;</p>
<p>There's a twist worth knowing. Researchers at the University of Wisconsin point to earlier classroom studies where students who weren't confident in their science class got more interested, and raised their grades, after writing in their own words about how the material connected to their lives. In their own studies, being told by someone else why a lesson mattered hurt interest and performance for people who lacked confidence, while working out the reason for themselves helped. Their paper's title sums it up: teach it, don't preach it.</p></section>
<section aria-labelledby="at-h"><h2 id="at-h">{ic("clock")} The 20-minute lecture and the six-hour problem</h2>
<p>Plenty of people drift off in a twenty-minute lecture, then spend six hours straight on a problem they care about. Same brain, same day. Often the difference is whether they know what the effort is for.</p>
<p>That raises a fair question about attention, including ADHD: how much of what looks like not paying attention is a reasonable response to lessons that never say why they matter? It isn't the whole story. The CDC describes ADHD as &ldquo;a neurodevelopmental disorder that develops during childhood and often lasts into adulthood,&rdquo; and says it can often be managed with the right treatment. If you wonder whether you have it, the CDC's first step is to talk with a health care provider.</p>
<p>Either way, a lesson that starts with its purpose is easier for anyone to stay with. Zoning out in a backwards lesson says something about the lesson, not only about you.</p></section>
<section aria-labelledby="hu-h"><h2 id="hu-h">{ic("yes")} How to use it</h2>
<h3>Learning something yourself</h3>{checklist(ON_YOUR_OWN)}
<h3>Teaching kids</h3>{checklist(TEACHING_KIDS)}
<h3>Teaching at work</h3>{checklist(TEACHING_AT_WORK)}</section>
<section aria-labelledby="nd-h"><h2 id="nd-h">{ic("sliders")} If your mind works differently</h2>
<p>If you're neurodivergent, or you grew up hearing that you just weren't trying, this may sound familiar. A lesson that never says what it's for is harder for everyone to follow, and harder still for some minds. That's a design problem in the lesson, not a flaw in your character.</p>
<p>You're allowed to ask why. In a class, at work, at an appointment: &ldquo;What is this for?&rdquo; and &ldquo;What does done look like?&rdquo; are fair questions, and good teachers are glad to answer them.</p>{help_tiles}</section>
<section aria-labelledby="src-h"><h2 id="src-h">Sources</h2><ul class="src">{src}</ul><p class="checked">Checked {CHECKED}.</p></section>
"""
    URLS.append(page(PATH, "Learn the why first: purpose before steps | Earth Rules",
                     "Why people learn better when they know what something is for first, what that may mean for attention "
                     "and ADHD, and how to use it when you learn, teach kids or train people at work.",
                     "EARTH RULES · BRAIN", "Learn the why first.",
                     "Know what it's for before you learn the steps. The purpose is what makes the rest stick.",
                     body))
