// Travis's field comments (owner direction, December 7, 2026): short, plain notes on what usually happens, what to
// check and what nobody says, named for the collector's "field comment" on an intelligence report. Off until the
// reader turns them on with the switch under the page title. Like the rest of this site it saves nothing in the
// browser, so the switch starts off on every page. Nothing is read or sent. Loaded by assets/nav.js; pages without
// comments are left untouched.
//
// To add a comment: add an entry to COMMENTS with the page file name ("index.html" for the home page), a title,
// the text, and an official source for any factual claim, then set CHECKED to the day you read the sources.
(function () {
  'use strict';
  if (window.fieldCommentsLoaded) return;
  window.fieldCommentsLoaded = true;

  var LABEL = "Travis's field comments", ONE = "Field comment:", KEY = "er-field-comments", CHECKED = "2026-12-07";
  var HOSTS = /^(www\.)?(earthrules\.org|localhost|127\.0\.0\.1|[\w-]+\.github\.io)$/;
  var COMMENTS = [
    {"page": "scams.html", "title": "Every scam runs the same play", "text": "Strip away the story and almost every scam asks for the same three things: act now, keep it quiet, and pay in a way you can't take back, like gift cards, wire transfers or crypto. When you see all three, you already have your answer. Hang up, then call the person or the company back on a number you looked up yourself, not the one they gave you.", "sources": [["FTC: scammers use fake emergencies", "https://consumer.ftc.gov/articles/scammers-use-fake-emergencies-steal-your-money"], ["FTC: report fraud", "https://reportfraud.ftc.gov/"]]},
    {"page": "ai-fakes.html", "title": "Verify through a second channel you control", "text": "A cloned voice or a convincing video only has to win one conversation. So don't let it be one conversation. If a call or message from someone you love asks for money or secrets, end it and reach them another way: their known number, another family member, a question only they could answer. Agree on a family code word now, while nothing is wrong.", "sources": [["FTC: fighting back against harmful voice cloning", "https://consumer.ftc.gov/consumer-alerts/2024/04/fighting-back-against-harmful-voice-cloning"]]},
    {"page": "manipulation.html", "title": "Notice when someone is working you for information", "text": "People who collect information for a living rarely ask straight out. They flatter you, act like they already know, say something slightly wrong so you'll correct it, or share a little so you'll share back. Once you can name the move, it loses its pull. A fair test: would you have told a stranger this if they had simply asked?", "sources": []},
    {"page": "critical-thinking.html", "title": "Grade the source and the claim separately", "text": "Intelligence analysts rate two things on their own: how reliable the source has been in the past, and how believable this particular piece of information is. A trusted friend can pass along something false, and a stranger can be right. Ask both questions every time: who is this, and does anything else back this up?", "sources": [["Columbus State Community College library: lateral reading", "https://library.cscc.edu/research-process/lateralreading"]]},
    {"page": "identity-theft.html", "title": "Freeze your credit before anyone needs it", "text": "A credit freeze stops new accounts from being opened in your name, it's free at all three credit bureaus, and it doesn't hurt your score. Most people wait until after something goes wrong. Do it now, keep the PINs or logins somewhere safe, and lift it for a day when you actually apply for something.", "sources": [["FTC: credit freezes and fraud alerts", "https://consumer.ftc.gov/articles/credit-freezes-and-fraud-alerts"]]},
    {"page": "dating-red-flags.html", "title": "Check the profile like you would check a stranger at the door", "text": "Before you get attached, look the person up. Search their photos to see whether they show up under other names, and notice whether they always have a reason they can't video chat or meet. Anyone you have not met in person who asks for money, even once and for a good reason, is the red flag.", "sources": [["FTC: what to know about romance scams", "https://consumer.ftc.gov/articles/what-know-about-romance-scams"]]},
    {"page": "passwords-privacy.html", "title": "Look at your accounts the way someone trying to get in would", "text": "Your pet's name, your high school and your mother's maiden name are often sitting on your public profile, and they're also the answers to security questions. Use a password manager, turn on multi-factor sign-in for email and banking first, and give security questions made-up answers that you store with your passwords.", "sources": [["CISA: four things you can do to keep yourself cyber safe", "https://www.cisa.gov/news-events/news/4-things-you-can-do-keep-yourself-cyber-safe"]]}
  ];

  if (!HOSTS.test(location.hostname)) return;
  var here = location.pathname.replace(/^\//, '');
  if (/\.github\.io$/.test(location.hostname)) here = here.replace(/^[^\/]+\//, ''); // project preview: drop the repo name
  if (here === '' || /\/$/.test(here)) here += 'index.html';
  var mine = COMMENTS.filter(function (c) { return here === c.page; });
  if (!mine.length) return;
  var h1 = document.querySelector('main h1') || document.querySelector('h1');
  if (!h1) return;

  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text) e.textContent = text;
    return e;
  }
  var css = '.fc-bar{margin:12px 0 4px}' +
    '.fc-toggle{display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:8px 16px;background:#fff;color:#1b2a4a;border:2px solid #1b2a4a;border-radius:999px;font:700 16px/1.2 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;cursor:pointer}' +
    '.fc-toggle:hover{background:#eef2f8}.fc-toggle:focus-visible{outline:3px solid #b3261e;outline-offset:3px}' +
    'header .fc-toggle:focus-visible{outline-color:#fff}.fc-note a:focus-visible{outline:3px solid #1b2a4a;outline-offset:2px}' +
    '.fc-state{font-size:13px;padding:2px 8px;border-radius:999px;background:#e8e8e8;color:#1a1a1a;text-transform:uppercase;letter-spacing:.05em}' +
    '.fc-toggle[aria-pressed=true] .fc-state{background:#1b2a4a;color:#fff}' +
    '.fc-note{margin:14px 0;padding:12px 16px;background:#fff;color:#1a1a1a;border:2px solid #1b2a4a;border-left:10px solid #1b2a4a;border-radius:8px;font-size:16px;line-height:1.55;text-align:left}' +
    '.fc-note[hidden]{display:none}.fc-note p{margin:.35em 0;color:#1a1a1a;max-width:none}' +
    '.fc-note .fc-k{font-weight:700;color:#b3261e;text-transform:uppercase;letter-spacing:.06em;font-size:13px}' +
    '.fc-note .fc-t{font-weight:700;font-size:18px;color:#1b2a4a}.fc-note .fc-src{font-size:14px;color:#4a4a4a}.fc-note .fc-src a{color:#1b4f9c}' +
    '.fc-sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}' +
    '@media print{.fc-bar{display:none}}@media (forced-colors:active){.fc-note,.fc-toggle{border-color:CanvasText}}';
  var style = el('style');
  style.textContent = css;
  document.head.appendChild(style);

  var bar = el('p', 'fc-bar'), btn = el('button', 'fc-toggle'), live = el('span', 'fc-sr');
  btn.type = 'button';
  btn.setAttribute('aria-pressed', 'false');
  btn.appendChild(el('span', '', LABEL));
  var state = el('span', 'fc-state', 'Off');
  state.setAttribute('aria-hidden', 'true');
  btn.appendChild(state);
  live.setAttribute('role', 'status');
  bar.appendChild(btn);
  bar.appendChild(live);

  var notes = mine.map(function (c, i) {
    var box = el('div', 'fc-note'), id = 'fc-t-' + i;
    box.setAttribute('role', 'note');
    box.setAttribute('aria-labelledby', id);
    box.hidden = true;
    box.appendChild(el('p', 'fc-k', ONE));
    var t = el('p', 'fc-t', c.title);
    t.id = id;
    box.appendChild(t);
    box.appendChild(el('p', '', c.text));
    if (c.sources && c.sources.length) {
      var src = el('p', 'fc-src', 'Sources: ');
      c.sources.forEach(function (s, j) {
        if (j) src.appendChild(document.createTextNode(' · '));
        var a = el('a', '', s[0]);
        a.href = s[1];
        a.rel = 'noopener';
        src.appendChild(a);
      });
      src.appendChild(document.createTextNode('. Checked ' + CHECKED + '.'));
      box.appendChild(src);
    }
    return box;
  });

  // The switch goes under the title (after its lede paragraph, if one follows), the comments right after it.
  // When the title sits in a picture row (.hero), go after the row, not inside it, so the switch doesn't squeeze the title.
  var top = h1.parentElement && h1.parentElement.classList.contains('hero') ? h1.parentElement : h1;
  var anchor = top.nextElementSibling && top.nextElementSibling.tagName === 'P' ? top.nextElementSibling : top;
  anchor.insertAdjacentElement('afterend', bar);
  var after = bar;
  notes.forEach(function (n) { after.insertAdjacentElement('afterend', n); after = n; });

  function saved() { return false; } // this site keeps nothing in the browser: the switch starts off on every page
  function show(on, say) {
    btn.setAttribute('aria-pressed', on ? 'true' : 'false');
    state.textContent = on ? 'On' : 'Off';
    notes.forEach(function (n) { n.hidden = !on; });
    if (say) live.textContent = on ? LABEL + ' on: ' + notes.length + ' on this page.' : LABEL + ' off.';
  }
  show(saved(), false);
  btn.addEventListener('click', function () {
    var on = btn.getAttribute('aria-pressed') !== 'true';
    show(on, true);
  });
}());
