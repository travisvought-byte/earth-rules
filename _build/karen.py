"""The Karen Test: Am I a Karen or a Boomer?
A self-check quiz in the Brain region, right after Spot the trick. The idea is the owner's (Travis Vought, December 6, 2026):
let people see what others mean when they call someone a "Karen" (stereotypical me-centered behavior) or a "Boomer"
(failing to update beliefs over time), and ask themselves the introspective questions. The page treats both words as names
for behaviors, not genders or ages. Funny, never mean. Research claims rest on the sources below, read on CHECKED.
Imported by build.py. Scoring runs in assets/karen-quiz.js."""

import json

PATH = "karen-test.html"
TITLE = "The Karen Test"
HINT = "Am I a Karen or a Boomer?"
ICON = "sliders"
CHECKED = "December 6, 2026"

SOURCES = [
    ("https://www.apa.org/pi/aids/resources/education/reasoning",
     "American Psychological Association: Teaching tip sheet on motivated reasoning (Kunda, 1990)"),
    ("https://collaborate.princeton.edu/en/publications/the-bias-blind-spot-perceptions-of-bias-in-self-versus-others/",
     "Princeton University: Pronin, Lin and Ross (2002), &ldquo;The bias blind spot: Perceptions of bias in self versus others&rdquo;"),
]

# (key, kind, question, [answers scored 0 to 3])
QUESTIONS = [
    ("k1", "k", "Your order comes out wrong, and the cashier is clearly new.",
     ["Eat it anyway, or ask nicely for a fix", "Point it out politely", "Ask why they weren't trained better",
      "Ask for the manager, then the manager's manager"]),
    ("b1", "b", "A new study says something you've believed for 20 years is wrong.",
     ["Read it and think it over", "Look for the catch, then read it", "&ldquo;They change their minds every week.&rdquo;",
      "Share a post saying the opposite"]),
    ("k2", "k", "The store won't take your return. You're three days past the window.",
     ["Fair enough, the policy is on the receipt", "Ask once if they can make an exception",
      "Explain at length why the policy shouldn't apply to you", "Leave a one-star review naming the employee"]),
    ("b2", "b", "A coworker half your age shows you a faster way to do your job.",
     ["Try it", "Try it, but grumble a little", "&ldquo;I've done it this way for years.&rdquo;",
      "Tell the boss the kid is cutting corners"]),
    ("k3", "k", "Your neighbor's kids are loud in their own yard on a Saturday afternoon.",
     ["Kids are kids", "Close the window", "Go over and ask them to keep it down", "Call the HOA, the city or the police"]),
    ("b3", "b", "Someone points out that a word you use is now considered rude.",
     ["Thank them and drop it", "Ask why", "&ldquo;Everybody's too sensitive now.&rdquo;",
      "Use it more, to make a point"]),
    ("k4", "k", "A restaurant says the wait is 40 minutes.",
     ["Wait, or go somewhere else", "Ask if the bar is open", "Mention that you're a regular",
      "Ask why the people who came in after you got seated first"]),
    ("b4", "b", "You find out something you told people for years wasn't true.",
     ["Tell them you were wrong", "Quietly stop saying it", "Decide it was basically true anyway",
      "Keep saying it, because changing your story looks weak"]),
    ("k5", "k", "Someone parks a little too close to your car.",
     ["Squeeze in and go", "Sigh, then squeeze in", "Leave a note", "Take a photo and post it to the neighborhood group"]),
    ("b5", "b", "Your kid or a younger friend says you're wrong about how hard it is to buy a house now.",
     ["Ask what they're seeing", "Look up today's numbers", "&ldquo;We worked hard, you can too.&rdquo;",
      "&ldquo;Stop buying coffee and you'd afford one.&rdquo;"]),
    ("k6", "k", "An employee is following a rule you think is dumb.",
     ["Follow it; they didn't write it", "Ask who you can give feedback to", "Argue the rule with them",
      "Make them feel bad until they break it for you"]),
    ("b6", "b", "A tool you use every day gets an update and the buttons move.",
     ["Spend five minutes learning it", "Complain, then learn it", "Get someone else to do it for you from now on",
      "Refuse to use it and tell everyone it's broken"]),
    ("k7", "k", "You're wrong in an argument and you realize it halfway through.",
     ["Say so", "Change the subject", "Keep going, but quieter", "Get louder"]),
    ("b7", "b", "How often do you change your mind about something important?",
     ["A few times a year", "Once in a while", "Can't remember the last time", "I don't need to; I was right the first time"]),
    ("k8", "k", "Something goes wrong at a party you're hosting.",
     ["Laugh it off", "Fix it and move on", "Figure out whose fault it was", "Bring it up for the next five years"]),
    ("b8", "b", "&ldquo;Back in my day&rdquo; comes out of your mouth&hellip;",
     ["Never, or only as a joke", "Sometimes, with a fair point attached", "Most weeks",
      "It's how I start most sentences"]),
]

