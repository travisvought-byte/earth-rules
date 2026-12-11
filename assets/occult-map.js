// Map and filters for occult/map.html. The list works without this script; the map adds pins for places with a
// geocoded street address (scripts/geocode_occult.py). Filters show and hide list items and pins together.
(function () {
  var pins = [];
  try { pins = JSON.parse(document.getElementById('oc-pins').textContent); } catch (e) {}
  var items = Array.prototype.slice.call(document.querySelectorAll('ul.places > li.pl'));
  var fs = document.getElementById('f-state'), fp = document.getElementById('f-prac'), fk = document.getElementById('f-kind');
  var count = document.getElementById('oc-count');
  var map = null, layer = null, markers = {};
  function fit(d) {
    return (!fs.value || d.state === fs.value) && (!fp.value || d.practice === fp.value) && (!fk.value || d.kind === fk.value);
  }
  function draw() {
    var n = 0;
    items.forEach(function (li) { var ok = fit(li.dataset); li.hidden = !ok; if (ok) n++; });
    count.textContent = n + (n === 1 ? ' place' : ' places') + (n ? '' : '. Try another filter.');
    if (!map) return;
    layer.clearLayers();
    var shown = [];
    pins.forEach(function (p) {
      if (fit({ state: p.s, practice: p.p, kind: p.k })) { layer.addLayer(markers[p.id]); shown.push([p.lat, p.lon]); }
    });
    if (shown.length) map.fitBounds(shown, { padding: [30, 30], maxZoom: 12 });
  }
  [fs, fp, fk].forEach(function (s) { s.addEventListener('change', draw); });
  function start() {
    var el = document.getElementById('oc-map');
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
