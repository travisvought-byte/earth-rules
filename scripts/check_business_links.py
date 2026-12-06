"""Checks the state business-filing office links in _build/business_states.json.
For each state it tries the listed addresses in order and reports the HTTP status and final address of each.
Run by .github/workflows/business-links.yml. It only reads; it changes nothing.
A 403 or a bot check means the office's site refused an automated request: that is not proof the page is gone,
so a person checks those by hand. Exit code is 1 when a state has no address that answered 2xx."""
import json, sys, urllib.request, urllib.error, ssl, time

UA = "EarthRulesLinkCheck/1.0 (+https://earthrules.org/business/)"
data = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "_build/business_states.json"))
ctx = ssl.create_default_context()
bad = []
for code, (name, office, urls) in data.items():
    results = []
    for u in urls:
        req = urllib.request.Request(u, headers={"User-Agent": UA, "Accept": "text/html"})
        try:
            with urllib.request.urlopen(req, timeout=25, context=ctx) as r:
                results.append((u, r.status, r.geturl()))
        except urllib.error.HTTPError as e:
            results.append((u, e.code, ""))
        except Exception as e:  # DNS, TLS, timeout
            results.append((u, "ERR " + type(e).__name__ + ": " + str(e)[:80], ""))
        time.sleep(0.5)
    ok = [x for x in results if isinstance(x[1], int) and 200 <= x[1] < 300]
    for u, s, f in results:
        print(f"{code}\t{s}\t{u}\t{f if f and f != u else ''}")
    if not ok:
        bad.append(code)
print("NO 2xx:", " ".join(bad) or "none")
sys.exit(1 if bad else 0)
