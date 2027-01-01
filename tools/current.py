#!/usr/bin/env python3
"""Current Design page: promote, retire, mark stale, regenerate.

Run from a project root (or pass --project). Stdlib only; PyMuPDF is used if present to
make a PNG preview of promoted PDFs.

    python current.py promote <file> --slot plan-L1 [--why "..."] [--decision D-12] [--source "Revit export"]
    python current.py promote --inbox --slot site-plan --why "arrival moved"   # newest file in _inbox/
    python current.py retire <slot>              # undo: latest current -> retired, previous becomes current
    python current.py stale <slot> --reason "massing reopened"   |   stale <slot> --clear
    python current.py regen [--step 4]           # rebuild Current-Design.html (header only if no slots)
    python current.py show                       # print slot status to the terminal

Data: current.yaml (written only by this script), copies in _current/<slot>/, page Current-Design.html.
Version status: current (shown by default), superseded (replaced by a later promote),
retired (withdrawn with `retire`). Nothing is ever deleted.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import html
import json
import os
import re
import shutil
import sys
from pathlib import Path

YAML_NAME = "current.yaml"
PAGE_NAME = "Current-Design.html"
COPY_DIR = "_current"
INBOX_DIR = "_inbox"

DEFAULT_SLOTS = ["site-plan", "parti", "plan-L1", "section"]
SLOT_ORDER = ["site-plan", "parti", "plan-*", "section", "massing", "elevation", "materials", "key-view"]
KNOWN_FIXED = {"site-plan", "parti", "section", "massing", "elevation", "materials", "key-view"}
FIELDS = ["date", "file", "preview", "why", "decision", "source", "status"]
STATUSES = ("current", "superseded", "retired")

STEP_NAMES = {
    "F": "Frame", "1": "Brief", "2": "Context", "G1": "Gate 1", "3": "Concept", "G2": "Gate 2",
    "4": "Schematic", "G3": "Gate 3", "5": "Resolution", "G4": "Gate 4 (freeze)", "6": "Story",
    "G5": "Gate 5", "7": "Close-out",
}
IMAGE_EXT = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".bmp"}
FRAME_EXT = {".pdf", ".html", ".htm"}

YAML_HEADER = """\
# Current Design data. Written only by tools/current.py (promote, retire, stale); never edit by hand.
# Each slot holds an ordered list of versions, oldest first. Nothing is ever deleted.
# status: current (shown) | superseded (replaced by a later promote) | retired (withdrawn by `retire`)
"""


class ToolError(Exception):
    pass


# --------------------------------------------------------------------------- yaml (fixed shape)

def _scalar(raw: str):
    raw = raw.strip()
    if raw.startswith('"'):
        return json.loads(raw)
    if raw.startswith("'"):
        return raw[1:-1].replace("''", "'")
    raw = re.sub(r"\s+#.*$", "", raw)
    if raw == "[]":
        return []
    if raw == "{}":
        return {}
    return raw


def _q(value) -> str:
    return json.dumps(str(value), ensure_ascii=False)


def load(path: Path) -> dict:
    data = {"project": path.parent.name, "step": "F", "slots": {}, "stale": {}}
    if not path.exists():
        return data
    section = None
    slot = None
    item = None
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        indent = len(line) - len(line.lstrip(" "))
        text = line.strip()
        bad = ToolError(f"{path.name} line {n} not understood (the file is written by current.py): {line!r}")
        if indent == 0:
            key, _, val = text.partition(":")
            if not _:
                raise bad
            section, slot, item = None, None, None
            if val.strip() == "":
                if key not in ("slots", "stale"):
                    raise bad
                section = key
            elif key in ("slots", "stale"):
                data[key] = _scalar(val) or {}
            else:
                data[key] = str(_scalar(val))
        elif section == "stale":
            key, _, val = text.partition(":")
            data["stale"][key.strip()] = _scalar(val)
        elif section == "slots" and indent == 2:
            key, _, val = text.partition(":")
            slot = key.strip()
            data["slots"][slot] = _scalar(val) if val.strip() else []
            if not isinstance(data["slots"][slot], list):
                raise bad
            item = None
        elif section == "slots" and indent == 4 and slot is not None and text.startswith("- "):
            item = {}
            data["slots"][slot].append(item)
            key, _, val = text[2:].partition(":")
            item[key.strip()] = _scalar(val)
        elif section == "slots" and indent == 6 and item is not None:
            key, _, val = text.partition(":")
            item[key.strip()] = _scalar(val)
        else:
            raise bad
    if data["project"].startswith("["):  # template placeholder
        data["project"] = path.parent.name
    for versions in data["slots"].values():
        for v in versions:
            v["status"] = v.get("status") or "superseded"
            if v["status"] not in STATUSES:
                raise ToolError(f"unknown status {v['status']!r} in {path.name}")
    return data


def dump(data: dict, path: Path) -> None:
    out = [YAML_HEADER.rstrip("\n"), f"project: {_q(data['project'])}", f"step: {_q(data['step'])}", "slots:"]
    for slot in sorted_slots(data["slots"]):
        versions = data["slots"][slot]
        if not versions:
            out.append(f"  {slot}: []")
            continue
        out.append(f"  {slot}:")
        for v in versions:
            first = True
            for f in FIELDS:
                if v.get(f) in (None, ""):
                    continue
                out.append(f"    {'- ' if first else '  '}{f}: {_q(v[f])}")
                first = False
    if data["stale"]:
        out.append("stale:")
        for slot, reason in data["stale"].items():
            out.append(f"  {slot}: {_q(reason)}")
    else:
        out.append("stale: {}")
    tmp = path.with_suffix(".yaml.tmp")
    tmp.write_text("\n".join(out) + "\n", encoding="utf-8")
    os.replace(tmp, path)


# --------------------------------------------------------------------------- slots

def _natural(s: str):
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", s)]


def slot_rank(slot: str):
    if slot.startswith("plan-"):
        return (SLOT_ORDER.index("plan-*"), _natural(slot))
    if slot in SLOT_ORDER:
        return (SLOT_ORDER.index(slot), [])
    return (len(SLOT_ORDER), _natural(slot))


def sorted_slots(slots) -> list:
    return sorted(slots, key=slot_rank)


def slot_label(slot: str) -> str:
    if slot.startswith("plan-"):
        return "Floor plan " + slot[5:]
    return {"site-plan": "Site plan", "parti": "Parti / concept", "section": "Section",
            "massing": "Massing / 3D", "elevation": "Elevation", "materials": "Materials",
            "key-view": "Key view"}.get(slot, slot.replace("-", " ").capitalize())


def check_slot(slot: str) -> None:
    if not re.fullmatch(r"[a-z0-9]+(-[A-Za-z0-9]+)*", slot):
        raise ToolError(f"bad slot key {slot!r}: use site-plan, parti, plan-<level>, section, massing, elevation, materials, key-view")
    if slot not in KNOWN_FIXED and not slot.startswith("plan-"):
        print(f"note: {slot!r} is not a standard slot key; it is added because you asked for it.", file=sys.stderr)


def current_index(versions: list):
    for i in range(len(versions) - 1, -1, -1):
        if versions[i]["status"] == "current":
            return i
    return None


def _sort_key(v):
    return v["date"]


# --------------------------------------------------------------------------- commands

def _sha(p: Path) -> str:
    h = hashlib.sha1()
    with open(p, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def newest_inbox(root: Path) -> Path:
    inbox = root / INBOX_DIR
    files = [p for p in inbox.glob("*") if p.is_file() and not p.name.startswith(".")] if inbox.is_dir() else []
    if not files:
        raise ToolError(f"{INBOX_DIR}/ is empty or missing in {root}")
    return max(files, key=lambda p: p.stat().st_mtime)


def _slug(name: str) -> str:
    s = re.sub(r"^\d{4}-\d{2}-\d{2}[_ -]*", "", name)
    s = re.sub(r"[^A-Za-z0-9._-]+", "-", s).strip("-.")
    return s or "drawing"


def _pdf_preview(pdf: Path) -> Path | None:
    try:
        import pymupdf  # type: ignore
    except ImportError:
        try:
            import fitz as pymupdf  # type: ignore
        except ImportError:
            return None
    doc = pymupdf.open(pdf)
    try:
        page = doc[0]
        zoom = min(2.0, 2400 / max(page.rect.width, page.rect.height))
        out = pdf.with_name(pdf.name + ".png")
        page.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom)).save(out)
        return out
    finally:
        doc.close()


def promote(root: Path, data: dict, src: Path, slot: str, why: str = "", decision: str = "",
            source: str = "", date: str = "") -> dict:
    check_slot(slot)
    src = src.resolve()
    if not src.is_file():
        raise ToolError(f"file not found: {src}")
    ext = src.suffix.lower()
    if ext not in IMAGE_EXT | FRAME_EXT:
        raise ToolError(f"{ext or 'no extension'} cannot be shown on the page; export PNG, JPG, SVG or PDF")
    date = date or dt.date.today().isoformat()
    try:
        dt.date.fromisoformat(date)
    except ValueError:
        raise ToolError(f"--date must be YYYY-MM-DD, got {date!r}")
    if decision and not re.fullmatch(r"D-?\d+[a-z]?", decision):
        raise ToolError(f"--decision should be a decision-log ID like D-12, got {decision!r}")

    versions = data["slots"].setdefault(slot, [])
    ci = current_index(versions)
    if ci is not None and _sha(root / versions[ci]["file"]) == _sha(src):
        raise ToolError(f"{src.name} is identical to the current {slot} version; nothing promoted")

    dest_dir = root / COPY_DIR / slot
    dest_dir.mkdir(parents=True, exist_ok=True)
    base = f"{date}_{_slug(src.stem)}"
    dest = dest_dir / f"{base}{ext}"
    k = 2
    while dest.exists():
        dest = dest_dir / f"{base}-{k}{ext}"
        k += 1
    shutil.copy2(src, dest)

    v = {"date": date, "file": dest.relative_to(root).as_posix(), "why": why, "decision": decision,
         "source": source, "status": "current"}
    if ext == ".pdf":
        prev = _pdf_preview(dest)
        if prev:
            v["preview"] = prev.relative_to(root).as_posix()
    if ext in {".html", ".htm"}:
        print("note: an HTML page is copied on its own; images it links to will not travel with it. "
              "A PNG capture is safer.", file=sys.stderr)

    newest_current = ci is None or date >= versions[ci]["date"]
    if newest_current:
        for old in versions:
            if old["status"] == "current":
                old["status"] = "superseded"
    else:  # backdated promote: slots in history, does not take over
        v["status"] = "superseded"
        print(f"note: {date} is older than the current {slot} version; added to history, not made current.",
              file=sys.stderr)
    versions.append(v)
    versions.sort(key=_sort_key)  # stable: same-day promotes keep promote order
    if newest_current:
        data["stale"].pop(slot, None)
    return v


def retire(data: dict, slot: str) -> tuple[dict, dict | None]:
    versions = data["slots"].get(slot) or []
    ci = current_index(versions)
    if ci is None:
        raise ToolError(f"{slot} has no current version to retire")
    versions[ci]["status"] = "retired"
    back = None
    for i in range(ci - 1, -1, -1):
        if versions[i]["status"] == "superseded":
            versions[i]["status"] = "current"
            back = versions[i]
            break
    return versions[ci], back


# --------------------------------------------------------------------------- page

PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Current Design — __TITLE__</title>
<style>
:root{--ink:#1d1d1b;--mute:#6b6b66;--line:#d9d6cf;--paper:#f6f4ef;--card:#fff;--warn:#b5541b;--ret:#8a2f2f}
*{box-sizing:border-box}
html,body{margin:0;background:var(--paper);color:var(--ink);
 font:15px/1.4 "Segoe UI",system-ui,-apple-system,Helvetica,Arial,sans-serif}
header{display:flex;gap:1.2em;align-items:baseline;flex-wrap:wrap;padding:14px 22px;border-bottom:1px solid var(--line)}
header h1{font-size:20px;margin:0;font-weight:600}
header .step{font-weight:600}
header .meta{color:var(--mute)}
main{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,560px),1fr));gap:18px;padding:18px 22px}
.slot{background:var(--card);border:1px solid var(--line);border-radius:6px;display:flex;flex-direction:column;outline:none}
.slot:focus-visible,.slot.active{border-color:var(--ink)}
.slot h2{font-size:14px;letter-spacing:.04em;text-transform:uppercase;margin:0;padding:10px 12px 6px;display:flex;gap:.6em;align-items:center}
.badge{font-size:11px;letter-spacing:.03em;padding:1px 7px;border-radius:9px;text-transform:none;font-weight:600}
.badge.stale{background:var(--warn);color:#fff}
.badge.retired{background:var(--ret);color:#fff}
.badge.old{background:var(--line);color:var(--ink)}
.view{height:62vh;min-height:300px;display:flex;align-items:center;justify-content:center;background:#fbfaf7;
 border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.view img{width:100%;height:100%;object-fit:contain;display:block;cursor:zoom-in}
.view iframe{width:100%;height:100%;border:0}
.view.dim img,.view.dim iframe{opacity:.55}
.bar{display:flex;align-items:center;gap:10px;padding:8px 12px}
.bar button{font:inherit;font-size:18px;line-height:1;width:34px;height:30px;border:1px solid var(--line);background:#fff;border-radius:4px;cursor:pointer}
.bar button:disabled{opacity:.35;cursor:default}
.count{min-width:5.5em;text-align:center;color:var(--mute);cursor:pointer}
.cap{flex:1;min-width:0}
.cap .date{font-weight:600}
.cap .why{color:var(--ink)}
.cap .src{color:var(--mute);font-size:13px}
.stale-note{color:var(--warn);font-size:13px;padding:0 12px 8px}
.empty{padding:40px 22px;color:var(--mute)}
</style>
</head>
<body>
<header>
 <h1>__PROJECT__</h1>
 <span class="step">__STEP__</span>
 <span class="meta">updated __UPDATED__</span>
</header>
<main id="grid"></main>
<script id="data" type="application/json">__DATA__</script>
<script>
(function(){
 var D=JSON.parse(document.getElementById('data').textContent);
 var grid=document.getElementById('grid'), slots=[], active=null;
 if(!D.slots.length){grid.outerHTML='<p class="empty">Nothing promoted yet.</p>';return;}
 function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e;}
 D.slots.forEach(function(s){
  var card=el('section','slot');card.tabIndex=0;card.dataset.slot=s.key;
  var h=el('h2',null,s.label);card.appendChild(h);
  var mark=el('span','badge');h.appendChild(mark);
  if(s.stale){var sb=el('span','badge stale','stale');sb.title=s.stale;h.appendChild(sb);}
  var view=el('div','view');card.appendChild(view);
  var bar=el('div','bar');
  var prev=el('button',null,'\\u2039'),next=el('button',null,'\\u203a');
  prev.title='Earlier (\\u2190)';next.title='Later (\\u2192)';
  var count=el('span','count');count.title='Back to current';
  var cap=el('div','cap');
  bar.appendChild(prev);bar.appendChild(count);bar.appendChild(next);bar.appendChild(cap);card.appendChild(bar);
  if(s.stale)card.appendChild(el('div','stale-note','Stale: '+s.stale));
  var st={s:s,i:s.current,card:card,view:view,mark:mark,prev:prev,next:next,count:count,cap:cap};
  prev.onclick=function(){go(st,-1)};next.onclick=function(){go(st,1)};
  count.onclick=function(){st.i=s.current;draw(st)};
  card.addEventListener('focus',function(){setActive(st)});
  card.addEventListener('mouseenter',function(){setActive(st)});
  slots.push(st);grid.appendChild(card);draw(st);
 });
 function setActive(st){if(active)active.card.classList.remove('active');active=st;st.card.classList.add('active');}
 function go(st,d){var j=st.i+d;if(j<0||j>=st.s.versions.length)return;st.i=j;draw(st);}
 function draw(st){
  var v=st.s.versions[st.i],n=st.s.versions.length,src=v.preview||v.file;
  st.view.innerHTML='';st.view.classList.toggle('dim',v.status!=='current');
  if(/\\.(pdf|html?)$/i.test(src)){var f=el('iframe');f.src=src;f.title=st.s.label;st.view.appendChild(f);}
  else{var im=el('img');im.src=src;im.alt=st.s.label+' '+v.date;im.onclick=function(){window.open(v.file,'_blank')};st.view.appendChild(im);}
  st.count.textContent=(st.i+1)+' of '+n;
  st.prev.disabled=st.i===0;st.next.disabled=st.i===n-1;
  st.mark.className='badge'+(v.status==='retired'?' retired':v.status==='superseded'?' old':'');
  st.mark.textContent=v.status==='current'?'':v.status==='retired'?'retired':'earlier';
  st.mark.style.display=v.status==='current'?'none':'';
  st.cap.innerHTML='';
  st.cap.appendChild(el('span','date',v.date));
  if(v.why){st.cap.appendChild(document.createTextNode(' \\u00b7 '));st.cap.appendChild(el('span','why',v.why));}
  var bits=[v.decision,v.source].filter(Boolean);
  if(bits.length){st.cap.appendChild(el('div','src',bits.join(' \\u00b7 ')));}
 }
 document.addEventListener('keydown',function(e){
  if(!active)setActive(slots[0]);
  if(e.key==='ArrowLeft'){go(active,-1);e.preventDefault();}
  else if(e.key==='ArrowRight'){go(active,1);e.preventDefault();}
 });
})();
</script>
</body>
</html>
"""


