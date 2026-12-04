"""Phone calls: what a phone is for, a short history, how a call works, and fill-in-the-blank call scripts.
A topic in the Skills region, linked from Tardy School. The framing is the owner's (Travis Vought, December 3, 2026):
a phone connects two people across distance; we went from landlines to cell phones and now take it for granted; all you
do is pick it up, say "Hi, this is [name]" and what you're calling about; it's natural conversation, same as in person;
some people freeze without a script, so here is one. Every history fact has a source below it, read on CHECKED.
Imported by build.py."""

PATH = "phone-calls.html"
TITLE = "Phone calls"
HINT = "What to say, with scripts"
ICON = "phone"
CHECKED = "December 3, 2026"

SOURCES = [
    ("https://www.loc.gov/collections/alexander-graham-bell-papers/articles-and-essays/collection-highlights/",
     "Library of Congress: Alexander Graham Bell Papers, collection highlights"),
    ("https://www.aarp.org/politics-society/history/info-2018/first-cell-phone-call.html",
     "AARP: The first cell phone call"),
    ("https://stacks.cdc.gov/view/cdc/174608",
     "CDC National Center for Health Statistics: Wireless substitution, July to December 2024 (June 2025)"),
    ("https://www.fcc.gov/trs", "FCC: Telecommunications Relay Service"),
]

# The short history: (icon, when, what happened). Each line rests on a source above.
HISTORY = [
    ("phone", "1876", "Alexander Graham Bell gets the telephone to work. His notebook for March 10 records the first "
     "words: &ldquo;Mr. Watson, come here, I want to see you.&rdquo;"),
    ("map_pin", "1915", "The first phone line across the country opens. Bell calls Watson with nearly the same words. This time "
     "Watson answers that it would take him a week to get there. Two people, a continent apart, talking like they were "
     "in the same room."),
    ("housing", "The landline years", "For most of the 1900s a phone was wired to the wall at home. One number for the "
     "whole house, and you answered without knowing who was calling."),
    ("device", "1973", "Martin Cooper, an engineer at Motorola, makes the first call on a handheld cell phone while "
     "walking down Sixth Avenue in New York. He calls a rival engineer at Bell Labs to tell him it works. Cell service for the public starts in 1983, with a 16-ounce phone that "
     "cost $3,500 to $4,000."),
    ("text_msg", "Today", "In late 2024, about 79 out of 100 American adults lived in a home with no landline at all, only "
     "cell phones. Most of us carry one everywhere, and it does so much else that a plain call can start to feel strange."),
]


def B(words):
    """A blank to fill in. Screen readers hear "fill in:" before the words."""
    return f'<span class="blank"><span class="sr">fill in: </span>{words}</span>'


# Call scripts: (icon, title, lines you say, tip under them).
SCRIPTS = [
    ("chat_q", "Any call", [
        f"Hi, this is {B('your name')}.",
        f"I'm calling about {B('what you need')}.",
        "Thanks for your help. Bye.",
    ], "Those three lines cover almost every call. Everything in between is just talking."),
    ("medical", "Make a doctor's appointment", [
        f"Hi, this is {B('your name')}. I'd like to make an appointment.",
        f"It's for {B('a checkup, or what is wrong')}.",
        f"I'm a {B('new or current')} patient.",
        "What days do you have open?",
        f"So that's {B('day')} at {B('time')}. Thank you.",
    ], "Have your date of birth, insurance card and calendar in front of you. Offices usually ask for them."),
    ("store", "Ask a business or office a question", [
        f"Hi, I have a quick question. {B('Are you open Saturday?')}",
        "Who would know? Can you transfer me?",
        "Great, thank you. Bye.",
    ], "Use the middle line only if the person who answers doesn't know."),
    ("speaker", "Leave a voicemail", [
        f"Hi, this is {B('your name')}, calling about {B('the reason')}.",
        f"Please call me back at {B('your number')}.",
        f"Again, that's {B('your number')}. Thanks. Bye.",
    ], "Say your number slowly, and say it twice. That's the part people miss."),
    ("phone", "Answer a call", [
        f"Hello, this is {B('your name')}.",
        f"Can I call you back in {B('ten minutes')}?",
    ], "Plain &ldquo;Hello?&rdquo; works too. Use the second line if it's a bad time. Don't know the number? It's fine to "
       "let it go to voicemail. People who need you will leave a message."),
    ("clock", "When you get stuck", [
        "Sorry, can you say that again?",
        "Can you spell that for me?",
        "Let me write that down.",
        "I'm not sure yet. Can I call you back?",
    ], "Any of these buys you time. Nobody minds."),
]

STEPS = [
    "Dial the number and let it ring. Someone answers with &ldquo;Hello?&rdquo; or the name of the place.",
    f'Say who you are. <span class="sayit">&ldquo;Hi, this is {B("your name")}.&rdquo;</span>',
    f'Say what you&rsquo;re calling about. <span class="sayit">&ldquo;I&rsquo;m calling about {B("the reason")}.&rdquo;</span>',
    "Talk it through. They ask, you answer. You ask, they answer. Same as in person.",
    f'Before you hang up, say the important part back. <span class="sayit">&ldquo;So that&rsquo;s {B("Tuesday at 2")}. Thanks, bye.&rdquo;</span>',
]

