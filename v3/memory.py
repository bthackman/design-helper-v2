"""WP03. Project-local study history. Reads V2 drawing slots without promoting them."""
import argparse
import hashlib
import json
import os
import re
import sys
from datetime import datetime, timezone
from html import escape
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.parse import quote

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import current
import project

STORE = "_studio/history.json"
PAGE = "_studio/Review.html"
NOTE = "_studio/Resume.md"
LINK = "Study review.url"
SHORTCUT = "[InternetShortcut]\nURL=" + PAGE + "\n"


def local(root, name):
    if not isinstance(name, str) or not name.strip() or "\\" in name or ":" in name:
        raise ValueError("Expected a project-relative path with forward slashes")
    part = Path(name)
    path = root / part
    if part.is_absolute() or ".." in part.parts or not path.resolve().is_relative_to(root):
        raise ValueError("Path outside project")
    return path


def write(root, name, text):
    path = local(root, name)
    path.parent.mkdir(exist_ok=True, parents=True)
    with NamedTemporaryFile("w", encoding="utf8", dir=path.parent, delete=False) as tmp:
        tmp.write(text)
    os.replace(tmp.name, path)


def digest(path):
    if not path.is_file():
        return None
    with path.open("rb") as stream:
        h = hashlib.sha256()
        for block in iter(lambda: stream.read(65536), b""):
            h.update(block)
        return h.hexdigest()


def required(value):
    if not isinstance(value, str) or not value.strip() or not value.isprintable():
        raise ValueError("Expected nonempty single-line text")
    return value.strip()


def revision(root, data, slot):
    versions = data["slots"].get(slot, [])
    i = current.current_index(versions)
    if i is None:
        return {"file": None, "hash": None, "stale": "no current drawing"}
    name = versions[i]["file"]
    return {"file": name, "hash": digest(local(root, name)),
            "stale": data["stale"].get(slot, "")}


def inspect(root, data, item):
    issues, sources = [], {}
    for slot in item["slots"]:
        now = sources[slot] = revision(root, data, slot)
        old = item.get("sources", {}).get(slot)
        if not now["hash"]:
            issues.append(f"{slot} missing")
        elif now["stale"]:
            issues.append(f"{slot} flagged by V2: {now['stale']}")
        elif old and old != now:
            issues.append(f"{slot} revision changed")
    file_hash = digest(local(root, item["file"]))
    if not file_hash:
        issues.append("output missing")
    elif item.get("hash", file_hash) != file_hash:
        issues.append("output changed")
    return issues, sources, file_hash


def bind(root, data, item):
    issues, sources, file_hash = inspect(root, data, {k:item[k] for k in ("file","slots")})
    if issues:
        raise ValueError(", ".join(issues))
    item.update(sources=sources, hash=file_hash)


def register(root, data, spec):
    record = {key: required(spec[key]) for key in ("id", "title", "board", "next")}
    if not re.fullmatch("[a-z0-9-]+", record["id"]):
        raise ValueError("Use a lowercase study ID with digits or hyphens")
    board = local(root, record["board"])
    if board.suffix.lower() != ".html" or not board.is_file():
        raise ValueError("Study board must be a local HTML file")
    outputs = spec["outputs"]
    if not isinstance(outputs, dict):
        raise ValueError("Use an outputs object, empty for a standalone board")
    for name, item in outputs.items():
        if required(name) == "@board":
            raise ValueError("Reserved output name")
        slots = item["slots"]
        if not isinstance(slots, list) or not slots or not all(required(s) for s in slots):
            raise ValueError("Each output needs its source slots")
        bind(root, data, item)
    record.update(outputs=outputs, board_hash=digest(board), status="working", why="")
    return record


class HistoryError(ValueError):
    """Review files cannot establish the original decisions."""


