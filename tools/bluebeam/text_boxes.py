"""HTML deck -> editable 11x17 Bluebeam PDF: picture + text boxes (RAIC400 midterm exporter, 2026-11-01).

Each HTML sheet (1224 x 792 px = 11x17 in points, 1:1) becomes one PDF page:
  - the page itself: a screenshot of the sheet with every word hidden (drawings, photos, rules, logo, colours);
    text that is part of a drawing (inside an SVG or baked into an image) stays in the picture;
  - every word on top as a Bluebeam Text Box (FreeText with DS + RC, null appearance so Bluebeam rebuilds it),
    in the template's fonts (Barlow Condensed / Source Serif 4), one box per paragraph, broken at the same
    lines as the HTML so Bluebeam does not re-wrap.
Styles follow the designer's master template DS strings (RAIC400: 2026-10-19 Presentation.pdf, page 20).
The deck's sheets are `section.sheet` elements, 1224 x 792 px.

    python text_boxes.py DECK.html OUT.pdf [--fonts DIR] [--author NAME] [--proof DIR]
        --fonts   template fonts folder (else DPT_FONTS or "fontsDir" in config.local.json)
        --author  markup author shown in Bluebeam (default: your login name)
        --proof   also write PNG proofs with the text drawn in, to check wrapping
Copied into tools/ unchanged in WP4 (2026-12-18) except: paths and author from arguments, fonts from _fonts.py.
"""
import argparse, getpass, io, re, sys, json
from pathlib import Path
import pymupdf
from PIL import Image
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
DECK = None            # set by main(): the deck HTML
OUT = None             # set by main(): the output PDF
AUTHOR = getpass.getuser()
sys.path.insert(0, str(HERE))
import _fonts as B   # noqa: E402  (fonts, wrap, proof)

SCALE = 2.2            # background at ~160 dpi (email size)
JPEG_Q = 80
INSET_X, INSET_TOP, INSET_BOT = 4.0, 4.0, 5.0

GRAB = r"""
(sec) => {
  const out = [], S = sec.getBoundingClientRect(), ids = new Map();
  const bid = el => { if (!ids.has(el)) ids.set(el, ids.size); return ids.get(el); };
  const hex = c => { const m = c.match(/[\d.]+/g); return m ? '#' + m.slice(0,3).map(v => (+v).toString(16).padStart(2,'0')).join('') : '#000000'; };
  const w = document.createTreeWalker(sec, NodeFilter.SHOW_TEXT);
  const r = document.createRange();
  let n;
  while ((n = w.nextNode())) {
    if (!n.nodeValue.trim()) continue;
    const el = n.parentElement;
    if (el.closest('svg') || el.closest('script,style')) continue;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none') continue;
    let b = el;
    while (b !== sec && getComputedStyle(b).display.startsWith('inline')) b = b.parentElement;
    const bs = getComputedStyle(b);
    const up = cs.textTransform === 'uppercase';
    const st = {fam: cs.fontFamily, wt: +cs.fontWeight, it: cs.fontStyle === 'italic', size: parseFloat(cs.fontSize),
                col: hex(cs.color), al: bs.textAlign, lh: cs.lineHeight, block: bid(b)};
    const t = n.nodeValue;
    let cur = null;
    for (let i = 0; i < t.length; i++) {
      r.setStart(n, i); r.setEnd(n, i + 1);
      const q = r.getClientRects()[0];
      let ch = t[i];
      if (/\s/.test(ch)) { if (cur && !cur.t.endsWith(' ')) cur.t += ' '; continue; }
      if (!q || q.width === 0) continue;
      if (!cur || Math.abs(q.top - cur.top) > q.height * 0.5) {
        if (cur) out.push(cur);
        cur = Object.assign({t: '', top: q.top - S.top, bot: q.bottom - S.top, x0: q.left - S.left, x1: q.right - S.left}, st);
        cur.top = q.top - S.top;
      }
      cur.t += up ? ch.toUpperCase() : ch;
      cur.x1 = Math.max(cur.x1, q.right - S.left); cur.x0 = Math.min(cur.x0, q.left - S.left);
      cur.bot = Math.max(cur.bot, q.bottom - S.top);
    }
    if (cur) out.push(cur);
  }
  return out;
}
"""

HIDE = """section.sheet *{-webkit-text-fill-color:transparent !important;text-shadow:none !important}
section.sheet svg, section.sheet svg *{-webkit-text-fill-color:initial !important}"""


