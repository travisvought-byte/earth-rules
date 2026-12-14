"""Refresh _build/sister_pages.json: which sister guides have a page for each Earth Rules country.

Each country page (places/<slug>.html) links straight to the sister guide's page for that country. A link is only
written when the page exists on that guide's main branch, so this reads each guide's file list from a local clone:

    python3 scripts/sister_pages.py /home/claude      # the folder holding the clones

Run it after adding a country or when a sister guide adds country pages, then rebuild. Where a guide names a country
differently, ALIASES maps Earth Rules' slug to theirs. Nothing is guessed: a slug that isn't in the file list gets no link.
"""
import datetime
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "_build", "sister_pages.json")

# key: (clone folder, folder in the repo, file name pattern, public URL pattern)
SITES = {
    "veterans": ("vhg-veteran-resident-guide", "world", "{}.html", "https://guide.vethomeguard.org/world/{}.html"),
    "disability": ("mobility", "countries", "{}.html", "https://mobilitytalk.org/countries/{}.html"),
    "moms": ("ohiomom", "countries", "{}.html", "https://www.yogamomtalk.com/countries/{}.html"),
    "indigenous": ("Native", "world", "{}.html", "https://ninas-map.com/world/{}.html"),
    "cannabis": ("ohio-cannabis-directory", "national", "world-{}.html", "https://the-reefer.com/national/world-{}.html"),
}
# Earth Rules slug -> the guide's own slug, only where they differ (read from each repo's file list).
ALIASES = {
    "indigenous": {"new-zealand": "aotearoa-new-zealand"},
    "moms": {"georgia": "georgia-country", "cote-d-ivoire": "cote-divoire"},
    "disability": {"czechia": "czech-republic"},
}


def files(repo, folder):
    subprocess.run(["git", "-C", repo, "fetch", "-q", "origin", "main"], check=True)
    sha = subprocess.run(["git", "-C", repo, "rev-parse", "--short", "origin/main"], check=True,
                         capture_output=True, text=True).stdout.strip()
    out = subprocess.run(["git", "-C", repo, "ls-tree", "--name-only", "origin/main", folder + "/"], check=True,
                         capture_output=True, text=True).stdout.split()
    return sha, {os.path.basename(p) for p in out}


def main(base):
    countries = sorted(f[:-5] for f in os.listdir(os.path.join(ROOT, "_build", "countries")) if f.endswith(".json"))
    data = {"about": "Written by scripts/sister_pages.py from each sister guide's file list on origin/main. "
                     "Each entry maps an Earth Rules country slug to the public URL of that guide's page for it.",
            "checked": datetime.date.today().isoformat(), "commits": {}, "pages": {}}
    for key, (repo, folder, pattern, url) in SITES.items():
        sha, have = files(os.path.join(base, repo), folder)
        data["commits"][key] = f"{repo}@{sha}"
        found = {}
        for slug in countries:
            theirs = ALIASES.get(key, {}).get(slug, slug)
            if pattern.format(theirs) in have:
                found[slug] = url.format(theirs)
        data["pages"][key] = found
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")
    for key, found in data["pages"].items():
        print(f"{key}: {len(found)} of {len(countries)} countries")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(ROOT))
