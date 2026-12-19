"""Refresh _build/state_pages.json: which sister guides have a page for each U.S. state and DC.

The "Your state" picker on the home page and on Rules by state (states/index.html) lists, for the state a visitor
picks, this site's own state pages and each sister guide's page for that state. A link is only written when the page
exists on that guide's main branch, so this reads each guide's file list from a local clone:

    python3 scripts/state_pages.py /home/user      # the folder holding the clones

Run it when a sister guide adds or renames state pages, then rebuild. Nothing is guessed: a state whose page isn't in
the file list gets no link for that guide.
"""
import datetime
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "_build", "state_pages.json")
STATES = json.load(open(os.path.join(ROOT, "_build", "genealogy_states.json")))["states"]

# key: (clone folder(s), file path pattern in the repo, public URL pattern). {code} is the lower-case postal code,
# {slug} the state's name slug (ohio, new-york).
SITES = {
    "veterans": (["vhg-veteran-resident-guide"], "{code}.html", "https://guide.vethomeguard.org/{code}.html"),
    "disability": (["mobility"], "states/{slug}.html", "https://mobilitytalk.org/states/{slug}.html"),
    "moms": (["ohiomom"], "states/{code}.html", "https://www.yogamomtalk.com/states/{code}.html"),
    "native": (["native", "Native"], "states/{slug}.html", "https://ninas-map.com/states/{slug}.html"),
    "cannabis": (["ohio-cannabis-directory"], "national/{slug}.html", "https://the-reefer.com/national/{slug}.html"),
    "bingo": (["vhg-veteran-resident-guide"], "findbingo-site/{slug}/index.html", "https://www.findbingo.org/{slug}/"),
}
# Ohio's veteran guide is the guide's home page; Find Bingo's Ohio page is served from the Ohio-Bingo mirror
# (its canonical address is https://www.findbingo.org/ohio/).
SPECIAL = {("veterans", "oh"): "https://guide.vethomeguard.org/", ("bingo", "oh"): "https://www.findbingo.org/ohio/"}


def files(repo):
    ref = "origin/main"
    if subprocess.run(["git", "-C", repo, "rev-parse", "-q", "--verify", ref], capture_output=True).returncode:
        ref = "HEAD"
    sha = subprocess.run(["git", "-C", repo, "rev-parse", "--short", ref], check=True,
                         capture_output=True, text=True).stdout.strip()
    out = subprocess.run(["git", "-C", repo, "ls-tree", "-r", "--name-only", ref], check=True,
                         capture_output=True, text=True).stdout.split("\n")
    return sha, set(out)


def main(base):
    data = {"about": "Written by scripts/state_pages.py from each sister guide's file list. Each entry maps a guide "
                     "to the U.S. states (postal code) it has a page for, with that page's public URL.",
            "checked": datetime.date.today().isoformat(), "commits": {}, "pages": {}}
    for key, (repos, pattern, url) in SITES.items():
        repo = next((os.path.join(base, r) for r in repos if os.path.isdir(os.path.join(base, r, ".git"))), None)
        if not repo:
            print(f"{key}: no clone found in {base}; skipped")
            continue
        sha, have = files(repo)
        data["commits"][key] = f"{os.path.basename(repo)}@{sha}"
        found = {}
        for code, st in sorted(STATES.items()):
            c, s = code.lower(), st["slug"]
            if (key, c) in SPECIAL:
                found[code] = SPECIAL[(key, c)]
            elif pattern.format(code=c, slug=s) in have:
                found[code] = url.format(code=c, slug=s)
        data["pages"][key] = found
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=1, ensure_ascii=False)
        f.write("\n")
    for key, found in data["pages"].items():
        print(f"{key}: {len(found)} of {len(STATES)} states")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(ROOT))