RESULTS = {
    "normal": ("Certified Normal Person",
               "You let things go, you change your mind when the facts change, and you assume other people are doing their best. Keep doing that."),
    "karen": ("Manager Summoner",
              "Your beliefs update fine, but when things don't go your way, the world becomes a customer service problem. "
              "Try this: before you complain, ask whether the person in front of you can actually fix it, and whether it matters next week."),
    "boomer": ("Running on 1987 Firmware",
               "You're easy to get along with, but your beliefs haven't had an update in a while. "
               "Try this: pick one thing you've believed for a long time and look up what the newest evidence says. Being wrong once is how you stop being wrong for good."),
    "both": ("Full Karen-Boomer Hybrid",
             "It's all about you, and nothing's changed since you made up your mind. The good news: you took the quiz, and that's more than most. "
             "Read the &ldquo;Why we all do this&rdquo; section below, then pick one habit from each list and try it this week."),
}

KAREN_HABITS = [
    ("clock", "Wait ten seconds before you complain. Ask: will this matter tomorrow?"),
    ("peer_support", "Assume the person in front of you didn't make the rule and is having a long day."),
    ("chat_q", "Ask for what you need instead of who to blame."),
    ("yes", "When you're wrong, say &ldquo;I was wrong.&rdquo; It costs less than you think."),
]
BOOMER_HABITS = [
    ("search", "Once a month, look up something you're sure of and see what the newest evidence says."),
    ("chat_q", "When a younger person disagrees, ask what they're seeing before you answer."),
    ("reuse", "Try the new way once before you decide it's worse."),
    ("document", "Keep a short list of things you've changed your mind about. If it's empty, that's the signal."),
]


def page_icons():
    return {PATH: ICON}