FREEZE_TIPS = [
    ("document", "Write down what you'll say before you dial: your name, why you're calling, and your questions."),
    ("printer", "Print this page and fill in the blanks. Keep it in front of you. The person on the other end can't see it."),
    ("calendar", "Keep a pen ready for dates, times, names and numbers."),
    ("peer_support", "Say it out loud once first, or practice with a friend."),
    ("clock", "Call from somewhere quiet, when you have a few minutes."),
]


def page_icons():
    return {PATH: ICON}


def build(page, ic, ext, checklist, tiles, URLS):
    def history():
        return '<ul class="check timeline">' + "".join(
            f'<li>{ic(i)}<span><strong>{w}.</strong> {t}</span></li>' for i, w, t in HISTORY) + "</ul>"

    def scripts():
        cards = []
        for i, title, lines, tip in SCRIPTS:
            said = "".join(f'<li>&ldquo;{x}&rdquo;</li>' for x in lines)
            cards.append(f'<li class="script"><h3>{ic(i)}<span>{title}</span></h3>'
                         f'<ul class="lines" aria-label="What to say">{said}</ul><p class="tip">{tip}</p></li>')
        return '<ul class="scripts">' + "".join(cards) + "</ul>"

    help_tiles = tiles([
        ("{P}tardy-school/index.html", "school", "Tardy School", "Practical lessons, no judgment", ""),
        ("{P}basics.html#phone", "dollar", "Help with the phone bill", "Lifeline", ""),
        ("{P}scams.html", "siren", "Scam calls", "How they work, how to report", ""),
    ]).replace("</ul>", "") + (
        '<li><a class="tile tile-blue" href="https://mobilitytalk.org/deaf-hard-of-hearing.html" target="_blank" rel="noopener">'
        f'<span class="pic">{ic("sensory")}</span><span class="tl">Deaf or hard of hearing</span>'
        '<span class="th">Mobility Talk</span><span class="sr"> (opens in a new tab)</span></a></li></ul>')

    src = "".join(f"<li>{ext(u, t)}</li>" for u, t in SOURCES)
    body = f"""<section class="tensec rg-skills" aria-labelledby="q-h"><h2 id="q-h">In 10 seconds</h2>
<p><strong>What it is:</strong> A phone call is a conversation with someone who isn't in the room. It connects two people across any distance.</p>
<p><strong>What to do:</strong> Pick it up, say &ldquo;Hi, this is&rdquo; and your name, then say what you're calling about. That's it.</p></section>
<section aria-labelledby="pf-h"><h2 id="pf-h">{ic("globe")} What a phone is for</h2>
<p>The phone was built for one job: letting two people talk when they can't be in the same place. Across town, across the country, across the world.</p>
<p>We went from one phone on the kitchen wall to a cell phone in every pocket, and now most of us take it for granted. We text, we scroll, and an actual call can feel like a big deal. It isn't. It's natural conversation, just like in person. It just goes through a phone.</p></section>
<section aria-labelledby="hi-h"><h2 id="hi-h">{ic("clock")} A short history</h2>{history()}
<p>The job hasn't changed since 1876. One person talks, the other listens, across any distance.</p></section>
<section aria-labelledby="hw-h"><h2 id="hw-h">{ic("yes")} How a call works</h2><ol class="steps">{"".join(f"<li>{s}</li>" for s in STEPS)}</ol></section>
<section aria-labelledby="fz-h"><h2 id="fz-h">{ic("comfort")} If you freeze up</h2>
<p>Some people freeze up when they don't have a script in front of them. That's normal, and plenty of people feel it. So here's a script in case you need it. Fill in the blanks and read it off the page.</p>{checklist(FREEZE_TIPS)}</section>
<section aria-labelledby="sc-h"><h2 id="sc-h">{ic("document")} Call scripts</h2><p class="lead2">Fill in the blanks. Read it word for word if you want to.</p>{scripts()}</section>
<section aria-labelledby="sf-h"><h2 id="sf-h">{ic("shield")} Calls you don't have to trust</h2>
<p>If someone calls you and asks for a code, a password, a gift card, or your bank or Social Security number, hang up. Then call the number on the company's own card, bill or website. A real business won't mind. More on the <a href="{{P}}scams.html">scams page</a>.</p></section>
<section aria-labelledby="hp-h"><h2 id="hp-h">{ic("peer_support")} If calls are hard for you</h2>
<p>According to the FCC, relay services let people who are deaf, hard of hearing, deafblind or have a speech disability make phone calls, in every state, at no cost to them.</p>{help_tiles}</section>
<section aria-labelledby="src-h"><h2 id="src-h">Sources</h2><ul class="src">{src}</ul><p class="checked">Checked {CHECKED}.</p></section>
"""
    URLS.append(page(PATH, "Phone calls: what to say, with call scripts | Earth Rules",
                     "What a phone is for, a short history from Bell to the cell phone, how a call works, and simple "
                     "fill-in-the-blank scripts for appointments, questions, voicemail and answering.",
                     "EARTH RULES · SKILLS AND FUN", "Phone calls.",
                     "Pick it up, say who you are, say what you're calling about. Same as talking in person, just through a phone.",
                     body))
