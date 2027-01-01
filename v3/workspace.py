"""WP04 · Build a read-only Studio view from an existing or new project."""
import argparse
import json
import re
from datetime import date
from html import unescape
from pathlib import Path
from urllib.parse import quote

import memory
from memory import current, project

CONFIG = "_studio/workspace.json"
PAGE = "Studio.html"
LINK = "Studio.url"
SHORTCUT = "[InternetShortcut]\nURL=Studio.html\n"
MARK = "<!-- Design Helper V3 Studio -->"
FIELDS = ("scope", "dates", "units", "people", "deliverables", "evidence", "task",
          "active_slot", "active_study")
STOP = set("a an and at for from in of on or the to with it is are be as this before after".split())


def settings(values):
    if not isinstance(values, dict) or set(values) - set(FIELDS):
        raise ValueError("Use the project fields in workspace.example.json")
    result = dict.fromkeys(FIELDS, "")
    for k, v in values.items():
        if not isinstance(v, str):
            raise ValueError(f"{k} must be text")
        result[k] = v.strip()
    return result


def available(root, file):
    if not file:
        return ""
    path = memory.local(root, file)
    return quote(Path(file).as_posix()) if path.is_file() else ""


def words(text):
    return set(re.findall(r"[a-z0-9]+", text.lower())) - STOP


def rank(decisions, task, linked):
    """Explainable retrieval. Never elevate a retired decision."""
    keys = words(task)
    result = []
    for d in decisions:
        state = d["status"].lower()
        if d["reversed"] or state.startswith(("retired", "superseded", "declined", "rejected")):
            continue
        match = keys & words(d["text"])
        direct = bool(linked and d["id"].replace("-", "") == linked.replace("-", ""))
        if not direct and not match:
            continue
        reason = "Linked to drawing" if direct else "Matches " + ", ".join(sorted(match)[:4])
        item = dict(id=d["id"], title=d["title"], date=d["date"], reason=reason,
                    why=unescape(re.sub("<[^>]*>", "", d["why"])))
        result.append(((direct, state.startswith("locked"), len(match), d["date"]), item))
    return [d for _,d in sorted(result, key=lambda p:p[0], reverse=True)]


def drawing_set(root, data):
    result = []
    for slot in current.sorted_slots(data["slots"]):
        versions = data["slots"][slot]
        idx = current.current_index(versions)
        if idx is None:
            continue
        def describe(v):
            url = available(root,v["file"])
            img = url if Path(v["file"]).suffix.lower() in current.IMAGE_EXT else available(root,v.get("preview"))
            return dict(url=url, image=img, date=v["date"], name=Path(v["file"]).name)
        v = versions[idx]
        prior = next((r for r in reversed(versions[:idx]) if r["status"] != "retired"), None)
        item = describe(v)
        item.update(slot=slot, label=current.slot_label(slot), why=v.get("why",""),
                    decision=v.get("decision",""), previous=describe(prior) if prior else None,
                    issue=data["stale"].get(slot,"") if item["url"] else "Drawing missing")
        result.append(item)
    return result


def index(root, phases, records, data):
    groups, issues = [], []
    linked = {}
    def key(name):
        return memory.local(root,name).resolve()
    for r in memory.ordered(records):
        board = r["board"]
        ident = key(board)
        if ident in linked:
            linked[ident]["note"] += f" · {r['title']} ({r['status']})"
        else:
            linked[ident] = dict(title=r["title"],state=r["status"],note=r["why"] or r["next"],
                                 pages=[dict(label="Study",url=available(root,board))])
            groups.append(linked[ident])
        if r["status"] == "declined":
            continue
        checks, changed = memory.checks(root,data,r)
        if changed:
            issues.append(dict(title=r["title"], text="Board changed or missing", url=available(root,board)))
        for name,(problems,_,_) in checks.items():
            if problems:
                issues.append(dict(title=name, text=", ".join(problems),
                                   url=available(root,r["outputs"][name]["file"])))
    for study in phases:
        pages = []
        for page in study["pages"]:
            ident = key(page["href"])
            if ident in linked:
                continue
            linked[ident] = None
            pages.append(dict(label=page["name"],url=available(root,page["href"])))
        if pages:
            groups.append(dict(title=study["title"],state=study["status"] or "phase study",
                               note=study["phase_folder"]+" · "+study["date"], pages=pages))
    return groups, issues


