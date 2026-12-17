"""Keeps the cards current without anyone's computer.

  fetch DIR          Download the text of publications the cards need (new editions, new directives, data/wanted_pubs.json)
                     into DIR, the checked-out "army-sources" branch. Keeps the text only if the publication's own pages
                     allow public release. Run by pubs.yml.
  todo DIR           Print the work waiting, as JSON. The cloud task that writes cards starts here.
  check DIR FILE     Check the working copy against origin/main before pushing. FILE is updates/change.json.
  publish DIR        Check each claude/* branch that has updates/change.json. Put good ones on main's working copy, record
                     refused ones in DIR/refused.json. Run by publish-cards.yml, always with main's copy of this file.

Only card lines and new subject lines are ever taken from a branch. Everything else in it is ignored.
Rules for whoever writes the cards: scripts/CARD_RULES.md
"""
import datetime as dt
import html
import json
import re
import subprocess
import sys
import tempfile
import time
import urllib.parse
import urllib.request
from pathlib import Path

import watch_pubs as wp

ROOT = wp.ROOT
CONTENT = "data/content.js"
CHANGE = "updates/change.json"
LIMITS = {"add": 60, "update": 150, "remove": 40}
CORE_REMOVE_LIMIT = 15

# ---------- may this publication be used? ----------
RESTRICTED = re.compile(
    r"distribution (?:is )?(?:authorized|limited) to|distribution statement:? [b-f]\b|contractors only|government agencies only|"
    r"further dissemination only|destruction notice|destroy by any method|not releasable|noforn|"
    r"export control|controlled by:|\(cui\)|cui category", re.I)
BANNER = re.compile(
    r"^\s*(?:CUI|FOUO|FOR OFFICIAL USE ONLY|CONTROLLED UNCLASSIFIED INFORMATION|SECRET|CONFIDENTIAL)\s*$", re.M)
PUBLIC = re.compile(r"approved for public release", re.I)
REGULATION = re.compile(r"Distribution\.\s+(?:Distribution of )?This (?:regulation|publication|pamphlet) is avail", re.I)
NEVER = re.compile(r"SMCT|STP 21-1(?![\d-])|ATP 3-50\.20|FOR OFFICIAL USE ONLY", re.I)


def release_status(kind, text):
    """'public', 'restricted' or 'unknown', from the publication's own first pages. Unknown is treated as not allowed."""
    pages = text.split("\f")
    first, head = "\f".join(pages[:4]), " ".join("\f".join(pages[:12]).split())
    if BANNER.search(first) or RESTRICTED.search(" ".join(first.split())):
        return "restricted"
    if PUBLIC.search(head):
        return "public"
    if kind in ("AR", "DA PAM") and REGULATION.search(head):
        return "public"
    if kind == "AD" and len(head) > 1500 and re.search(r"Army Directive 20\d\d-\d\d", head):
        return "public"  # directives carry a marking only when they are restricted
    return "unknown"


# ---------- fetch ----------
class LoginWall(Exception):
    """The site sends anyone who isn't signed in to the Army's login page, so the file is not public."""


