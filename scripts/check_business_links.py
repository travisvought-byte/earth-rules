"""Checks the links in the start-a-business guide: every state's business-filing office in
_build/business_states.json, and every outside link on the built pages in business/.
Prints the HTTP status and final address of each. Run by .github/workflows/business-links.yml. It only reads.
A 403, 429 or a bot check means the office's site refused an automated request: that is not proof the page is gone,
so it is listed for a person to check, not counted as broken. Exit code is 1 when a link is gone (404, 410, or the
host doesn't exist), so the run shows red."""
import glob, json, re, ssl, sys, time, urllib.error, urllib.request

UA = "EarthRulesLinkCheck/1.0 (+https://earthrules.org/business/)"
ctx = ssl.create_default_context()
urls = {}
for code, (name, office, links) in json.load(open("_build/business_states.json")).items():
    for u in links:
        urls.setdefault(u, f"state {code}")
for path in sorted(glob.glob("business/*.html")):
    for u in re.findall(r'href="(https?://[^"]+)"', open(path).read()):
        if "earthrules.org" not in u:
            urls.setdefault(u.replace("&amp;", "&"), path)

gone, refused = [], []
for u, where in urls.items():
    req = urllib.request.Request(u, headers={"User-Agent": UA, "Accept": "text/html,application/pdf"})
    try:
        with urllib.request.urlopen(req, timeout=25, context=ctx) as r:
            status, final = r.status, r.geturl()
    except urllib.error.HTTPError as e:
        status, final = e.code, ""
    except Exception as e:  # DNS, TLS, timeout
        status, final = "ERR " + type(e).__name__ + ": " + str(e)[:80], ""
    note = final if final and final != u else ""
    print(f"{status}\t{where}\t{u}\t{note}")
    if status in (404, 410) or (isinstance(status, str) and "resolution" in status or "not known" in str(status)):
        gone.append(u)
    elif not (isinstance(status, int) and 200 <= status < 400):
        refused.append(u)
    time.sleep(0.4)
print(f"\n{len(urls)} links. Gone: {len(gone)}. Refused or failed (check by hand): {len(refused)}.")
for u in gone:
    print("GONE", u)
for u in refused:
    print("CHECK", u)
sys.exit(1 if gone else 0)