def read(root):
    path = local(root, STORE)
    try:
        events = json.loads(path.read_text(encoding="utf8")) if path.exists() else []
    except (ValueError, OSError) as exc:
        raise HistoryError(f"Unreadable {STORE}. Restore the history first.") from exc
    if not isinstance(events, list) or (not events and any(local(root, n).exists() for n in (PAGE, NOTE, LINK))):
        raise HistoryError(f"Missing or invalid {STORE}. Restore the history before refreshing.")
    records = {}
    for event in events:
        r = event["record"]
        records[r["id"]] = r
    # Work on copies so prior decisions and revision bindings remain recoverable.
    return events, json.loads(json.dumps(records))


def checks(root, data, r):
    result = {name: inspect(root, data, item) for name, item in r["outputs"].items()}
    changed = digest(local(root, r["board"])) != r["board_hash"]
    return result, changed


def checkpoint(root, args):
    if not (root / "0_Spine").is_dir():
        raise ValueError("Expected a V2 project with 0_Spine")
    events, records = read(root)
    data = current.load(root / current.YAML_NAME)
    action = args.action
    if action == "resume" or (action == "refresh" and not records):
        return summary(root, data, records)
    shortcut = local(root, LINK)
    if shortcut.exists() and shortcut.read_text(encoding="utf8") != SHORTCUT:
        raise ValueError(f"Existing {LINK} belongs to another page")
    if action == "register":
        spec = json.loads(local(root, args.spec).read_text(encoding="utf-8-sig"))
        r = register(root, data, spec)
        if r["id"] in records:
            raise ValueError("Study ID already registered")
        records[r["id"]] = r
    elif action in ("decide", "review"):
        r = records[args.id]
        if action == "decide":
            results, changed = checks(root, data, r)
            if args.status == "accepted" and (changed or any(v[0] for v in results.values())):
                raise ValueError("Review changed files before accepting")
            r.update(status=args.status, why=required(args.why))
        else:
            if args.output == "@board":
                r["board_hash"] = digest(local(root, r["board"]))
                if not r["board_hash"]:
                    raise ValueError("Missing board")
            else:
                bind(root, data, r["outputs"][args.output])
            action = f"review {args.output}"
        r["next"] = required(args.next)
    if action != "refresh":
        events.append(dict(at=datetime.now(timezone.utc).isoformat(), action=action,
                           note=getattr(args, "why", ""), record=r))
        write(root, STORE, json.dumps(events, indent=2, ensure_ascii=False)+"\n")
    note = summary(root, data, records)
    write(root, NOTE, note)
    write(root, PAGE, render(root, data, records))
    write(root, LINK, SHORTCUT)
    project.rebuild(root)
    return note


def ordered(records):
    rank = {"accepted":0, "working":1, "declined":2}
    return sorted(records.values(), key=lambda r:rank[r["status"]])


def summary(root, data, records):
    lines = ["# Study handoff", "", "Study decisions only. Model implementation unverified."]
    for r in ordered(records):
        results, changed = checks(root, data, r)
        lines += ["", f"## {r['title']} [{r['status']}] · {r['id']}", r["board"]]
        if not results:
            lines.append("Standalone board · no drawing links")
        if changed:
            lines.append("Review board · changed or missing")
        if r["why"]:
            lines.append("Decision · "+r["why"])
        for name, (issues, sources, _) in results.items():
            item = r["outputs"][name]
            lines.append(f"- {name} · {', '.join(issues) or 'unchanged'} · {item['file']}")
            for slot, now in sources.items():
                old = item["sources"][slot]
                desc = old["file"]
                if old != now:
                    desc += " -> " + (now["file"] or "missing")
                lines.append(f"  - {slot} · {desc}")
        lines.append("Next · "+r["next"])
    return "\n".join(lines)+"\n"


def anchor(root, file, text):
    if not file or not local(root, file).is_file():
        return escape(text)+" (missing)"
    return f'<a href="../{quote(file)}">{escape(text)}</a>'


