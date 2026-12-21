#!/usr/bin/env python3
"""Project page: one read-only page per project, built from the project's own files (WP6).

    python project.py [--project <root>] [--no-open]     # build Project.html and open it
    python project.py --check [--project <root>]          # print what was parsed, build nothing

Tabs: Quick view (Current-Design.html), Phases (studies by step, gate chips), Decisions, Open questions,
Drivers + brief. Chat stays the only writer: the page never edits a file. "Copy ask" buttons put a ready
prompt on the clipboard to paste into chat.

Reads both spine formats:
- v1 (RAIC400): decision log and open questions as one markdown table each;
- v2 (templates): one heading per entry, `### D-n · date · title` / `### OQ-n · raised date · question`.
Gate dates come from the Frame block's `reviews:` line in 0_Spine/00_Brief.md (`YYYY-MM-DD G1 · ...`).
Stdlib only. Imports md2html.py (same folder) to render whole documents.
"""
from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import os
import re
import sys
import webbrowser
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import md2html  # noqa: E402

PAGE_NAME = "Project.html"
SPINE = "0_Spine"
DATE_RX = re.compile(r"\b(20\d\d-\d\d-\d\d)\b")
GATE_RX = re.compile(r"(20\d\d-\d\d-\d\d)\s+(G[1-5])\b")

# v2 steps, in order, with the gate that closes each
STEPS = [
    ("frame", "Frame + Brief", None),
    ("context", "Context", "G1"),
    ("concept", "Concept", "G2"),
    ("schematic", "Schematic", "G3"),
    ("resolution", "Resolution", "G4"),
    ("story", "Story", "G5"),
    ("closeout", "Close-out", None),
]
STEP_KEYS = [s[0] for s in STEPS]
# NOTES.md front matter words -> step key
PHASE_WORDS = {"frame": "frame", "brief": "frame", "context": "context", "site": "context",
               "concept": "concept", "schematic": "schematic", "resolution": "resolution", "dd": "resolution",
               "story": "story", "close-out": "closeout", "closeout": "closeout"}
# default step per phase folder (prefix match on the folder name)
FOLDER_STEP = [("0_", "frame"), ("1_", "concept"), ("2_", "context"), ("3_", "concept"),
               ("4_", "schematic"), ("5_", "resolution"), ("6_", "story"), ("7_", "story")]
# v1 free-text "Phase" cells -> step key (first match wins, so order matters)
PHASE_KEYWORDS = [
    ("closeout", ("close-out", "closeout", "post-mortem")),
    ("story", ("presentation", "deck", "board", "video", "story", "final", "midterm", "sheet")),
    ("resolution", ("dd", "lighting", "structure", "material", "roof", "detail", "elevation", "script", "revit")),
    ("schematic", ("massing", "space", "plan", "test fit", "test-fit", "schematic", "program", "layout")),
    ("concept", ("concept", "parti", "precedent", "driver", "narrative", "name")),
    ("context", ("site",)),
    ("frame", ("client", "brief", "frame", "discovery", "process", "course", "tool")),
]
SKIP_DIRS = {"web", "node_modules"}  # plus any folder starting with "_" or "."
CLOSED_WORDS = ("resolved", "answered", "superseded", "closed", "decided", "dropped", "retired", "confirm",
                "narrowed")
PARKED_WORDS = ("parked", "defer")


class ToolError(Exception):
    pass


# --------------------------------------------------------------------------- text helpers

def inline(text: str, base: str = "") -> str:
    """Markdown inline -> HTML (escaped). Relative links are re-based onto `base` (a folder under the root)."""
    t = html.escape(text.strip(), quote=False)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"~~(.+?)~~", r"<del>\1</del>", t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![*\w])\*([^*]+)\*(?!\w)", r"<em>\1</em>", t)

    def link(m):
        href = m.group(2).strip()
        if base and not re.match(r"^([a-z]+:|/|#)", href, re.I):
            href = f"{base}/{href}"
        return f'<a href="{html.escape(href)}">{m.group(1)}</a>'
    return re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, t)


def plain(text: str) -> str:
    """Markdown -> one-line plain text (for search and copy-ask prompts)."""
    t = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    t = re.sub(r"[*`]|~~", "", t)
    return re.sub(r"\s+", " ", t).strip()


def short(text: str, n: int = 90) -> str:
    t = plain(text)
    return t if len(t) <= n else t[: n - 1].rstrip() + "…"