class StayOnSite(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if urllib.parse.urlsplit(newurl).hostname != "armypubs.army.mil":
            raise LoginWall(newurl)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def get(url):
    for wait in (5, 20, 60, 0):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (NCO board study app pub watcher)"})
            return urllib.request.build_opener(StayOnSite).open(req, timeout=180).read()
        except LoginWall:
            raise
        except Exception as e:  # network or site trouble
            print(f"{url}: {e.__class__.__name__}: {e}")
            time.sleep(wait)
    return None


def pdf_text(data):
    with tempfile.TemporaryDirectory() as tmp:
        pdf, txt = Path(tmp) / "p.pdf", Path(tmp) / "p.txt"
        pdf.write_bytes(data)
        subprocess.run(["pdftotext", "-q", "-enc", "UTF-8", str(pdf), str(txt)], timeout=300)
        return txt.read_text(encoding="utf-8", errors="ignore") if txt.exists() else ""  # no text means "unknown"


def pdf_link(details_html, details_url):
    links = [html.unescape(x) for x in re.findall(r"href=['\"]([^'\"]+\.pdf)['\"]", details_html, re.I)]
    links = [x for x in links if re.search(r"/epubs/DR_pubs/", x, re.I)]
    url = urllib.parse.urljoin(details_url, links[0]).replace(" ", "%20") if links else None
    return url if url and url.startswith("https://armypubs.army.mil/") else None


def edition(date):
    y, m, _ = date.split("-")
    return f"{[k for k, v in wp.MON.items() if v == int(m)][0]} {y}"


def load(path, default):
    return json.loads(Path(path).read_text(encoding="utf-8")) if Path(path).exists() else default


def save(path, data):
    Path(path).write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")


def directive_name(number):
    """The site's number for a directive ('ARMY DIR 2026-13' or '2026-13') as the cards write it: 'AD 2026-13'."""
    m = re.search(r"\d{4}-\d+", number)
    return f"AD {m[0]}" if m else f"AD {number}"


def fetch(folder):
    folder = Path(folder)
    index, pubs = load(folder / "index.json", {}), load(wp.OUT, {})
    need = {k: k for k in pubs.get("newer", {})}
    need.update({w["source"]: w["source"] for w in load(ROOT / "data/wanted_pubs.json", {"wanted": []})["wanted"]})
    need.update({k: k for k in index if not k.startswith("AD ")})  # keep what we hold current
    need.update({directive_name(n): n for n in pubs.get("waiting", {})})
    lists, problems = {}, []
    for source, listed_as in need.items():
        kind = source.rsplit(" ", 1)[0]
        page = "ArmyDir" if kind == "AD" else wp.LISTS.get(kind)
        if not page:
            continue
        if page not in lists:
            lists[page] = wp.fetch(page)
        row = lists[page].get(listed_as) or lists[page].get(listed_as.replace("DA PAM", "PAM"))
        if not row or not row[2]:
            print(f"{source}: not on the Army's list")
            continue
        if index.get(source, {}).get("date") == row[0]:
            continue
        entry = {"date": row[0], "edition": edition(row[0]), "title": row[1], "status": "", "file": "", "url": ""}
        details = "https://armypubs.army.mil/ProductMaps/PubForm/" + row[2]
        page_html = get(details)
        if not page_html:
            continue  # site trouble: try again tomorrow
        url = pdf_link(page_html.decode("utf-8", "ignore"), details)
        if "(CUI)" in row[1].upper():
            entry["status"] = "restricted"
        elif not url:
            entry["status"] = "no public file"
        else:
            try:
                data = get(url)
            except LoginWall:
                data = None
                entry.update(status="behind the Army login", url=url)
            if not entry["status"]:
                if not data or data[:5] != b"%PDF-":
                    print(f"{source}: the file did not download")
                    continue
                text = pdf_text(data)
                entry.update(status=release_status(kind, text), url=url)
            if entry["status"] == "public":
                entry["file"] = re.sub(r"[^A-Za-z0-9.-]+", "_", source) + ".txt"
                (folder / entry["file"]).write_text(text, encoding="utf-8", newline="\n")
        if entry["status"] != "public":
            problems.append(f"{source} ({entry['edition']}): {entry['status']}. The app will not use it.")
            old = index.get(source, {}).get("file")
            if old and (folder / old).exists():
                (folder / old).unlink()
        index[source] = entry
        print(f"{source}: {entry['edition']}, {entry['status']}")
    save(folder / "index.json", index)
    return problems


# ---------- cards ----------
def parse(text):
    """(cards by id in order, subjects by id, everything else). Each card and subject is one line of plain JSON."""
    cards, subjects, rest, part = {}, {}, [], None
    for line in text.replace("\r\n", "\n").split("\n"):
        s = line.strip()
        if s in ("pubs: [", "cards: ["):
            part = s[:4]
        elif s in ("],", "]"):
            part = None
        elif part:
            if s:
                o = json.loads(s.rstrip(","))
                into = cards if part == "card" else subjects
                if o["id"] in into:
                    raise ValueError(f"{o['id']} appears twice")
                into[o["id"]] = o
            continue
        rest.append(line)
    if len(cards) < 500 or len(subjects) < 20:
        raise ValueError("data/content.js could not be read in full")
    return cards, subjects, rest


def build(cards, subjects, rest):
    def rows(d):
        return ",\n".join("    " + json.dumps(o, ensure_ascii=False, separators=(",", ":")) for o in d.values())
    out = []
    for line in rest:
        out.append(line)
        if line.strip() == "pubs: [":
            out.append(rows(subjects))
        elif line.strip() == "cards: [":
            out.append(rows(cards))
    return "\n".join(out)


WORDS = ("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen "
         "eighteen nineteen").split()
TENS = {"twenty": 20, "thirty": 30, "forty": 40, "fifty": 50, "sixty": 60, "seventy": 70, "eighty": 80, "ninety": 90}


def flat(s):
    """Letters and digits only, so line breaks, hyphenation and curly quotes in a PDF don't matter."""
    return re.sub(r"[^a-z0-9]+", "", s.lower())


def numbers(s):
    """Numbers in the text, digits or words. 'three 24-hour days, ninety-five' -> {'3', '24', '90', '5', '95'}"""
    s = re.sub(r"(?<=\d),(?=\d{3})", "", s.lower())
    found = set(re.findall(r"\d+(?:\.\d+)?", s))
    for w in re.findall(r"[a-z]+(?:-[a-z]+)?", s):
        a, _, b = w.partition("-")
        for part in (a, b):
            if part in WORDS:
                found.add(str(WORDS.index(part)))
            elif part in TENS:
                found.add(str(TENS[part]))
        if a in TENS and b in WORDS[1:10]:
            found.add(str(TENS[a] + WORDS.index(b)))
    return found


TEXT = ("id", "pub", "topic", "q", "a", "ref", "why", "oral", "deep", "sample", "twin", "rank", "changed", "label")
LISTS = ("choices", "points", "asks")
FLAGS = ("core", "flashOnly", "kp1", "top", "adv")


def card_problems(c, subjects, old):
    if not all(isinstance(c.get(k), str) and c[k].strip() for k in ("id", "pub", "topic", "q", "a", "ref")):
        return ["needs id, pub, topic, q, a and ref"]
    for k in LISTS:
        if k in c and (not isinstance(c[k], list) or not all(isinstance(x, str) and x.strip() for x in c[k])):
            return [f"{k} should be a list of text"]
    follow = c.get("follow", [])
    if not isinstance(follow, list) or not all(
            isinstance(f, dict) and all(isinstance(f.get(k), str) and f[k].strip() for k in ("q", "a", "ref")) for f in follow):
        return ["each follow-up needs q, a and ref"]
    bad = [f"unknown field {k}" for k in c if k not in {*TEXT, *LISTS, *FLAGS, "answer", "follow"} and not (old and k in old)]
    if not old and not re.fullmatch(r"[a-z0-9][a-z0-9.-]{2,40}", c["id"]):
        bad.append("the id should be short: lowercase letters, digits and dashes")
    if c["pub"] not in subjects:
        bad.append(f"subject {c['pub']} does not exist")
    if "choices" in c:
        n = len(c["choices"])
        if n != 4 and not (old and len(old.get("choices", [])) == n):
            bad.append("needs four choices")
        if len({x.strip().lower() for x in c["choices"]}) != n:
            bad.append("two choices are the same")
        if type(c.get("answer")) is not int or not 0 <= c["answer"] < n:
            return bad + ["answer does not point at a choice"]
    elif not c.get("flashOnly") and not (old and "choices" not in old):
        bad.append("needs choices, or flashOnly: true")
    blob = json.dumps(c, ensure_ascii=False)
    if NEVER.search(blob):
        bad.append("mentions a restricted publication")
    if re.search(r"<[a-z/!]|https?://|javascript:", blob, re.I):
        bad.append("contains a link or web code")
    return bad


def source_problems(c, note, src, held, text, old):
    """Does the cleared publication really say what the card says?"""
    bad, quotes = [], note.get("quotes")
    if not isinstance(quotes, list) or not quotes or not all(isinstance(q, str) for q in quotes):
        return ["needs the passages it comes from, word for word"]
    for q in quotes:
        if len(flat(q)) < 20:
            bad.append(f"the passage is too short: {q[:60]}")
        elif flat(q) not in text:
            bad.append(f"this passage is not in {src}: {q[:90]}")
    answer = " ".join([c["a"], *c.get("points", []), c["choices"][c["answer"]] if "choices" in c else ""])
    extra = numbers(answer) - numbers(" ".join(quotes)) - {"0", "1"}
    other_sources = {f"{k} {num}" for k, num, _, _ in wp.CITE.findall(c["ref"])} - {src}
    same_answer = old and all(c.get(k) == old.get(k) for k in ("q", "a", "points", "choices", "answer"))
    if extra and not (other_sources and same_answer):  # an untouched answer may rest on the card's other publication
        bad.append(f"the answer has {', '.join(sorted(extra))}, which the passages do not")
    if src.startswith("AD "):
        if src[3:] not in c["ref"]:
            bad.append(f"ref should cite {src}")
    else:
        if f"{src} ({held['edition']}" not in re.sub(r"\(\d{1,2} ", "(", c["ref"]):
            bad.append(f"ref should cite {src} ({held['edition']}) and the paragraph")
        now = tuple(int(x) for x in held["date"].split("-")[:2])
        if any(f"{k} {n}" == src and (int(y), wp.MON.get(m, 0)) < now for k, n, m, y in wp.CITE.findall(json.dumps(c, ensure_ascii=False))):
            bad.append(f"part of the card still cites the old {src}")
    if not re.search(r"\b(?:paras?|pp?|tables?|fig|figures?|chap|chapter|app|appendix|section|encl)\b\.? ?[\dA-Z]", c["ref"], re.I):
        bad.append("ref needs a paragraph or page")
    return bad


def check(base, new, change, sources, code, live=None):
    """Compare two versions of data/content.js. Returns (problems, what changes)."""
    (bc, bs, _), (nc, ns, _) = base, new
    on_main = live[0] if live else bc
    ops = {"add": [i for i in nc if i not in bc], "remove": [i for i in bc if i not in nc],
           "update": [i for i in nc if i in bc and nc[i] != bc[i]], "subjects": [i for i in ns if i not in bs]}
    bad = []
    if any(ns.get(i) != bs[i] for i in bs):
        bad.append("an existing subject line was changed or removed")
    cats = {s["cat"] for s in bs.values()}
    for i in ops["subjects"]:
        s = ns[i]
        if set(s) != {"id", "code", "title", "cat"} or s["cat"] not in cats or "<" in json.dumps(s) or NEVER.search(json.dumps(s)):
            bad.append(f"new subject {i}: needs id, code, title and one of the existing cat names")
    for k, most in LIMITS.items():
        if len(ops[k]) > most:
            bad.append(f"{len(ops[k])} cards to {k}; the most in one go is {most}. Split the work.")
    if sum(1 for i in ops["remove"] if bc[i].get("core")) > CORE_REMOVE_LIMIT:
        bad.append(f"more than {CORE_REMOVE_LIMIT} Board Core cards to remove")
    for i in ops["remove"] + ops["update"]:
        if on_main.get(i) != bc[i]:
            bad.append(f"{i}: changed on the live app since this was written. Start again from the current main.")
    bad += [f"{i}: that id is already used on the live app" for i in ops["add"] if i in on_main]

    touched = {i: k for k in ("add", "update", "remove") for i in ops[k]}
    notes, texts = {}, {}
    for n in change.get("changes", []):
        if n.get("id") in notes:
            bad.append(f"{n.get('id')}: listed twice in {CHANGE}")
        notes[n.get("id")] = n
    bad += [f"{i}: in {CHANGE} but the card did not change" for i in notes if i not in touched]
    questions = {flat(c["q"]): i for i, c in nc.items() if i not in touched}
    for i, action in touched.items():
        n = notes.get(i)
        if not n:
            bad.append(f"{i}: changed but not listed in {CHANGE}")
            continue
        src = str(n.get("source", ""))
        held = sources["index"].get(src, {})
        if held.get("status") != "public":
            bad.append(f"{i}: {src or 'no source'} is not a publication cleared for use")
            continue
        if n.get("action") != action:
            bad.append(f"{i}: listed as {n.get('action')} but it is an {action}")
        if len(str(n.get("why", ""))) < 15:
            bad.append(f"{i}: say why in {CHANGE}")
        if action == "remove":
            if f'"{i}"' in code or any(i in (c.get("twin"), *(f.get("from") for f in c.get("follow", []))) for c in nc.values()):
                bad.append(f"{i}: a lesson or another card uses it, so update it instead of removing it")
            continue
        c, old = nc[i], bc.get(i)
        wrong = card_problems(c, ns, old)
        if not wrong:
            if src not in texts:
                texts[src] = flat(sources["text"](held["file"]))
            wrong = source_problems(c, n, src, held, texts[src], old)
            if not old or c["q"] != old["q"]:
                if flat(c["q"]) in questions:
                    wrong.append(f"same question as {questions[flat(c['q'])]}")
                questions[flat(c["q"])] = i
        bad += [f"{i}: {p}" for p in wrong]
    for r in change.get("reviewed", []):
        if sources["index"].get(r.get("source"), {}).get("status") != "public" or len(str(r.get("why", ""))) < 15:
            bad.append(f"reviewed {r.get('source')}: needs a cleared source and the reason no card changes")
    for s in change.get("skipped", []):
        if s.get("id") not in nc or s.get("id") in touched or s.get("source") not in sources["index"] or len(str(s.get("why", ""))) < 15:
            bad.append(f"skipped {s.get('id')}: needs a card that did not change, its source, and why")
    if not touched and not change.get("reviewed") and not change.get("skipped"):
        bad.append("nothing changed")
    return bad, ops


def sources_in(folder):
    folder = Path(folder)
    return {"index": load(folder / "index.json", {}), "text": lambda f: (folder / Path(f).name).read_text(encoding="utf-8")}


def code_text():
    return "\n".join(p.read_text(encoding="utf-8") for p in sorted((ROOT / "js").glob("*.js")))


def card_log():
    return {"entries": [], "reviewed": {}, "skipped": {}, **load(ROOT / "data/card_log.json", {})}


# ---------- todo ----------
def todo(folder):
    cards = parse((ROOT / CONTENT).read_text(encoding="utf-8"))[0]
    index, pubs, log = load(Path(folder) / "index.json", {}), load(wp.OUT, {}), card_log()
    handled = {*log["reviewed"], *(e["source"] for e in log["entries"])}
    jobs, blocked, cites = [], [], {}
    for i, c in cards.items():
        for k, num, mon, yr in wp.CITE.findall(json.dumps(c, ensure_ascii=False)):
            cites.setdefault(f"{k} {num}", {}).setdefault(i, []).append((int(yr), wp.MON.get(mon, 0)))

    def put(job, source, **more):
        held = index.get(source, {})
        (jobs if held.get("status") == "public" else blocked).append(
            {"job": job, "source": source, "edition": held.get("edition", ""), "file": held.get("file", ""),
             "status": held.get("status", "not downloaded yet"), **more})
    for src, v in pubs.get("newer", {}).items():
        now = tuple(int(x) for x in v["date"].split("-")[:2])
        skip = log["skipped"].get(f"{src} ({edition(v['date'])})", {})
        old = [i for i, e in cites.get(src, {}).items() if min(e) < now and i not in skip]
        if old:
            put("new edition", src, cards_on_old_edition=old)
    for n, v in pubs.get("waiting", {}).items():
        if directive_name(n) not in handled:
            put("new directive", directive_name(n), title=v["title"])
    for w in load(ROOT / "data/wanted_pubs.json", {"wanted": []})["wanted"]:
        have = len(cites.get(w["source"], {}))
        if have < w["cards"] and w["source"] not in log["reviewed"]:
            put("new cards", w["source"], topic=w["topic"], cards_now=have, cards_wanted=w["cards"])
    return {"jobs": jobs, "blocked": blocked, "refused_last_time": load(Path(folder) / "refused.json", {})}


# ---------- publish ----------
def git(*args, check=True):
    r = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
    if check and r.returncode:
        raise RuntimeError(f"git {args[0]}: {r.stderr.strip()}")
    return r.stdout if r.returncode == 0 else None


def put_live(live, new, ops, change, index):
    """Apply the changes to main's working copy and update the counts, version, offline cache and log."""
    cards, subjects, rest = live
    for i in ops["subjects"]:
        subjects[i] = new[1][i]
    for i in ops["update"]:
        cards[i] = new[0][i]
    for i in ops["remove"]:
        del cards[i]
    order = list(cards.items())
    for i in ops["add"]:  # next to the other cards of its subject
        c = new[0][i]
        at = max((n for n, (_, o) in enumerate(order) if o["pub"] == c["pub"]), default=len(order) - 1) + 1
        order.insert(at, (i, c))
    cards = dict(order)
    text, today = build(cards, subjects, rest), dt.date.today().isoformat()
    version = re.search(r'"version": ?"(\d+)\.(\d+)\.(\d+)"', text)
    number = version[0].split('"')[3]
    if ops["add"] or ops["update"] or ops["remove"]:
        number = f"{version[1]}.{version[2]}.{int(version[3]) + 1}"
        text = text.replace(version[0], f'"version": "{number}"', 1)
        text = re.sub(r'("updated": ?)"[\d-]+"', rf'\g<1>"{today}"', text, count=1)
        text = re.sub(r'("cards": ?)\d+', rf"\g<1>{len(cards)}", text, count=1)
        text = re.sub(r"content: \d+ cards across \d+ subjects", f"content: {len(cards)} cards across {len(subjects)} subjects", text, count=1)
        (ROOT / CONTENT).write_text(text, encoding="utf-8", newline="\n")
        sw = (ROOT / "sw.js").read_text(encoding="utf-8")
        sw = re.sub(r'(var CACHE = "ncoboard-v)(\d+)"', lambda m: f'{m[1]}{int(m[2]) + 1}"', sw, count=1)
        (ROOT / "sw.js").write_text(sw, encoding="utf-8", newline="\n")
    log, by_source = card_log(), {}
    for n in change.get("changes", []):
        e = by_source.setdefault(n["source"], {"date": today, "version": number, "source": n["source"], "added": [], "updated": [], "removed": []})
        e[{"add": "added", "update": "updated", "remove": "removed"}[n["action"]]].append({"id": n["id"], "why": n["why"]})
    log["entries"] += by_source.values()
    for r in change.get("reviewed", []):
        log["reviewed"][r["source"]] = {"date": today, "why": r["why"]}
    for s in change.get("skipped", []):  # not offered again until the next edition, so they can't hold up other work
        log["skipped"].setdefault(f"{s['source']} ({index[s['source']]['edition']})", {})[s["id"]] = s["why"]
    save(ROOT / "data/card_log.json", log)
    pubs, cited = load(wp.OUT, {}), wp.cited_editions()
    for k, v in list(pubs.get("newer", {}).items()):  # clear the app's notice once no card cites the old edition
        if cited.get(k, (9999, 0)) >= tuple(int(x) for x in v["date"].split("-")[:2]):
            del pubs["newer"][k]
    for k in list(pubs.get("waiting", {})):
        if directive_name(k) in {*by_source, *log["reviewed"]}:
            del pubs["waiting"][k]
    save(wp.OUT, pubs)
    return number


def publish(folder):
    refused, sources, code, done = load(Path(folder) / "refused.json", {}), sources_in(folder), code_text(), []
    for line in git("for-each-ref", "--sort=committerdate", "--format=%(refname:short) %(objectname)", "refs/remotes/origin/claude/").splitlines():
        branch, sha = line.split()
        raw = git("show", f"{sha}:{CHANGE}", check=False)
        if raw is None or refused.get(branch, {}).get("sha") == sha:
            continue
        live, ops = parse((ROOT / CONTENT).read_text(encoding="utf-8")), {}
        try:
            change = json.loads(raw)
            base = parse(git("show", f"{git('merge-base', 'HEAD', sha).strip()}:{CONTENT}"))
            new = parse(git("show", f"{sha}:{CONTENT}"))
            bad, ops = check(base, new, change, sources, code, live)
        except Exception as e:  # anything unreadable is refused, never published
            bad = [f"could not be read: {e.__class__.__name__}: {e}"]
        if bad:
            refused[branch] = {"sha": sha, "date": dt.date.today().isoformat(), "problems": bad[:80]}
            print(f"{branch}: refused, {len(bad)} problems")
            print("\n".join("  " + b for b in bad[:80]))
            continue
        number = put_live(live, new, ops, change, sources["index"])
        refused.pop(branch, None)
        done.append(branch)
        print(f"{branch}: version {number}, " + ", ".join(f"{len(ops[k])} to {k}" for k in LIMITS))
    save(Path(folder) / "refused.json", refused)
    return done


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    cmd, folder = sys.argv[1], sys.argv[2]
    if cmd == "fetch":
        problems = fetch(folder)
        if problems and len(sys.argv) > 3:
            Path(sys.argv[3]).write_text(
                "The daily check could not use these publications:\n\n" + "\n".join("- " + p for p in problems) +
                "\n\nCards that cite an older edition stay as they are, with a notice in the app.\n", encoding="utf-8")
    elif cmd == "todo":
        print(json.dumps(todo(folder), indent=1, ensure_ascii=False))
    elif cmd == "check":
        base = parse(git("show", f"{git('merge-base', 'origin/main', 'HEAD').strip()}:{CONTENT}"))
        new = parse((ROOT / CONTENT).read_text(encoding="utf-8"))
        bad, ops = check(base, new, load(sys.argv[3], {}), sources_in(folder), code_text())
        print("\n".join(bad) if bad else "All checks passed: " + ", ".join(f"{len(ops[k])} to {k}" for k in LIMITS))
        sys.exit(1 if bad else 0)
    elif cmd == "publish":
        Path(sys.argv[3]).write_text("".join(b + "\n" for b in publish(folder)), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