def build(page, ic, ext, checklist, tiles, URLS):
    qs = []
    for n, (key, kind, q, opts) in enumerate(QUESTIONS, 1):
        icon = "megaphone" if kind == "k" else "clock"
        radios = "".join(
            f'<label class="bq-opt"><input type="radio" name="{key}" value="{i}"><span>{o}</span></label>'
            for i, o in enumerate(opts))
        qs.append(f'<fieldset class="bq"><legend><span class="pic">{ic(icon)}</span>'
                  f'<span class="bq-n">Question {n} of {len(QUESTIONS)}</span><span class="bq-q">{q}</span></legend>{radios}</fieldset>')
    data = json.dumps({"q": {k: kind for k, kind, _, _ in QUESTIONS},
                       "r": {k: {"t": t, "d": d} for k, (t, d) in RESULTS.items()}}).replace("</", "<\\/")
    grid = "".join(f'<li><strong>{t}</strong>: {d.split(". ")[0]}.</li>' for t, d in RESULTS.values())
    src = "".join(f"<li>{ext(u, t)}</li>" for u, t in SOURCES)
    body = f"""<section class="tensec rg-brain" aria-labelledby="q-h"><h2 id="q-h">In 10 seconds</h2>
<p><strong>What it is:</strong> A 16-question self-check. You get two scores: how much it's all about you (the Karen score), and how stuck your beliefs are (the Boomer score).</p>
<p><strong>The fine print:</strong> Both words name behaviors, not genders or ages. A 25-year-old guy can score full Boomer. Answer honestly; nobody sees your answers, and nothing is saved.</p></section>
<section aria-labelledby="wm-h"><h2 id="wm-h">{ic("chat_q")} What people mean by these words</h2>
<p><strong>&ldquo;Karen&rdquo;</strong> is internet slang for someone who treats every small problem as an emergency about them: asking for the manager, assuming bad intent, expecting the rules to bend because it's them.</p>
<p><strong>&ldquo;Boomer&rdquo;</strong>, as in &ldquo;OK, Boomer,&rdquo; has drifted from meaning a generation to meaning a mindset: beliefs that stopped updating years ago, and a habit of brushing off anything new.</p>
<p>Either one can be anybody. That's the point of taking the test yourself.</p></section>
<form id="kq-form" class="bqform" novalidate>
{"".join(qs)}
<p><button type="submit" class="bq-go">See my results</button></p></form>
<section id="kq-results" aria-labelledby="kq-rh" aria-live="polite" hidden tabindex="-1"><h2 id="kq-rh">{ic("chart")} Your results</h2>
<p class="kq-scores"></p><h3 class="kq-title"></h3><p class="kq-desc"></p>
<p><button type="button" class="bq-showall kq-share">Share this test</button> <span class="kq-shared" role="status"></span></p></section>
<noscript><p>The test needs JavaScript to add up your score. You can still read the four results and the habits below.</p></noscript>
<section aria-labelledby="fr-h"><h2 id="fr-h">{ic("sliders")} The four results</h2><ul>{grid}</ul></section>
<section aria-labelledby="why-h"><h2 id="why-h">{ic("book")} Why we all do this</h2>
<p>Nobody thinks they're the Karen. That isn't a coincidence.</p>
<p><strong>Motivated reasoning.</strong> Psychologist Ziva Kunda's 1990 review of decades of research showed that what we want to be true shapes how we reason about it. The catch she found: we only get away with it when we can come up with a reason that sounds fair to us, so it rarely feels like bias from the inside.</p>
<p><strong>The bias blind spot.</strong> Researchers at Stanford (Pronin, Lin and Ross, 2002) found that people readily see bias in others' judgment but rate themselves as less biased than average. Spotting it in other people is easy. Spotting it in yourself takes a test like this one.</p>
<p><strong>Stuck beliefs.</strong> Once we've said something out loud for years, changing it feels like losing. So we defend the old belief instead of checking it. For more on how beliefs get locked in, read <a href="{{P}}manipulation.html">Spot the trick</a> and <a href="{{P}}critical-thinking.html">Critical thinking</a>.</p></section>
<section aria-labelledby="hb-h"><h2 id="hb-h">{ic("yes")} Habits that help</h2>
<h3>{ic("megaphone")} Less Karen</h3>{checklist(KAREN_HABITS)}
<h3>{ic("clock")} Less Boomer</h3>{checklist(BOOMER_HABITS)}
<p>For disagreeing without blowing up, see <a href="{{P}}disagree.html">How to disagree</a>. For owning a mistake, see <a href="{{P}}apologize.html">How to apologize</a>.</p></section>
<section aria-labelledby="src-h"><h2 id="src-h">Sources</h2><ul class="src">{src}</ul><p class="checked">Checked {CHECKED}.</p></section>
<script type="application/json" id="kq-data">{data}</script>
<script src="{{P}}assets/karen-quiz.js" defer></script>
"""
    URLS.append(page(PATH, "The Karen Test: Am I a Karen or a Boomer? | Earth Rules",
                     "A free 16-question self-check: how much is it all about you, and how stuck are your beliefs? "
                     "Two scores, four results, and the psychology behind them.",
                     "EARTH RULES · BRAIN", "The Karen Test: Am I a Karen or a Boomer?",
                     "Everyone knows one. Find out if it's you.",
                     body))