def split_row(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def is_divider(line: str) -> bool:
    return bool(re.match(r"^\s*\|[\s:|-]+\|\s*$", line))


def tables(text: str):
    """Yield (header cells, [row cells]) for every markdown table in text."""
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        if lines[i].lstrip().startswith("|") and i + 1 < len(lines) and is_divider(lines[i + 1]):
            head = split_row(lines[i])
            rows = []
            i += 2
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                rows.append(split_row(lines[i]))
                i += 1
            yield head, rows
        else:
            i += 1


def col(head: list[str], *names: str) -> int | None:
    low = [h.lower() for h in head]
    for name in names:
        for k, h in enumerate(low):
            if name in h:
                return k
    return None


def heading_entries(text: str, prefix: str):
    """v2 format: `### <prefix>-n · a · b` headings, each followed by `key: value` lines."""
    out = []
    cur = None
    for line in text.splitlines():
        m = re.match(rf"^###\s+({prefix}-\d+)\s*·\s*(.*)$", line)
        if m:
            parts = [p.strip() for p in m.group(2).split("·")]
            cur = {"id": m.group(1), "parts": parts, "fields": {}, "body": []}
            out.append(cur)
            continue
        if cur is None:
            continue
        if line.startswith("#"):
            cur = None
            continue
        f = re.match(r"^([a-z][a-z ]*):\s*(.*)$", line)
        if f:
            cur["fields"][f.group(1).strip()] = f.group(2).strip()
        elif line.strip():
            cur["body"].append(line.strip())
    return out


def step_of_text(phase: str) -> str | None:
    """The first-named phase in a v1 cell wins ("Client discovery / Program" -> frame).
    Keywords match word starts, so "precedent" covers "Precedents" and "material" covers "Materiality"."""
    for part in re.split(r"/|→|->|,|;", plain(phase).lower()):
        for key, words in PHASE_KEYWORDS:
            if any(re.search(rf"(?<![a-z]){re.escape(w)}", part) for w in words):
                return key
    return None


def step_of_date(date: str, gates: dict) -> str:
    """Which step a date falls in, from the gate dates (G1 closes Context, ... G5 closes Story)."""
    if not date or not gates:
        return "frame"
    last = None
    for i, (key, _, gate) in enumerate(STEPS):
        g = gates.get(gate) if gate else None
        if g:
            if date <= g:
                return key
            last = i
    return STEPS[last + 1][0] if last is not None else "frame"


# --------------------------------------------------------------------------- parsers

def read(root: Path, name: str) -> str:
    p = root / SPINE / name
    return p.read_text(encoding="utf-8", errors="replace") if p.exists() else ""


def parse_frame(brief: str) -> dict:
    """Frame block (fenced, under `## Frame`) -> dict; also the brief version line."""
    frame = {}
    m = re.search(r"^## Frame\s*$(.*?)^```\s*$(.*?)^```", brief, re.M | re.S)
    if m:
        for line in m.group(2).splitlines():
            k, sep, v = line.partition(":")
            if sep and re.match(r"^[a-z_]+$", k.strip()):
                frame[k.strip()] = re.sub(r"\s{2,}\(.*\)\s*$", "", v).strip()
    version = ""
    for line in brief.splitlines()[:6]:
        vm = re.search(r"\b(?:Brief\s+)?v(?:ersion)?[:\s]*v?(\d+\.\d+)", line, re.I)
        if vm and line.lstrip().startswith("*"):
            version = vm.group(1)
            break
    return {"frame": frame, "version": version}


def parse_gates(frame: dict) -> dict:
    gates = {}
    for date, gate in GATE_RX.findall(frame.get("reviews", "")):
        gates.setdefault(gate, date)
    return gates


def parse_decisions(text: str, gates: dict) -> list[dict]:
    out = []
    v2 = heading_entries(text, "D")
    if v2:
        for e in v2:
            date = next((p for p in e["parts"] if DATE_RX.fullmatch(p)), "")
            title = e["parts"][-1] if e["parts"] else ""
            f = e["fields"]
            out.append({
                "id": e["id"], "date": date, "note": "", "phase": "",
                "step": step_of_date(date, gates),
                "decision": inline(title, SPINE), "why": inline(f.get("why", ""), SPINE),
                "rejected": inline(f.get("rejected", ""), SPINE), "from": inline(f.get("from", ""), SPINE),
                "status": f.get("status", ""), "reversed": f.get("status", "").startswith(("superseded", "retired")),
                "text": plain(" ".join([title] + list(f.values()) + e["body"])), "title": short(title),
            })
    else:
        for head, rows in tables(text):
            cd, cdec = col(head, "date"), col(head, "decision")
            if cd is None or cdec is None:
                continue
            cp, cr, cx = col(head, "phase"), col(head, "rationale", "why"), col(head, "rejected", "alternative")
            for n, r in enumerate(rows, 1):
                get = lambda k: r[k] if k is not None and k < len(r) else ""  # noqa: E731
                dm = DATE_RX.search(get(cd))
                date = dm.group(1) if dm else ""
                note = plain(get(cd).replace(date, "")).strip(" ()") if date else plain(get(cd))
                phase, dec = get(cp), get(cdec)
                out.append({
                    "id": f"#{n}", "date": date, "note": note, "phase": plain(phase),
                    "step": step_of_text(phase) or step_of_date(date, gates),
                    "decision": inline(dec, SPINE), "why": inline(get(cr), SPINE),
                    "rejected": inline(get(cx), SPINE), "from": "", "status": "",
                    "reversed": dec.lstrip().startswith("~~"),
                    "text": plain(" ".join(r)), "title": short(dec),
                })
            break  # the log is one table
    out.sort(key=lambda d: d["date"], reverse=True)  # stable: same-day rows keep file order
    return out


def oq_state(status: str, struck: bool) -> str:
    low = plain(status).lower()
    if low.startswith(PARKED_WORDS):
        return "parked"
    if low.startswith(CLOSED_WORDS) or (struck and not low.startswith("open")):
        return "closed"
    return "open"


def parse_questions(text: str, gates: dict) -> list[dict]:
    out = []
    v2 = heading_entries(text, "OQ")
    if v2:
        for e in v2:
            raised = next((DATE_RX.search(p).group(1) for p in e["parts"] if DATE_RX.search(p)), "")
            q = e["parts"][-1] if e["parts"] else ""
            status = e["fields"].get("status", "open")
            out.append({
                "id": e["id"], "question": inline(q, SPINE), "raised": raised, "raised_in": "",
                "step": step_of_date(raised, gates), "blocks": inline(e["fields"].get("blocks", ""), SPINE),
                "next": inline(e["fields"].get("next", ""), SPINE), "status": inline(status, SPINE),
                "state": oq_state(status, False), "text": plain(" ".join([q] + list(e["fields"].values()))),
                "title": short(q),
            })
        return out
    for head, rows in tables(text):
        cq = col(head, "question")
        if cq is None:
            continue
        cn, ci, cb = col(head, "#"), col(head, "raised"), col(head, "block")
        cnx, cs = col(head, "next", "owner"), col(head, "status")
        for r in rows:
            get = lambda k: r[k] if k is not None and k < len(r) else ""  # noqa: E731
            q, status = get(cq), get(cs)
            if len(r) < len(head) and cs is not None and not status:
                status = r[-1]  # short row: status is the last cell
            dm = DATE_RX.search(get(ci)) or DATE_RX.search(q)
            raised = dm.group(1) if dm else ""
            out.append({
                "id": f"OQ {plain(get(cn))}".strip(), "question": inline(q, SPINE), "raised": raised,
                # "Raised in" names a source (jury, mentor), not a phase: the date decides when there is one.
                # Exception: client-discovery items stay in Frame (Frame has no closing gate to date against).
                "raised_in": plain(get(ci)),
                "step": "frame" if step_of_text(get(ci)) == "frame" else
                        (step_of_date(raised, gates) if raised else (step_of_text(get(ci)) or "frame")),
                "blocks": inline(get(cb), SPINE), "next": inline(get(cnx), SPINE),
                "status": inline(status, SPINE), "state": oq_state(status, q.lstrip().startswith("~~")),
                "text": plain(" ".join(r)), "title": short(q),
            })
        break
    return out


def section(text: str, title_rx: str) -> str:
    m = re.search(rf"^##\s+{title_rx}.*?$(.*?)(?=^##\s|\Z)", text, re.M | re.S | re.I)
    return m.group(1) if m else ""


def parse_drivers(text: str) -> dict:
    status = ""
    sm = re.search(r"\*\*Status:\s*([^*]+)\*\*", text)
    if sm:
        status = sm.group(1).strip().rstrip(".")
    cards = []
    v2 = re.findall(r"^###\s+(W\d+)\s*·\s*(.+?)\s*·\s*status:\s*(.+)$((?:\n(?!#).*)*)", text, re.M)
    for wid, name, st, body in v2:
        f = dict(re.findall(r"^([a-z ]+):\s*(.*)$", body, re.M))
        cards.append({"id": wid, "name": inline(name), "status": st.strip(), "test": inline(f.get("test", "")),
                      "kills": inline(f.get("would kill", "")), "origin": inline(f.get("from", ""))})
    if not cards:
        locked = section(text, r"Locked drivers")
        for head, rows in tables(locked or text):
            cdr, ct = col(head, "driver"), col(head, "test")
            if cdr is None or ct is None:
                continue
            ck, co, cn = col(head, "kill"), col(head, "origin", "from"), col(head, "#")
            for r in rows:
                get = lambda k: r[k] if k is not None and k < len(r) else ""  # noqa: E731
                d = get(cdr)
                nm = re.match(r"^\*\*([^*]+?)\.?\*\*\s*(.*)$", d)
                name, desc = (nm.group(1), nm.group(2)) if nm else (short(d, 40), d)
                cards.append({"id": plain(get(cn)), "name": inline(name), "desc": inline(desc),
                              "status": status, "test": inline(get(ct)), "kills": inline(get(ck)),
                              "origin": inline(get(co))})
            break
    philosophy = section(text, r"Philosophy")
    one_line = re.search(r"\*\*In one line:\*\*\s*(.+?)(?:\n\n|\Z)", philosophy, re.S)
    return {"status": inline(status), "cards": cards,
            "one_line": inline(one_line.group(1).replace("\n", " ")) if one_line else "",
            "html": md2html.convert(re.sub(r"^```.*$", "", text, flags=re.M))}


def parse_brief(text: str) -> dict:
    fr = parse_frame(text)
    summary = section(text, r"Project summary")
    return {"version": fr["version"], "frame": fr["frame"],
            "summary": md2html.convert(summary) if summary else "",
            "html": md2html.convert(re.sub(r"^```.*$", "", text, flags=re.M))}


# --------------------------------------------------------------------------- studies

def _skip(name: str) -> bool:
    return name.startswith(("_", ".")) or name in SKIP_DIRS


def notes_meta(folder: Path) -> dict:
    p = folder / "NOTES.md"
    if not p.exists():
        return {}
    t = p.read_text(encoding="utf-8", errors="replace")
    meta = {}
    fm = re.match(r"^---\s*\n(.*?)\n---", t, re.S)
    if fm:
        for line in fm.group(1).splitlines():
            k, sep, v = line.partition(":")
            if sep:
                meta[k.strip()] = re.sub(r"\s+#.*$", "", v).strip()
        t = t[fm.end():]
    h = re.search(r"^#\s+(.+)$", t, re.M)
    if h:
        meta["title"] = h.group(1).strip()
    q = re.search(r"\*\*Question:\*\*\s*(.+)", t)
    if q:
        meta["question"] = q.group(1).strip()
    return meta


def find_studies(root: Path, gates: dict) -> list[dict]:
    """A study = a folder (inside a phase folder) holding HTML pages directly; pages at a phase folder's
    top level are one study each."""
    studies = []
    for phase_dir in sorted(p for p in root.iterdir() if p.is_dir() and re.match(r"^\d_", p.name)):
        default = next((s for pre, s in FOLDER_STEP if phase_dir.name.startswith(pre)), "frame")
        for folder, dirs, files in os.walk(phase_dir):
            dirs[:] = sorted(d for d in dirs if not _skip(d))
            fpath = Path(folder)
            pages = sorted(f for f in files if f.lower().endswith((".html", ".htm")))
            if not pages:
                continue
            groups = [[p] for p in pages] if fpath == phase_dir else [pages]
            meta = notes_meta(fpath) if fpath != phase_dir else {}
            for grp in groups:
                paths = [fpath / g for g in grp]
                newest = max(p.stat().st_mtime for p in paths)
                name_date = DATE_RX.search(fpath.name if fpath != phase_dir else grp[0])
                date = meta.get("date") if DATE_RX.fullmatch(meta.get("date", "")) else \
                    (name_date.group(1) if name_date else dt.date.fromtimestamp(newest).isoformat())
                step = PHASE_WORDS.get(meta.get("phase", "").lower())
                if not step:  # the later of the folder's step and the step the date falls in
                    by_date = step_of_date(date, gates)
                    step = max(default, by_date, key=STEP_KEYS.index)
                rel = fpath.relative_to(root).as_posix()
                title = meta.get("title") or (Path(grp[0]).stem if fpath == phase_dir else fpath.name)
                studies.append({
                    "title": plain(title), "date": date, "step": step, "folder": rel,
                    "phase_folder": phase_dir.name, "status": meta.get("status", ""),
                    "question": inline(meta.get("question", "")),
                    "pages": [{"name": Path(g).stem, "href": f"{rel}/{g}"} for g in grp],
                })
    studies.sort(key=lambda s: (s["date"], s["title"]), reverse=True)
    return studies


# --------------------------------------------------------------------------- boards

def find_boards(root: Path) -> list[dict]:
    out = []
    for p in sorted(root.glob("*.url")):
        m = re.search(r"^URL=(.+)$", p.read_text(encoding="utf-8", errors="replace"), re.M)
        if m:
            out.append({"name": p.stem, "href": m.group(1).strip()})
    return out


# --------------------------------------------------------------------------- build

def project_name(root: Path, brief: str) -> str:
    cy = root / "current.yaml"
    if cy.exists():
        m = re.search(r'^project:\s*"?(.+?)"?\s*$', cy.read_text(encoding="utf-8"), re.M)
        if m and not m.group(1).startswith("["):
            return m.group(1)
    m = re.search(r"^#\s+Brief\s*[—-]\s*(.+)$", brief, re.M)
    return m.group(1).strip() if m and not m.group(1).startswith("[") else root.name


def collect(root: Path) -> dict:
    brief_txt = read(root, "00_Brief.md")
    brief = parse_brief(brief_txt)
    gates = parse_gates(brief["frame"])
    return {
        "project": project_name(root, brief_txt),
        "built": dt.datetime.now().strftime("%Y-%m-%d %H:%M"),
        "steps": [{"key": k, "label": lab, "gate": g, "gate_date": gates.get(g, "") if g else ""}
                  for k, lab, g in STEPS],
        "gates": gates,
        "quick": "Current-Design.html" if (root / "Current-Design.html").exists() else "",
        "boards": find_boards(root),
        "decisions": parse_decisions(read(root, "02_Decision-Log.md"), gates),
        "questions": parse_questions(read(root, "03_Open-Questions.md"), gates),
        "drivers": parse_drivers(read(root, "01_Design-Drivers.md")),
        "brief": brief,
        "studies": find_studies(root, gates),
    }


def render(root: Path, data: dict) -> Path:
    tpl = (Path(__file__).resolve().parent / "project_page.html").read_text(encoding="utf-8")
    blob = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    doc = tpl.replace("__TITLE__", html.escape(data["project"])).replace("__DATA__", blob)
    page = root / PAGE_NAME
    tmp = page.with_suffix(".html.tmp")
    tmp.write_text(doc, encoding="utf-8")
    os.replace(tmp, page)
    return page


def summary(data: dict) -> str:
    qs = data["questions"]
    by = lambda st: sum(1 for q in qs if q["state"] == st)  # noqa: E731
    lines = [
        f"{data['project']}",
        f"  decisions: {len(data['decisions'])}",
        f"  open questions: {len(qs)} ({by('open')} open, {by('parked')} parked, {by('closed')} closed)",
        f"  drivers: {len(data['drivers']['cards'])}   brief: v{data['brief']['version'] or '?'}",
        f"  studies: {len(data['studies'])} ({sum(len(s['pages']) for s in data['studies'])} pages)",
        f"  gates: {' · '.join(f'{g} {d}' for g, d in sorted(data['gates'].items())) or 'none in the Frame block'}",
        f"  boards: {len(data['boards'])}   quick view: {'yes' if data['quick'] else 'no Current-Design.html'}",
    ]
    return "\n".join(lines)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--project", default=".", help="project root (default: current folder)")
    ap.add_argument("--check", action="store_true", help="print what was parsed; write nothing")
    ap.add_argument("--no-open", action="store_true", help="build without opening the browser")
    a = ap.parse_args(argv)
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:  # noqa: BLE001
        pass
    root = Path(a.project).resolve()
    if not (root / SPINE).is_dir():
        print(f"error: {root} has no {SPINE}/ folder; pass --project <project root>", file=sys.stderr)
        return 2
    data = collect(root)
    print(summary(data))
    if a.check:
        return 0
    page = render(root, data)
    print(f"  wrote {page}")
    if not a.no_open:
        webbrowser.open(page.as_uri())
    return 0


if __name__ == "__main__":
    sys.exit(main())
