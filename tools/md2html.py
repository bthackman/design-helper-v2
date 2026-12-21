"""md2html.py: render a spine markdown file as a readable HTML page and open it.

Usage:  python md2html.py <file.md> [--no-open]
Writes <file>.html next to the .md. No dependencies (stdlib only).
Handles what the spine uses: headings, paragraphs, bullets (nested), tables, **bold**, *italic*,
`code`, [links](url). Table cells that are exactly ✓ / ~ / ✗ get coloured.
"""
import html, re, sys, webbrowser
from pathlib import Path

def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![*\w])\*([^*]+)\*(?!\w)", r"<em>\1</em>", t)
    t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', t)
    return t

def cell(c, tag):
    c = c.strip()
    cls = {"✓": "yes", "~": "mid", "✗": "no"}.get(c)
    attr = f' class="{cls}"' if cls else ""
    return f"<{tag}{attr}>{inline(c)}</{tag}>"

def split_row(line):
    return [c for c in line.strip().strip("|").split("|")]

def convert(md):
    out, lines, i = [], md.splitlines(), 0
    while i < len(lines):
        ln = lines[i]
        if not ln.strip():
            i += 1; continue
        m = re.match(r"^(#{1,6})\s+(.*)", ln)
        if m:
            n = len(m.group(1)); out.append(f"<h{n}>{inline(m.group(2))}</h{n}>"); i += 1; continue
        if ln.lstrip().startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|[\s:|-]+\|\s*$", lines[i + 1]):
            head = split_row(ln); i += 2
            rows = []
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                rows.append(split_row(lines[i])); i += 1
            t = ["<div class='tw'><table><thead><tr>" + "".join(cell(c, "th") for c in head) + "</tr></thead><tbody>"]
            for r in rows:
                group = all(not c.strip() for c in r[1:]) and r[0].strip().startswith("**")
                t.append(f"<tr{' class=grp' if group else ''}>" + "".join(cell(c, "td") for c in r) + "</tr>")
            out.append("".join(t) + "</tbody></table></div>"); continue
        if re.match(r"^\s*([-*]|\d+\.)\s+", ln):
            stack = []  # (indent, tag)
            while i < len(lines) and re.match(r"^\s*([-*]|\d+\.)\s+", lines[i]):
                mm = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)", lines[i])
                ind, tag = len(mm.group(1)), ("ol" if mm.group(2)[0].isdigit() else "ul")
                if not stack or ind > stack[-1][0]:
                    out.append(f"<{tag}>"); stack.append((ind, tag))
                else:
                    while len(stack) > 1 and ind < stack[-1][0]:
                        out.append(f"</li></{stack.pop()[1]}>")
                    out.append("</li>")
                out.append(f"<li>{inline(mm.group(3))}"); i += 1
            while stack:
                out.append(f"</li></{stack.pop()[1]}>")
            continue
        para = [ln]; i += 1
        while i < len(lines) and lines[i].strip() and not re.match(r"^(#|\s*\||\s*([-*]|\d+\.)\s)", lines[i]):
            para.append(lines[i]); i += 1
        out.append("<p>" + inline(" ".join(para)) + "</p>")
    return "\n".join(out)

CSS = """
:root{--bg:#f6f3ec;--fg:#22251f;--mute:#6b6f63;--line:#d9d4c7;--card:#fffdf8;
--yes:#d8ead0;--yesf:#2f5d23;--mid:#f3e6c2;--midf:#7a5a12;--no:#f2d4cc;--nof:#8a2e1c;--grp:#ebe6da}
@media (prefers-color-scheme:dark){:root{--bg:#1b1d19;--fg:#e8e6df;--mute:#a3a69b;--line:#3a3d35;--card:#23261f;
--yes:#2c4425;--yesf:#bfe3b0;--mid:#4a3f1f;--midf:#f0d590;--no:#4d2a22;--nof:#f3b7a8;--grp:#2c2f28}}
body{background:var(--bg);color:var(--fg);font:15px/1.55 "Segoe UI",system-ui,sans-serif;margin:0}
main{max-width:1100px;margin:0 auto;padding:28px 16px 80px}
h1{font-size:26px;margin:0 0 6px}h2{font-size:19px;margin:34px 0 10px;border-bottom:1px solid var(--line);padding-bottom:4px}
h3{font-size:16px;margin:22px 0 8px}p,li{max-width:80ch}code{background:var(--grp);padding:1px 5px;border-radius:4px;font-size:13px}
a{color:inherit}.tw{overflow-x:auto;margin:12px 0}
table{border-collapse:collapse;background:var(--card);font-size:14px;min-width:100%}
th,td{border:1px solid var(--line);padding:6px 9px;text-align:left;vertical-align:top}
th{background:var(--grp);font-weight:600}
td.yes,td.mid,td.no,th.yes{text-align:center;font-weight:700;width:90px}
td.yes{background:var(--yes);color:var(--yesf)}td.mid{background:var(--mid);color:var(--midf)}td.no{background:var(--no);color:var(--nof)}
tr.grp td{background:var(--grp)}
"""

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    src = Path(args[0]); md = src.read_text(encoding="utf-8")
    title = next((l.lstrip("# ").strip() for l in md.splitlines() if l.startswith("# ")), src.stem)
    doc = f"<!doctype html><html lang=en><head><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'><title>{html.escape(title)}</title><style>{CSS}</style></head><body><main>{convert(md)}</main></body></html>"
    dst = src.with_suffix(".html"); dst.write_text(doc, encoding="utf-8")
    print(dst)
    if "--no-open" not in sys.argv:
        webbrowser.open(dst.resolve().as_uri())

if __name__ == "__main__":
    main()
