(function () {
  var form = document.getElementById("kq-form");
  var dataEl = document.getElementById("kq-data");
  if (!form || !dataEl) return;
  var data = JSON.parse(dataEl.textContent);
  var out = document.getElementById("kq-results");
  form.addEventListener("submit", function (ev) {
    ev.preventDefault();
    var s = { k: 0, b: 0 }, n = { k: 0, b: 0 };
    new FormData(form).forEach(function (v, key) {
      var kind = data.q[key];
      if (kind) { s[kind] += Number(v); n[kind]++; }
    });
    out.hidden = false;
    if (!n.k && !n.b) {
      out.querySelector(".kq-scores").textContent = "";
      out.querySelector(".kq-title").textContent = "No answers yet";
      out.querySelector(".kq-desc").textContent = "Pick an answer for at least a few questions, then try again.";
      out.focus();
      return;
    }
    var pk = n.k ? Math.round((s.k / (n.k * 3)) * 100) : 0;
    var pb = n.b ? Math.round((s.b / (n.b * 3)) * 100) : 0;
    var key = pk >= 40 && pb >= 40 ? "both" : pk >= 40 ? "karen" : pb >= 40 ? "boomer" : "normal";
    var r = data.r[key];
    var tmp = document.createElement("div");
    out.querySelector(".kq-scores").textContent = "Karen score: " + pk + "%. Boomer score: " + pb + "%.";
    tmp.innerHTML = r.t; out.querySelector(".kq-title").textContent = tmp.textContent;
    tmp.innerHTML = r.d; out.querySelector(".kq-desc").textContent = tmp.textContent;
    out.focus();
  });
  var share = out.querySelector(".kq-share");
  if (share) share.addEventListener("click", function () {
    var msg = out.querySelector(".kq-shared");
    var info = { title: "The Karen Test", text: "Am I a Karen or a Boomer? Take it and tell me your score.", url: location.href.split("#")[0] };
    if (navigator.share) { navigator.share(info).catch(function () {}); return; }
    if (navigator.clipboard) {
      navigator.clipboard.writeText(info.text + " " + info.url).then(function () { msg.textContent = "Link copied."; },
        function () { msg.textContent = "Copy this link: " + info.url; });
    } else { msg.textContent = "Copy this link: " + info.url; }
  });
})();
