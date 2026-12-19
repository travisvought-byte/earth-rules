/* Earth Rules: search and "Your state". Both work on this device only: the search reads assets/search.json and
   the state you pick is kept in this browser (localStorage). Nothing typed or picked is sent anywhere. */
(function () {
  var me = document.currentScript, base = me && me.src ? new URL("./", me.src) : new URL("/assets/", location.href);
  var root = new URL("../", base);

  /* ---------- search ---------- */
  // A few everyday words that the pages call something else.
  var SAME = {
    dmv: "license registration bmv", bmv: "license registration", ticket: "police stopped traffic", w2: "w-2 taxes",
    "w-2": "taxes", "1099": "taxes self-employed", irs: "taxes", evicted: "eviction tenants", eviction: "tenants renter",
    landlord: "tenants renter", rent: "tenants renting", apartment: "tenants renting", job: "work", boss: "workers work",
    fired: "workers unemployment", doctor: "checkups health", insurance: "coverage insurance", medicaid: "coverage",
    baby: "pregnancy birth parenting", pregnant: "pregnancy", funeral: "dies death", died: "dies death", death: "dies",
    divorce: "breakups divorce", cops: "police", arrested: "police", court: "jury rights", scam: "scams fraud",
    hacked: "passwords identity", credit: "credit score", debt: "credit money", budget: "money", "18": "turning 18",
    vote: "voting", register: "voting registration", lonely: "friends", sad: "mental health grief", move: "moving",
    address: "moving address", food: "basics food", bills: "basics bills"
  };
  function words(s) { return (s || "").toLowerCase().replace(/[^a-z0-9\- ]+/g, " ").split(/\s+/).filter(function (w) { return w.length > 1 || /\d/.test(w); }); }
  var STOP = { the: 1, to: 1, my: 1, a: 1, an: 1, of: 1, "in": 1, for: 1, how: 1, do: 1, what: 1, is: 1, and: 1, on: 1, me: 1, get: 1, can: 1, it: 1, with: 1 };

  document.querySelectorAll("form[data-find]").forEach(function (form) {
    var input = form.querySelector("input"), out = form.querySelector(".findres"), note = form.querySelector(".findn");
    var index = null, loading = null, timer = null;
    form.hidden = false;
    function load() {
      if (index || loading) return loading;
      loading = fetch(new URL("search.json", base)).then(function (r) { return r.json(); }).then(function (rows) {
        index = rows.map(function (r) { return { p: r[0], t: r[1], d: r[2], tl: r[1].toLowerCase(), dl: r[2].toLowerCase(), hl: r[3].toLowerCase(), bl: " " + (r[4] || "") + " " }; });
      }).catch(function () { note.textContent = "Search couldn't load. Try the map of every topic below."; });
      return loading;
    }
    // Each word scores by where it appears: title, then headings, then the description, then anywhere on the page.
    // A page needs most of the words; one matching all of them ranks higher. Pages for one state or country rank
    // below the general page on the same subject.
    function score(row, terms) {
      var total = 0, hit = 0;
      for (var i = 0; i < terms.length; i++) {
        var alts = terms[i], best = 0;
        for (var j = 0; j < alts.length; j++) {
          var w = alts[j], s = 0, wb = new RegExp("(^|[^a-z0-9])" + w.replace(/[-]/g, "\\-"));
          if (wb.test(row.tl)) s = 10; else if (row.tl.indexOf(w) >= 0) s = 6;
          if (wb.test(row.hl)) s = Math.max(s, 4);
          if (wb.test(row.dl)) s = Math.max(s, 3);
          if (!s && row.bl.indexOf(" " + w) >= 0) s = 1.5;
          if (j > 0) s = s * 0.6;
          if (s > best) best = s;
        }
        if (best) hit++;
        total += best;
      }
      if (!hit || hit < Math.ceil(terms.length * 0.6)) return 0;
      if (hit === terms.length) total *= 1.5;
      if (/^(genealogy\/states|pets\/states|help-groups\/|places\/|states\/|regions\/)/.test(row.p)) total *= 0.5;
      return total + (row.p.indexOf("/") < 0 ? 1 : 0);
    }
    function run() {
      var q = input.value.trim();
      out.innerHTML = "";
      if (q.length < 2) { note.textContent = ""; return; }
      load().then(function () {
        if (!index) return;
        var terms = words(q).filter(function (w) { return !STOP[w]; }).map(function (w) {
          var alts = [w]; if (w.length > 4 && /s$/.test(w)) alts.push(w.slice(0, -1));
          if (SAME[w]) alts = alts.concat(SAME[w].split(" ")); return alts;
        });
        if (!terms.length) { note.textContent = ""; return; }
        var hits = index.map(function (r) { return [score(r, terms), r]; }).filter(function (x) { return x[0] > 0; })
          .sort(function (a, b) { return b[0] - a[0]; }).slice(0, 8);
        note.textContent = hits.length ? hits.length + (hits.length === 8 ? " best matches" : (hits.length === 1 ? " page found" : " pages found")) + " for \u201c" + q + "\u201d."
          : "Nothing matched \u201c" + q + "\u201d. Try a shorter or different word, or browse every topic below.";
        hits.forEach(function (x) {
          var r = x[1], li = document.createElement("li"), a = document.createElement("a"), b = document.createElement("b"), s = document.createElement("span");
          a.href = new URL(r.p, root).href; b.textContent = r.t; s.textContent = r.d;
          a.appendChild(b); a.appendChild(s); li.appendChild(a); out.appendChild(li);
        });
      });
    }
    input.addEventListener("focus", load);
    input.addEventListener("input", function () { clearTimeout(timer); timer = setTimeout(run, 180); });
    input.addEventListener("keydown", function (e) {
      if (e.key === "Enter") { e.preventDefault(); clearTimeout(timer); run(); }
      if (e.key === "Escape") { input.value = ""; run(); }
    });
  });

  /* ---------- your state ---------- */
  var KEY = "earthrules-state";
  var LINKS = [
    ["vet", "Veterans and military families", "Veteran Resource Guide"],
    ["dis", "Disability and mobility help", "Mobility Talk"],
    ["mom", "Help for moms and families", "Yoga Mom Talk"],
    ["nat", "Native Nations, clinics and community", "Nina's Map"],
    ["can", "Cannabis laws", "The Reefer"],
    ["bin", "Bingo games and senior centers", "Find Bingo"]
  ];
  document.querySelectorAll("[data-states]").forEach(function (box) {
    var sec = box.closest("section"), data = JSON.parse(sec.querySelector(".stdata").textContent);
    var sel = box.querySelector("select"), out = box.querySelector(".stout");
    box.hidden = false;
    function li(href, text, small, external) {
      var l = document.createElement("li"), a = document.createElement("a");
      a.href = href; a.textContent = text;
      if (external) { a.target = "_blank"; a.rel = "noopener"; var sr = document.createElement("span"); sr.className = "sr"; sr.textContent = " (opens in a new tab)"; a.appendChild(sr); }
      l.appendChild(a);
      if (small) { var s = document.createElement("span"); s.className = "stsmall"; s.textContent = " " + small; l.appendChild(s); }
      return l;
    }
    function show(code) {
      out.innerHTML = "";
      var st = data[code]; if (!st) return;
      var h = document.createElement("h3"); h.textContent = st.n; out.appendChild(h);
      var ours = document.createElement("ul"); ours.className = "stlist";
      if (code === "OH") ours.appendChild(li(new URL("states/ohio.html", root).href, "Ohio rules: license, registration, state tax, voting", "Earth Rules"));
      ours.appendChild(li(new URL("help-groups/" + st.s + ".html", root).href, "Help groups: AA, NA, Al-Anon, NAMI, gambling help", "Earth Rules"));
      if (st.b) ours.appendChild(li(st.b, "Start a business: the state's own guide", "official state site", true));
      ours.appendChild(li(new URL("genealogy/states/" + st.s + ".html", root).href, "Family records: birth, death, census, archives", "Earth Rules"));
      ours.appendChild(li(new URL("pets/states/" + st.s + ".html", root).href, "Animal shelters, rescues and pet food help", "Earth Rules"));
      out.appendChild(ours);
      var more = LINKS.filter(function (k) { return st[k[0]]; });
      if (more.length) {
        var h2 = document.createElement("h3"); h2.textContent = "More free guides for " + st.n; out.appendChild(h2);
        var ul = document.createElement("ul"); ul.className = "stlist";
        more.forEach(function (k) { ul.appendChild(li(st[k[0]], k[1], k[2], true)); });
        out.appendChild(ul);
      }
    }
    var saved = ""; try { saved = localStorage.getItem(KEY) || ""; } catch (e) {}
    if (saved && data[saved]) { sel.value = saved; show(saved); }
    sel.addEventListener("change", function () {
      try { if (sel.value) localStorage.setItem(KEY, sel.value); else localStorage.removeItem(KEY); } catch (e) {}
      show(sel.value);
    });
  });
})();