# ---------------------------------------------------------------- fonts
def face(run):
    """(DS font phrase, RC span css, build_1012 font key) for a run's computed style."""
    fam, wt, it, sz = run["fam"], run["wt"], run["it"], run["size"]
    if "Barlow" in fam:
        if wt >= 700:
            return f"bold 'Barlow Condensed' {sz:g}pt", f"font-family:'Barlow Condensed';font-weight:bold", "bcb"
        if wt >= 600:
            return f"'Barlow Condensed SemiBold' {sz:g}pt", "font-family:'Barlow Condensed SemiBold'", "bcs"
        return f"'Barlow Condensed Medium' {sz:g}pt", "font-family:'Barlow Condensed Medium'", "bcm"
    if wt >= 600:
        return f"'Source Serif 4 Semibold' {sz:g}pt", "font-family:'Source Serif 4 Semibold'", "sss"
    if it:
        return f"italic 'Source Serif 4' {sz:g}pt", "font-family:'Source Serif 4';font-style:italic", "ssi"
    return f"'Source Serif 4' {sz:g}pt", "font-family:'Source Serif 4'", "ssr"


def skey(run):
    return (face(run)[0], run["col"])


# ---------------------------------------------------------------- runs -> boxes
def boxes(runs):
    """Group runs by block, then by line; split a block where the line pitch jumps (text around child blocks)."""
    by = {}
    for r in runs:
        by.setdefault(r["block"], []).append(r)
    out = []
    for rs in by.values():
        for r in rs:   # group on the baseline, not the box middle: mixed sizes on one line (SHEET 01/29)
            k = face(r)[2]; asc, desc = B.FONT[k].ascender, -B.FONT[k].descender
            r["base"] = r["top"] + (r["bot"] - r["top"]) * asc / (asc + desc)
        rs.sort(key=lambda r: (round(r["base"]), r["x0"]))
        lines = []
        for r in rs:
            if lines and abs(r["base"] - lines[-1]["base"]) < 3:
                lines[-1]["runs"].append(r)
            else:
                lines.append({"base": r["base"], "runs": [r]})
        for L in lines:
            L["runs"].sort(key=lambda r: r["x0"])
            L["top"] = L["base"]
            L["x0"] = min(r["x0"] for r in L["runs"]); L["x1"] = max(r["x1"] for r in L["runs"])
        groups, g = [], [lines[0]]
        for a, b in zip(lines, lines[1:]):
            pitch = b["top"] - a["top"]
            big = max(r["size"] for r in a["runs"] + b["runs"])
            if pitch > big * 2.0 or pitch < 0:
                groups.append(g); g = [b]
            else:
                g.append(b)
        groups.append(g)
        for g in groups:   # a one-line box with mixed styles (SHEET 01/29, FLOOR PLAN | ...): one box per style
            if len(g) == 1 and len({skey(r) for r in g[0]["runs"]}) > 1:
                cur = []
                for r in g[0]["runs"] + [None]:
                    if cur and (r is None or skey(r) != skey(cur[-1])):
                        out.append([{"base": g[0]["base"], "top": g[0]["base"], "runs": cur,
                                     "x0": min(q["x0"] for q in cur), "x1": max(q["x1"] for q in cur)}])
                        cur = []
                    if r is not None: cur.append(r)
            else:
                out.append(g)
    return out


