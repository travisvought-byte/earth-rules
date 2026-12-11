// Map and filters for the state pages of the pet guide (pets/states/*.html). The list works without this script; the
// map adds pins for groups with a geocoded street address (scripts/mine_pets.py). Filters show and hide list items and
// pins together.
(function () {
  var pins = [];
  try { pins = JSON.parse(document.getElementById('pt-pins').textContent); } catch (e) {}
  var items = Array.prototype.slice.call(document.querySelectorAll('ul.places > li.pl'));
  var fk = document.getElementById('f-kind'), fq = document.getElementById('f-q');
  var count = document.getElementById('pt-count');
  if (!fk || !count) return;
  var map = null, layer = null, markers = {}, byId = {};
  items.forEach(function (li) { byId[li.id] = li; });
  function fit(kind, text) {
    var q = (fq.value || '').trim().toLowerCase();
    return (!fk.value || kind === fk.value) && (!q || text.indexOf(q) !== -1);
  }
  function draw() {
    var n = 0;
    items.forEach(function (li) { var ok = fit(li.dataset.kind, li.dataset.text); li.hidden = !ok; if (ok) n++; });
    count.textContent = n.toLocaleString() + (n === 1 ? ' group' : ' groups') + (n ? '' : '. Try another filter.');
    if (!map) return;
    layer.clearLayers();
    var shown = [];
    pins.forEach(function (p) {
      var li = byId[p.id];
      if (li && !li.hidden) { layer.addLayer(markers[p.id]); shown.push([p.lat, p.lon]); }
    });
    if (shown.length) map.fitBounds(shown, { padding: [30, 30], maxZoom: 12 });
  }
  var t = null;
  fk.addEventListener('change', draw);
  fq.addEventListener('input', function () { clearTimeout(t); t = setTimeout(draw, 200); });
  function start() {
    var el = document.getElementById('pt-map');
    if (!window.L || !pins.length) { el.hidden = true; return draw(); }
    map = L.map(el, { scrollWheelZoom: false }).setView([39.5, -88], 4);
    L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
      maxZoom: 18, attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
    }).addTo(map);
    layer = L.markerClusterGroup ? L.markerClusterGroup() : L.layerGroup();
    layer.addTo(map);
    pins.forEach(function (p) {
      var a = document.createElement('a'); a.href = '#' + p.id; a.textContent = p.n;
      var d = document.createElement('div'); d.appendChild(a); d.appendChild(document.createElement('br'));
      d.appendChild(document.createTextNode(p.a));
      markers[p.id] = L.marker([p.lat, p.lon], { title: p.n, alt: p.n }).bindPopup(d);
    });
    draw();
  }
  if (document.readyState === 'complete') start(); else window.addEventListener('load', start);
})();