def collect(root, config):
    info = project.collect(root)
    data = current.load(root / "current.yaml")
    warnings = []
    try:
        _, records = memory.read(root)
    except memory.HistoryError as exc:
        records = {}
        warnings.append(dict(title="Study history", text=str(exc), url=""))
    cfg = settings(config)
    for k in FIELDS[:6]:
        original = info["brief"]["frame"].get(k, "")
        if original and cfg[k] and original != cfg[k]:
            warnings.append(dict(title=k.title(), text=f"Brief lists {original}. Studio displays {cfg[k]}.",
                                 url=available(root, "0_Spine/00_Brief.md")))
        cfg[k] = cfg[k] or original
    studies, issues = index(root,info["studies"],records,data)
    issues[:0] = warnings
    drawings = drawing_set(root,data)
    selected = records.get(cfg["active_study"])
    if cfg["active_study"] and not selected:
        issues.append(dict(title=cfg["active_study"], text="Selected study missing",url=""))
    if selected and selected["status"] == "declined":
        issues.append(dict(title=selected["title"], text="Declined study excluded from next task", url=""))
        selected = None
    if not selected:
        selected = next((r for r in memory.ordered(records) if r["status"] != "declined"),None)
    active = cfg["active_slot"]
    if active and not any(d["slot"]==active for d in drawings):
        issues.append(dict(title=active, text="Selected slot has no current drawing",url=""))
    for d in drawings:
        if d["issue"]:
            issues.append(dict(title=d["label"],text=d["issue"],url=d["url"]))
    if drawings and not any(d["slot"]==active for d in drawings):
        active = max(drawings,key=lambda d:d["date"])["slot"]
    task = cfg["task"] or (selected["next"] if selected else "")
    for d in drawings:
        d["reasons"] = rank(info["decisions"],task+" "+d["label"]+" "+d["why"],d["decision"])[:3]
    return dict(name=info["project"], built=info["built"], context=cfg, drawings=drawings,
                reviews=info["brief"]["frame"].get("reviews", ""),
                active=active, task=task, studies=studies, issues=issues,
                review=available(root,memory.PAGE), reasons=rank(info["decisions"],task,"")[:3])


def render(model):
    template = Path(__file__).with_name("workspace.html").read_text(encoding="utf8")
    return template.replace("__MODEL__",json.dumps(model,ensure_ascii=False).replace("<","\\u003c"))


def build(root, config=None):
    root = root.resolve()
    if not (root/"0_Spine").is_dir():
        raise ValueError("Expected a project with 0_Spine")
    existing = memory.local(root,project.PAGE_NAME)
    if existing.exists() and "Built by tools/project.py" not in existing.read_text(encoding="utf8")[:600]:
        raise ValueError("Project.html is not a generated V2 page")
    for name,marker in [(PAGE, MARK),(LINK, SHORTCUT)]:
        p = memory.local(root,name)
        if p.exists() and not p.read_text(encoding="utf-8-sig").startswith(marker):
            raise ValueError(f"Existing {name} belongs to another tool")
    cfg = memory.local(root,CONFIG)
    replacing = config is not None
    saved = json.loads(cfg.read_text(encoding="utf-8-sig")) if cfg.exists() else {}
    settings(saved)
    config = settings(saved if config is None else config)
    model = collect(root, config)
    html = render(model)
    if not cfg.exists() or (replacing and saved != config):
        memory.write(root,CONFIG,json.dumps(config,ensure_ascii=False,indent=2)+"\n")
    memory.write(root,PAGE,html)
    memory.write(root,LINK,SHORTCUT)
    project.rebuild(root)
    return root/PAGE


def create(root, name, config):
    cfg = settings(config)
    name = memory.required(name)
    root.mkdir(parents=True,exist_ok=False)
    (root/"0_Spine").mkdir()
    text = f"# Brief — {name}\n\n## Project summary\n\n{cfg['scope']}\n"
    memory.write(root,"0_Spine/00_Brief.md",text)
    return build(root,config)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("root",type=Path)
    p.add_argument("--new",metavar="NAME",help="Create a project in a new directory")
    p.add_argument("--config",type=Path,help="Replace the Studio settings with this JSON")
    args = p.parse_args()
    try:
        cfg = json.loads(args.config.read_text(encoding="utf-8-sig")) if args.config else None
        print(create(args.root.resolve(),args.new,cfg or {}) if args.new else build(args.root,cfg))
    except (OSError,ValueError,current.ToolError) as exc:
        p.error(str(exc))