def main_run(lines):
    """The style that carries most characters: the box's DS."""
    cnt = {}
    for L in lines:
        for r in L["runs"]:
            cnt[skey(r)] = cnt.get(skey(r), 0) + len(r["t"])
    k = max(cnt, key=cnt.get)
    return next(r for L in lines for r in L["runs"] if skey(r) == k)


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def add_box(doc, page, lines):
    m = main_run(lines)
    k = face(m)[2]
    asc, desc = B.FONT[k].ascender, -B.FONT[k].descender
    sz = m["size"]
    if len(lines) > 1:
        lh = (lines[-1]["top"] - lines[0]["top"]) / (len(lines) - 1)
    else:
        lh = float(m["lh"][:-2]) if m["lh"].endswith("px") else 1.2 * sz
        lh = max(lh, sz * 1.0)
    al = m["al"] if m["al"] in ("center", "right") else "left"
    if al == "start": al = "left"
    # baseline of the first line: content-area top + ascent (the browser's char rect is ascent+descent tall)
    base0 = lines[0]["base"]
    y0 = base0 - INSET_TOP - asc * sz
    y1 = y0 + INSET_TOP + asc * sz + (len(lines) - 1) * lh + desc * sz + INSET_BOT
    x0 = min(L["x0"] for L in lines) - INSET_X
    x1 = max(L["x1"] for L in lines) + INSET_X
    slack = max(12, 0.08 * (x1 - x0))   # Bluebeam's own metrics differ a little (no letter-spacing): never re-wrap
    if al == "left": x1 += slack
    elif al == "right": x0 -= slack
    else: x0 -= slack / 2; x1 += slack / 2
    ds = f"font: {face(m)[0]}; text-align:{al}; line-height:{lh:.2f}pt; color:{m['col'].upper()}"
    html, plain = [], []
    for L in lines:
        parts, s = [], ""
        for i, r in enumerate(L["runs"]):
            t = r["t"] if i else r["t"].lstrip()
            if i == len(L["runs"]) - 1: t = t.rstrip()
            if i and not parts[-1][1].endswith(" ") and not t.startswith(" ") and r["x0"] - L["runs"][i - 1]["x1"] > r["size"] * 0.2:
                t = " " + t
            parts.append((r, t))
        inner = ""
        for r, t in parts:
            if skey(r) == skey(m):
                inner += esc(t)
            else:
                css = face(r)[1] + f";font-size:{r['size']:g}pt;color:{r['col'].upper()}"
                inner += f'<span style="{css}">{esc(t)}</span>'
        html.append(f"<p>{inner or '&#160;'}</p>")
        plain.append("".join(t for _, t in parts))
    rc = ('<?xml version="1.0"?><body xmlns="http://www.w3.org/1999/xhtml" '
          'xmlns:xfa="http://www.xfa.org/schema/xfa-data/1.0/" xfa:contentType="text/html" '
          f'xfa:APIVersion="BluebeamPDFRevu:2018" xfa:spec="2.2.0" style="{ds}">{"".join(html)}</body>')
    a = page.add_freetext_annot(pymupdf.Rect(x0, y0, x1, y1), "x", fontsize=10, fontname="helv", border_width=0)
    a.set_info(title=AUTHOR, subject="Text Box", content=plain[0][:40])
    a.update()
    doc.xref_set_key(a.xref, "DS", pymupdf.get_pdf_str(ds))
    doc.xref_set_key(a.xref, "RC", pymupdf.get_pdf_str(rc))
    doc.xref_set_key(a.xref, "Contents", pymupdf.get_pdf_str("\r".join(plain)))
    doc.xref_set_key(a.xref, "AP", "null")
    return a


# ---------------------------------------------------------------- build
def build():
    doc = pymupdf.open()
    B.doc = doc
    report = []
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        pg = br.new_page(viewport={"width": 1400, "height": 900}, device_scale_factor=SCALE)
        pg.goto(DECK.resolve().as_uri())
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(1500)
        secs = pg.locator("section.sheet")
        n = secs.count()
        allruns = [secs.nth(i).evaluate(GRAB) for i in range(n)]
        pg.add_style_tag(content=HIDE)
        pg.wait_for_timeout(300)
        for i in range(n):
            png = secs.nth(i).screenshot()
            im = Image.open(io.BytesIO(png)).convert("RGB")
            buf = io.BytesIO(); im.save(buf, "JPEG", quality=JPEG_Q, optimize=True)
            page = doc.new_page(width=1224, height=792)
            page.insert_image(page.rect, stream=buf.getvalue())
            nb = 0
            for lines in boxes(allruns[i]):
                add_box(doc, page, lines); nb += 1
            report.append((i + 1, nb))
        br.close()
    doc.save(OUT, garbage=2, deflate=True)
    print("saved", OUT, len(doc), "pages,", sum(b for _, b in report), "text boxes,", f"{OUT.stat().st_size / 1e6:.1f} MB")
    return report


def main(argv=None):
    global DECK, OUT, AUTHOR
    ap = argparse.ArgumentParser(description="HTML deck -> editable 11x17 Bluebeam PDF (picture + text boxes)")
    ap.add_argument("deck"); ap.add_argument("out")
    ap.add_argument("--fonts"); ap.add_argument("--author", default=AUTHOR); ap.add_argument("--proof")
    a = ap.parse_args(argv)
    DECK, OUT, AUTHOR = Path(a.deck).resolve(), Path(a.out).resolve(), a.author
    B.load(B.find_dir(a.fonts))
    build()
    if a.proof:
        B.proof(str(OUT), a.proof)


if __name__ == "__main__":
    main()
