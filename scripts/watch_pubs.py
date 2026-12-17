"""Checks armypubs.army.mil for newer editions of the publications the cards cite, and for new Army Directives.

Writes data/pubs.json, which the app reads to show a "newer edition" notice on the affected subject, and which card_bot.py
reads to know what needs new text. The notice clears itself once no card cites the old edition. It never changes a card.

Run by .github/workflows/pubs.yml. By hand: python scripts/watch_pubs.py
"""
import datetime as dt
import html
import json
import re
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "pubs.json"
BASE = "https://armypubs.army.mil/ProductMaps/PubForm/{}.aspx"
LISTS = {"AR": "AR", "ADP": "ADP", "ATP": "ATP", "FM": "FM", "TC": "TC", "STP": "STP", "DA PAM": "Pam"}
MON = {m: i for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}
CITE = re.compile(r"\b(AR|ADP|ATP|FM|TC|STP|DA PAM) (\d[\d.\-]*\d)(?:-SMCT)? \((?:\d{1,2} )?([A-Z][a-z]{2}) (\d{4})")
TOPICS = re.compile(
    r"GROOM|APPEARANCE|UNIFORM|INSIGNIA|TATTOO|FITNESS|BODY COMPOSITION|PROMOTION|NONCOMMISSIONED|\bNCO|SHARP|SEXUAL|"
    r"HARASS|EQUAL OPPORTUNITY|COMMAND POLICY|LEADER DEVELOPMENT|TRAINING|SUBSTANCE|ALCOHOL|DRUG|MILITARY JUSTICE|"
    r"EVALUATION|AWARD|RELIGIOUS|COUNSEL|EMERGENCY RELIEF|COMMUNITY SERVICE|EXTREMIS|FRATERNIZ|HAZING|BULLY", re.I)
NOT_RELEVANT = re.compile(r"CANINE|ARMY CIVILIAN|CIVILIAN EMPLOYEE|DISABILITY EVALUATION", re.I)


def fetch(page):
    """The list page's rows as {number: (date, title, details page)}. The site drops connections now and then, so try five times."""
    for wait in (5, 20, 60, 120, 0):
        try:
            req = urllib.request.Request(BASE.format(page), headers={"User-Agent": "Mozilla/5.0 (NCO board study app pub watcher)"})
            text = urllib.request.urlopen(req, timeout=60).read().decode("utf-8", "ignore")
            rows = {}
            for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", text, re.S):
                c = [" ".join(html.unescape(re.sub(r"<[^>]+>", " ", x)).split()) for x in re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)]
                if len(c) >= 4 and re.match(r"\d\d/\d\d/\d{4}$", c[2]):
                    m, d, y = c[2].split("/")
                    link = re.search(r"Details\.aspx\?PUB_ID=\d+", tr)
                    rows[c[0].replace("-SMCT", "")] = (f"{y}-{m}-{d}", c[3], link[0] if link else "")
            if rows:
                return rows
            problem = "no readable rows (the site's layout may have changed)"
        except Exception as e:  # network or site trouble
            problem = f"{e.__class__.__name__}: {e}"
        print(f"{page}: {problem}")
        if wait:
            time.sleep(wait)
    sys.exit(f"Could not read the {page} list after 5 tries. The app keeps its last good check.")


def cited_editions():
    """{publication: the oldest (year, month) any card still cites}"""
    cited = {}
    for kind, num, mon, year in CITE.findall((ROOT / "data" / "content.js").read_text(encoding="utf-8")):
        if mon in MON:
            key = f"{kind} {num}"
            cited[key] = min(cited.get(key, (9999, 0)), (int(year), MON[mon]))
    return cited


def main():
    cited = cited_editions()
    old = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {}
    newer, missing = {}, []
    for kind, page in LISTS.items():
        wanted = [k for k in cited if k.rsplit(" ", 1)[0] == kind]
        if not wanted:
            continue
        listed = fetch(page)
        for k in wanted:
            row = listed.get(k) or listed.get(k.replace("DA PAM", "PAM"))
            if not row:
                missing.append(k)
            elif tuple(int(x) for x in row[0].split("-")[:2]) > cited[k]:
                newer[k] = {"date": row[0], "cards": "%d-%02d" % cited[k]}
    directives = fetch("ArmyDir")
    seen = old.get("directives")
    fresh = [] if seen is None else [n for n in sorted(directives) if n not in seen]

    waiting = dict(old.get("waiting", {}))
    for n in fresh:
        if TOPICS.search(directives[n][1]) and not NOT_RELEVANT.search(directives[n][1]):
            waiting[n] = {"date": directives[n][0], "title": directives[n][1]}

    data = {"newer": newer, "missing": sorted(missing), "directives": sorted(set(directives) | set(seen or [])), "waiting": waiting}
    if {k: old.get(k) for k in data} != data:
        OUT.write_text(json.dumps({"updated": dt.date.today().isoformat(), **data}, indent=1) + "\n", encoding="utf-8")
    print(f"Checked {len(cited)} publications and {len(directives)} directives.")
    for k, v in sorted(newer.items()):
        print(f"{k}: an edition dated {v['date']} is out (the cards cite {v['cards']}).")
    print("No longer listed:", ", ".join(sorted(missing)) or "none")
    print("New directives waiting:", ", ".join(sorted(waiting)) or "none")


if __name__ == "__main__":
    main()