def pair(root, old, new):
    parts = []
    for label, rev in (("At review",old), ("Now",new)):
        name = rev["file"]
        if (not name or Path(name).suffix.lower() not in {".png",".jpeg",".jpg",".svg",".webp"}
                or digest(local(root,name)) != rev["hash"] or not rev["hash"]):
            return ""
        parts.append(f'<figure><figcaption>{label}</figcaption>'
                     f'<img alt="{label}" src="../{quote(name)}"></figure>')
    return '<div class="pair">' + "".join(parts) + '</div>'


def render(root, data, records):
    parts = [HEAD, "<h1>"+escape(data["project"])+"</h1>",
             "<p>Study decisions only · Model implementation unverified</p>"]
    for r in ordered(records):
        results, changed = checks(root, data, r)
        parts += ["<section><small>"+escape(r["status"].upper())+"</small>",
                  "<h2>"+anchor(root,r["board"],r["title"])+"</h2>"]
        if not results:
            parts.append("<p>Standalone board · no drawing links</p>")
        if changed:
            parts.append("<strong>Board changed or missing</strong>")
        parts.append("<p>"+escape(r["why"])+"</p>")
        for name, (issues, sources, _) in results.items():
            item = r["outputs"][name]
            flag = "<strong>Review · "+escape(", ".join(issues))+"</strong>" if issues else "Unchanged"
            parts.append("<article><b>"+anchor(root,item["file"],name)+"</b> &nbsp; "+flag)
            for slot, now in sources.items():
                old = item["sources"][slot]
                ref = anchor(root, old["file"], Path(old["file"]).name)
                if old != now:
                    ref += " → " + anchor(root,now["file"],Path(now["file"] or "None").name)
                parts.append("<p>"+escape(slot)+" · "+ref+"</p>")
                if old["file"] != now["file"]:
                    parts.append(pair(root, old, now))
            parts.append("</article>")
        parts.append("<p><b>Next</b> · "+escape(r["next"])+"</p></section>")
    return "".join(parts)+"</main></html>"


HEAD = """<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Study review</title><style>
body{background:#f6f5ee;color:#18352f;font:16px/1.55 system-ui;margin:0}
main{max-width:840px;margin:3rem auto;padding:0 5%;overflow-wrap:anywhere}
section{background:white;padding:1.6rem;border-top:3px solid;margin:2rem 0}
h1,h2{font:normal 2.4rem Georgia;margin:1rem 0}h2{font-size:1.75rem}
article{padding-top:1em;border-top:1px solid #cddbd3}article p{font-size:.9rem}
.pair{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:1rem 0}
figure{margin:0;min-width:0}figcaption{font-size:13px;font-weight:bold}img{width:100%}
@media(max-width:660px){.pair{grid-template-columns:1fr}}
a{color:#006353}strong,small{color:#953c19;font-weight:bold}
</style><main><small>DESIGN HELPER &nbsp; / &nbsp; STUDY REVIEW</small>
<p><a href="../Project.html">Project</a> &nbsp; · &nbsp; <a href="Resume.md">Handoff</a></p>
<p>Snapshot at last refresh. Run resume for a live check. Unchanged means the tracked files match.</p>"""


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("root", type=Path)
    sub = p.add_subparsers(dest="action", required=True)
    sub.add_parser("register").add_argument("spec")
    for name in ("decide", "review"):
        q = sub.add_parser(name)
        q.add_argument("id")
        if name == "review":
            q.add_argument("output")
        else:
            q.add_argument("status", choices=["accepted","working","declined"])
        q.add_argument("--why", required=True, type=required)
        q.add_argument("--next", required=True)
    sub.add_parser("resume")
    sub.add_parser("refresh")
    args = p.parse_args()
    try:
        print(checkpoint(args.root.resolve(), args), end='')
    except (ValueError, OSError, KeyError, TypeError, current.ToolError) as exc:
        p.error(str(exc))


if __name__ == "__main__":
    main()
