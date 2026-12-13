"""Build the data file for the funding tracker website.

Usage:
    python scripts/build_site.py

Reads the scan files, monthly summaries, watch list, call index and collaborator registry
and writes docs/data.json, which docs/index.html renders. Run it whenever
those files change and commit docs/data.json in the same commit.
"""

import json
import re
import subprocess
from datetime import datetime, timezone
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
FUNDING = REPO_ROOT / "funding"
OUT = REPO_ROOT / "docs" / "data.json"

SCAN_RE = re.compile(r"^\d{4}-\d{2}-\d{2}\.md$")
DATE_RE = re.compile(r"\b(\d{4}-\d{2}-\d{2})\b")
LINK_RE = re.compile(r"\[([^\]]*)\]\(([^)]+)\)")
# Call Notes: a block starts at a heading or a bold title line; its
# "- Eligibility: ..." bullet (plus indented continuation lines) says who can apply.
TITLE_RE = re.compile(r"^(#{2,6}\s+(.*)|\*\*([^*]+)\*\*)")
ELIG_RE = re.compile(r"^- \*{0,2}(?:Eligib[a-z]*|Who can apply)[^:]*:\*{0,2}\s*(.*)", re.I)
MATCH_STOP = {
    "the", "and", "for", "program", "call", "with", "via", "notes", "ideas",
    "fy2026", "fy2027", "fy2028", "2026", "2027", "2028",
}
# Who submits: a PI can apply directly, or the call needs a nomination,
# a limited-submission slot, an institute that submits, or a required partner.
PARTNER_RE = re.compile(
    r"limited.submission|nominat|councilor|per institution|submits? on behalf"
    r"|\bvia\b|institute submission|must partner|must be an? [A-Za-z]+ employee"
    r"|at least one PI must|by invitation only",
    re.I,
)


def git(*args):
    return subprocess.run(
        ["git", *args], cwd=REPO_ROOT, check=True, capture_output=True, text=True
    ).stdout


def split_row(line):
    cells = line.strip().strip("|").split("|")
    return [c.strip() for c in cells]


def tables(text):
    """Yield (heading, header, rows) for every Markdown table in text."""
    lines = text.splitlines()
    heading = ""
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("#"):
            heading = line.lstrip("#").strip()
        if (
            line.startswith("|")
            and i + 1 < len(lines)
            and re.match(r"^\|\s*:?-{3,}", lines[i + 1])
        ):
            header = split_row(line)
            rows = []
            i += 2
            while i < len(lines) and lines[i].startswith("|"):
                cells = split_row(lines[i])
                if len(cells) == len(header):
                    rows.append(dict(zip(header, cells)))
                i += 1
            yield heading, header, rows
            continue
        i += 1


def first_link(cell):
    m = LINK_RE.search(cell)
    return m.group(2) if m else ""


def fit_score(cell):
    m = re.search(r";\s*(\d)\s*$", cell)
    return int(m.group(1)) if m else None


def match_words(s):
    return {w for w in re.findall(r"[a-z0-9]{3,}", s.lower()) if w not in MATCH_STOP}


def eligibility_blocks(text):
    """Return (block title, eligibility text) for every Eligibility bullet."""
    out, title = [], ""
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        m = TITLE_RE.match(lines[i])
        if m:
            title = (m.group(2) or m.group(3) or "").strip()
        e = ELIG_RE.match(lines[i])
        if e:
            buf = [e.group(1)]
            i += 1
            while i < len(lines) and lines[i].startswith("  "):
                buf.append(lines[i].strip())
                i += 1
            out.append((title, " ".join(buf).strip()))
            continue
        i += 1
    return out


def add_eligibility(call, blocks):
    """Attach the best-matching Eligibility bullet (at least 3 shared words)."""
    words = match_words(f'{call["program"]} {call["sponsor"]}')
    best, score = "", 0
    for title, text in blocks:
        n = len(match_words(title) & words)
        if n > score:
            best, score = text, n
    call["eligibility"] = best if score >= 3 else ""
    basis = " ".join([call["eligibility"], call["deadline_text"], call["sponsor"]])
    if PARTNER_RE.search(basis):
        call["route"] = "partner"
    elif call["eligibility"]:
        call["route"] = "direct"
    else:
        call["route"] = ""


def parse_doc(path, kind):
    text = path.read_text(encoding="utf-8")
    rel = path.relative_to(REPO_ROOT).as_posix()
    title = text.splitlines()[0].lstrip("# ").strip() if text else rel
    calls, ideas = [], []
    for heading, header, rows in tables(text):
        if header[:4] == ["Next Deadline", "Sponsor", "Program", "Award Size"]:
            for r in rows:
                deadline = r["Next Deadline"]
                calls.append(
                    {
                        "deadline_text": deadline,
                        "dates": sorted(set(DATE_RE.findall(deadline))),
                        "rolling": "rolling" in deadline.lower()
                        or "anytime" in deadline.lower(),
                        "sponsor": r["Sponsor"],
                        "program": r["Program"],
                        "award": r["Award Size"],
                        "fit": r.get("Hao Lab Fit (score)", ""),
                        "score": fit_score(r.get("Hao Lab Fit (score)", "")),
                        "team": r.get("Suggested Team", ""),
                        "link": first_link(r.get("Link", "")),
                        "added": r.get("Added", ""),
                        "source": rel,
                        "section": heading,
                    }
                )
        elif header[:3] == ["Call", "Idea", "Verdict"]:
            for r in rows:
                ideas.append(
                    {
                        "call": r["Call"],
                        "idea": r["Idea"],
                        "verdict": r["Verdict"],
                        "why": r.get("One-line why us", ""),
                        "source": rel,
                    }
                )
        elif header[:2] == ["#", "Idea"] and "Verdict" in header:
            call = heading.split(":", 1)[1].strip() if ":" in heading else heading
            for r in rows:
                ideas.append(
                    {
                        "call": call,
                        "idea": f'{r["#"]}. {r["Idea"]}',
                        "verdict": r["Verdict"],
                        "why": r.get("Angle", ""),
                        "source": rel,
                        "short": True,
                    }
                )
    blocks = eligibility_blocks(text)
    for call in calls:
        add_eligibility(call, blocks)
    return {
        "file": rel,
        "kind": kind,
        "title": title,
        "date": path.stem if kind == "scan" else "",
        "markdown": text,
    }, calls, ideas