def page_data(data: dict) -> dict:
    out = []
    for slot in sorted_slots(data["slots"]):
        versions = data["slots"][slot]
        ci = current_index(versions)
        if ci is None:  # empty, or every version retired: hidden
            continue
        out.append({"key": slot, "label": slot_label(slot), "current": ci, "stale": data["stale"].get(slot, ""),
                    "versions": [{k: v.get(k, "") for k in FIELDS} for v in versions]})
    return {"slots": out}


def render(root: Path, data: dict) -> Path:
    step = str(data.get("step", "F"))
    step_txt = f"Step {step} · {STEP_NAMES[step]}" if step in STEP_NAMES and not step.startswith(("F", "G")) \
        else STEP_NAMES.get(step, f"Step {step}")
    blob = json.dumps(page_data(data), ensure_ascii=False).replace("</", "<\\/")
    doc = (PAGE.replace("__TITLE__", html.escape(data["project"]))
               .replace("__PROJECT__", html.escape(data["project"]))
               .replace("__STEP__", html.escape(step_txt))
               .replace("__UPDATED__", dt.datetime.now().strftime("%Y-%m-%d %H:%M"))
               .replace("__DATA__", blob))
    page = root / PAGE_NAME
    tmp = page.with_suffix(".html.tmp")
    tmp.write_text(doc, encoding="utf-8")
    os.replace(tmp, page)
    return page


