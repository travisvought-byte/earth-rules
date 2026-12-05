// Print buttons on printable checklists and worksheets.
document.addEventListener('click', function (e) {
  var b = e.target.closest && e.target.closest('.printbtn');
  if (b) window.print();
});
// "Read aloud": reads the page out loud. Pages recorded with a natural ElevenLabs voice (assets/audio/, made by
// _build/narrate.py and listed in assets/audio/manifest.json) play that recording, one clip per section; any other page,
// or a clip that won't play, uses the browser's own voice (speechSynthesis). The button stays hidden when neither works.
// Sources, the email sign-up and the footer are skipped.
(function () {
  var btn = document.querySelector('.readaloud');
  if (!btn) return;
  var hasSpeech = 'speechSynthesis' in window && typeof SpeechSynthesisUtterance !== 'undefined';
  var canAudio = typeof window.Audio === 'function' && !!window.fetch;
  if (!hasSpeech && !canAudio) return;
  var synth = hasSpeech ? window.speechSynthesis : null, label = btn.querySelector('span');
  var me = document.currentScript || document.querySelector('script[src$="assets/read.js"]');
  var base = me ? me.src.replace(/assets\/read\.js(\?.*)?$/, '') : '';
  var here = location.href.split('#')[0].split('?')[0];
  var rel = base && here.indexOf(base) === 0 ? here.slice(base.length) : '';
  if (rel === '' || /\/$/.test(rel)) rel += 'index.html';
  else if (!/\.html$/.test(rel)) rel += '.html';
  var manifest = null, audio = null, run = 0;

  function clean(el) {
    var c = el.cloneNode(true);
    c.querySelectorAll('.sr, .cite, svg').forEach(function (n) { n.remove(); });
    return c.textContent.replace(/\s+/g, ' ').trim();
  }
  // The page's text in sections: the title and the line under it, then one section per h2. Each item is
  // {t: text, head: pause after it in ms}; a heading gets a pause so it doesn't run into the text under it.
  var HEAD_PAUSE = {H1: 1000, H2: 1000, H3: 800}, SECTION_PAUSE = 500;
  function collect() {
    var out = [[]], h1 = document.querySelector('h1'), lead = document.querySelector('header p');
    if (h1) out[0].push({ t: clean(h1), head: HEAD_PAUSE.H1 });
    if (lead) out[0].push({ t: clean(lead), head: 0 });
    var main = document.getElementById('main');
    var els = main.querySelectorAll('h2, h3, p, li, caption, th, td');
    els.forEach(function (el) {
      if (el.closest('footer') || el.closest('.email-signup')) return;
      var sec = el.closest('section');
      if (sec && sec.querySelector('#src-h')) return;
      if (el.parentElement.closest('li, p, td, th')) return; // avoid reading nested text twice
      if (el.tagName === 'H2' && out[out.length - 1].length) out.push([]);
      var t = clean(el);
      if (t) out[out.length - 1].push({ t: t, head: HEAD_PAUSE[el.tagName] || 0 });
    });
    return out.filter(function (s) { return s.length; });
  }
  // Sentences to speak one at a time, each with the pause to leave after it.
  function chunks(secs) {
    var parts = [];
    secs.forEach(function (sec) {
      sec.forEach(function (item) {
        var bits = [];
        (item.t.match(/[^.!?]+[.!?]*/g) || [item.t]).forEach(function (s) { s = s.trim(); if (s) bits.push(s); });
        bits.forEach(function (b, i) { parts.push({ t: b, gap: i === bits.length - 1 ? item.head : 0 }); });
      });
      if (parts.length) parts[parts.length - 1].gap = Math.max(parts[parts.length - 1].gap, SECTION_PAUSE);
    });
    return parts;
  }
  function set(on) {
    btn.setAttribute('aria-pressed', on ? 'true' : 'false');
    label.textContent = on ? 'Stop reading' : 'Read aloud';
  }
  var stopWaits = [];
  function stop() {
    run += 1;
    stopWaits.splice(0).forEach(function (f) { f(); });
    if (synth) synth.cancel();
    if (audio) { audio.pause(); audio.removeAttribute('src'); audio.load(); }
    set(false);
  }
  function speakSections(secs, id) {
    if (!synth) { set(false); return; }
    var parts = chunks(secs), i = 0, wait = null;
    if (!parts.length) { set(false); return; }
    // One sentence at a time, so a heading can be followed by a short silence before the text under it.
    var say = function () {
      if (id !== run) return;
      if (i >= parts.length) { set(false); return; }
      var part = parts[i];
      var u = new SpeechSynthesisUtterance(part.t);
      u.lang = document.documentElement.lang || 'en';
      u.rate = 0.95;
      u.onend = function () {
        if (id !== run) return;
        i += 1;
        if (part.gap) { wait = setTimeout(say, part.gap); } else { say(); }
      };
      u.onerror = function () { if (id === run) set(false); };
      speakSections.current = u; // keeps the utterance alive so its end event fires in every browser
      synth.speak(u);
    };
    stopWaits.push(function () { clearTimeout(wait); });
    say();
  }
  function playClips(clips, secs, id) {
    audio = audio || new Audio();
    var i = 0;
    var fallback = function () {
      if (id !== run) return;
      audio.onended = audio.onerror = null;
      // Read the rest with the browser's voice, when the page's sections still line up with the recording.
      speakSections(secs.length === clips.length ? secs.slice(i) : (i ? [] : secs), id);
    };
    var next = function () {
      if (id !== run) return;
      if (i >= clips.length) { set(false); return; }
      audio.src = base + 'assets/audio/' + clips[i] + '.mp3';
      var p = audio.play();
      if (p && p.catch) p.catch(fallback);
    };
    audio.onended = function () {
      i += 1;
      var t = setTimeout(next, SECTION_PAUSE); // a beat between sections, as the browser voice leaves
      stopWaits.push(function () { clearTimeout(t); });
    };
    audio.onerror = fallback;
    next();
  }
  function loadManifest() {
    if (manifest) return Promise.resolve(manifest);
    if (!canAudio) return Promise.resolve({});
    return fetch(base + 'assets/audio/manifest.json').then(function (r) { return r.ok ? r.json() : {}; })
      .catch(function () { return {}; }).then(function (m) { manifest = m || {}; return manifest; });
  }

  btn.hidden = !hasSpeech;
  btn.setAttribute('aria-pressed', 'false');
  if (!hasSpeech) loadManifest().then(function (m) { if (m.pages && m.pages[rel]) btn.hidden = false; });
  btn.addEventListener('click', function () {
    if (btn.getAttribute('aria-pressed') === 'true') { stop(); return; }
    stop();
    var id = run, secs = collect();
    set(true);
    loadManifest().then(function (m) {
      if (id !== run) return;
      var clips = m.pages && m.pages[rel];
      if (clips && clips.length) playClips(clips, secs, id);
      else speakSections(secs, id);
    });
  });
  window.addEventListener('pagehide', stop);
})();