def parse_watch():
    """Programs that suit the lab but are not open yet (funding/watch-list.md)."""
    path = FUNDING / "watch-list.md"
    if not path.exists():
        return None, []
    text = path.read_text(encoding="utf-8")
    items = []
    for heading, header, rows in tables(text):
        if header[:3] != ["Expected Opening", "Sponsor", "Program"]:
            continue
        for r in rows:
            expected = r["Expected Opening"]
            month = re.search(r"\b(\d{4}-\d{2})\b", expected)
            status = r.get("Watch Status", "")
            items.append(
                {
                    "expected_text": expected,
                    "expected": month.group(1) if month else "",
                    "sponsor": r["Sponsor"],
                    "program": r["Program"],
                    "terms": r.get("Last Round / Expected Terms", ""),
                    "fit": r.get("Hao Lab Fit (score)", ""),
                    "score": fit_score(r.get("Hao Lab Fit (score)", "")),
                    "status": status,
                    "active": not re.match(r"\W*(opened|dropped)", status, re.I),
                    "link": first_link(r.get("Official Page", "")),
                    "added": r.get("Added", ""),
                    "checked": r.get("Last Checked", ""),
                    "source": path.relative_to(REPO_ROOT).as_posix(),
                    "section": heading,
                }
            )
    title = text.splitlines()[0].lstrip("# ").strip() if text else "Watch list"
    doc = {
        "file": path.relative_to(REPO_ROOT).as_posix(),
        "kind": "watch",
        "title": title,
        "date": "",
        "markdown": text,
    }
    return doc, items


def parse_seen():
    path = FUNDING / "seen-calls.md"
    rows = []
    for _, header, table_rows in tables(path.read_text(encoding="utf-8")):
        if header and header[0] == "First Reported":
            rows.extend(table_rows)
    return rows


def parse_registry():
    path = REPO_ROOT / "talent-pool" / "collaborators.md"
    people = []
    for heading, header, rows in tables(path.read_text(encoding="utf-8")):
        if not header or header[0] != "Name":
            continue
        for r in rows:
            people.append(
                {
                    "name": r["Name"],
                    "affiliation": r.get("Affiliation", ""),
                    "expertise": r.get("Expertise", r.get("Expertise (from joint work)", "")),
                    "evidence": r.get("Evidence (public links)", r.get("Evidence in the PI CV", "")),
                    "recommended_for": r.get("Recommended for", ""),
                    "added": r.get("Added", ""),
                    "status": r.get("Status", ""),
                    "organization": "(organization)" in r["Name"],
                    "group": heading,
                }
            )
    return people


def parse_log():
    out = git(
        "log",
        "--date=iso-strict",
        "--pretty=format:%H%x09%ad%x09%s",
        "--",
        "funding",
        "talent-pool",
        "CLAUDE.md",
    )
    entries = []
    for line in out.splitlines():
        sha, date, subject = line.split("\t", 2)
        s = subject.lower()
        if s.startswith("funding call scan"):
            kind = "scan"
        elif s.startswith("sync talent pool"):
            kind = "sync"
        elif s.startswith("remove old funding scans"):
            kind = "cleanup"
        else:
            kind = "update"
        entries.append({"sha": sha[:7], "date": date, "subject": subject, "kind": kind})
    return entries


def main():
    docs, calls, ideas = [], [], []
    for path in sorted(FUNDING.iterdir()):
        if SCAN_RE.match(path.name):
            d, c, i = parse_doc(path, "scan")
            docs.append(d)
            calls += c
            ideas += i
    for path in sorted((FUNDING / "summaries").glob("*.md")):
        d, c, i = parse_doc(path, "summary")
        docs.append(d)
        calls += c
        ideas += i

    watch_doc, watch = parse_watch()
    if watch_doc:
        docs.append(watch_doc)

    seen = parse_seen()
    for call in calls:
        for row in seen:
            if row.get("URL") and row["URL"] == call["link"]:
                call["number"] = row.get("Solicitation / NOFO No.", "")
                call["first_reported"] = row.get("First Reported", "")
                break

    try:
        head = git("rev-parse", "--short", "HEAD").strip()
    except subprocess.CalledProcessError:
        head = ""
    data = {
        "built": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "commit": head,
        "calls": calls,
        "ideas": ideas,
        "watch": watch,
        "collaborators": parse_registry(),
        "docs": docs,
        "log": parse_log(),
    }
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(
        f"Wrote {OUT.relative_to(REPO_ROOT)}: {len(calls)} calls, {len(watch)} watch items, "
        f"{len(ideas)} ideas, "
        f"{len(data['collaborators'])} collaborators, {len(docs)} documents, "
        f"{len(data['log'])} log entries"
    )


if __name__ == "__main__":
    main()