def show(data: dict) -> str:
    lines = [f"{data['project']} · step {data['step']}"]
    for slot in sorted_slots(data["slots"]):
        vs = data["slots"][slot]
        ci = current_index(vs)
        cur = f"{vs[ci]['date']} {Path(vs[ci]['file']).name}" if ci is not None else "(none current)"
        stale = "  [stale]" if slot in data["stale"] else ""
        lines.append(f"  {slot:<12} {len(vs)} version(s); current: {cur}{stale}")
    return "\n".join(lines)


# --------------------------------------------------------------------------- cli

def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Current Design page: promote, retire, stale, regen, show.")
    ap.add_argument("--project", default=".", help="project root (default: current folder)")
    ap.add_argument("--step", help="set the step shown in the header (F, 1, 2, G1, 3 ... 7)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("promote", help="register a new current version of a slot")
    p.add_argument("file", nargs="?", help="image or PDF to promote (omit with --inbox)")
    p.add_argument("--inbox", action="store_true", help="use the newest file in _inbox/")
    p.add_argument("--slot", required=True)
    p.add_argument("--why", default="")
    p.add_argument("--decision", default="")
    p.add_argument("--source", default="")
    p.add_argument("--date", default="", help="YYYY-MM-DD; default today (use for backfill)")
    r = sub.add_parser("retire", help="withdraw the current version; the one before becomes current")
    r.add_argument("slot")
    s = sub.add_parser("stale", help="mark or clear the stale badge on a slot")
    s.add_argument("slot")
    g = s.add_mutually_exclusive_group(required=True)
    g.add_argument("--reason")
    g.add_argument("--clear", action="store_true")
    sub.add_parser("regen", help="rebuild the page")
    sub.add_parser("show", help="print slot status")
    a = ap.parse_args(argv)

    root = Path(a.project).resolve()
    if not root.is_dir():
        raise ToolError(f"project folder not found: {root}")
    ypath = root / YAML_NAME
    data = load(ypath)
    if a.step:
        if a.step not in STEP_NAMES:
            raise ToolError(f"--step must be one of {', '.join(STEP_NAMES)}")
        data["step"] = a.step

    if a.cmd == "promote":
        if bool(a.file) == a.inbox:
            raise ToolError("give a file or --inbox (not both)")
        src = newest_inbox(root) if a.inbox else Path(a.file)
        v = promote(root, data, src, a.slot, a.why, a.decision, a.source, a.date)
        print(f"promoted {src.name} -> {v['file']} ({a.slot}, {v['status']})")
    elif a.cmd == "retire":
        gone, back = retire(data, a.slot)
        print(f"retired {gone['file']}; " + (f"current is now {back['file']}" if back else f"{a.slot} has no current version (hidden)"))
    elif a.cmd == "stale":
        if a.clear:
            data["stale"].pop(a.slot, None)
        else:
            if a.slot not in data["slots"]:
                raise ToolError(f"no slot {a.slot!r}")
            data["stale"][a.slot] = a.reason
    elif a.cmd == "show":
        print(show(data))
        return 0

    dump(data, ypath)
    page = render(root, data)
    print(page.as_uri())
    try:  # WP6: keep the Project page (Quick view tab = this page) in step; never fail a promote over it
        import project
        proj = project.rebuild(root)
        if proj:
            print(proj.as_uri())
    except Exception as e:  # noqa: BLE001
        print(f"note: Project page not rebuilt ({e.__class__.__name__}: {e}); run tools/project.py", file=sys.stderr)
    return 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    try:
        sys.exit(main())
    except ToolError as e:
        print(f"current.py: {e}", file=sys.stderr)
        sys.exit(2)
