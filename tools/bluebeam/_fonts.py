"""Template fonts and Bluebeam proofs for the deck exporters (from RAIC400 build_1012.py, 2026-10-12).

Only the parts the two exporters use are kept: the font table (FF, FONT), fonts_of, wrap and proof.
The fonts folder is no longer hardcoded: call load(dir), or let find_dir() read --fonts, the DPT_FONTS
environment variable, or "fontsDir" in the tool's config.local.json.
"""
import json, os, re
from pathlib import Path
import pymupdf

PH = 792
FF = {"bcm": "BarlowCondensed-Medium.ttf", "bcs": "BarlowCondensed-SemiBold.ttf", "bcb": "BarlowCondensed-Bold.ttf",
      "ssr": "SourceSerif4-Regular.ttf", "ssi": "SourceSerif4-It.ttf", "sss": "SourceSerif4-Semibold.ttf"}
FONTS = None
FONT = {}
doc = None


def find_dir(arg=None):
    """--fonts argument, then DPT_FONTS, then config.local.json "fontsDir" (env vars like %OneDrive% expand)."""
    val = arg or os.environ.get("DPT_FONTS")
    if not val:
        cfg = Path(__file__).resolve().parents[2] / "config.local.json"
        if cfg.exists():
            val = json.loads(cfg.read_text(encoding="utf-8")).get("fontsDir")
    if not val:
        raise SystemExit("fonts folder not set: pass --fonts DIR, set DPT_FONTS, or add \"fontsDir\" to config.local.json "
                         f"(needs {', '.join(FF.values())})")
    p = Path(os.path.expandvars(val))
    missing = [f for f in FF.values() if not (p / f).is_file()]
    if missing:
        raise SystemExit(f"fonts folder {p} is missing: {', '.join(missing)}")
    return p


def load(fonts_dir):
    global FONTS
    FONTS = Path(fonts_dir)
    FONT.clear()
    FONT.update({k: pymupdf.Font(fontfile=str(FONTS / f)) for k, f in FF.items()})


def fonts_of(ds):
    size = float(re.search(r"([\d.]+)pt", ds).group(1))
    if "Source Serif 4 Semibold" in ds: k = "sss"
    elif "Source Serif" in ds: k = "ssi" if "italic" in ds else "ssr"
    elif "SemiBold" in ds: k = "bcs"
    elif "Medium" in ds: k = "bcm"
    else: k = "bcb"
    return k, size


def wrap(s, key, size, width):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if cur and FONT[key].text_length(t, size) > width:
            lines.append(cur); cur = w
        else:
            cur = t
    return lines + ([cur] if cur else [])


# ------------------------------------------------------------------ proofs
def proof(path, outdir):
    d = pymupdf.open(path)
    outdir = Path(outdir); outdir.mkdir(exist_ok=True)
    TODO = {}
    for k, p in enumerate(d, 1):
        todo = TODO[k] = []
        for a in list(p.annots()):
            apn = d.xref_get_key(a.xref, "AP/N")[1]
            if apn not in ("null", "") and d.xref_get_key(a.xref, "AP")[1] != "null":
                continue
            if a.type[1] == "FreeText":
                todo.append((pymupdf.Rect(a.rect), a.info.get("content", ""), d.xref_get_key(a.xref, "DS")[1]))
                p.delete_annot(a)
            elif a.type[1] == "Line":
                L = [float(v) for v in d.xref_get_key(a.xref, "L")[1].strip("[]").split()]
                p.draw_line((L[0], PH - L[1]), (L[2], PH - L[3]), color=a.colors["stroke"], width=a.border["width"])
    from PIL import Image
    ov = pymupdf.open()
    for k, p in enumerate(d, 1):
        todo = TODO[k]
        q = ov.new_page(width=p.rect.width, height=p.rect.height)
        for kk, f in FF.items():
            q.insert_font(fontname=kk, fontfile=str(FONTS / f))
        for r, c, ds in todo:
            key, sz = fonts_of(ds)
            col = re.search(r"color:\s*(#[0-9A-Fa-f]{6})", ds)
            col = tuple(int(col.group(1)[i:i + 2], 16) / 255 for i in (1, 3, 5)) if col else (0, 0, 0)
            m = re.search(r"line-height:\s*([\d.]+)pt", ds)
            lead = float(m.group(1)) if m else 1.2 * sz
            al = "right" if "right" in ds else "center" if "center" in ds else "left"
            y = r.y0 + 5 + sz
            for para_ in c.replace("\ufffd", "·").split("\r"):
                for ln in (wrap(para_, key, sz, r.width - 10) or [""]):
                    w = FONT[key].text_length(ln, sz)
                    x = {"left": r.x0 + 5, "right": r.x1 - 5 - w, "center": (r.x0 + r.x1 - w) / 2}[al]
                    if ln:
                        q.insert_text((x, y), ln, fontname=key, fontsize=sz, color=col)
                    if y > r.y1 + 1:     # overflow marker
                        q.draw_rect(pymupdf.Rect(r.x0, r.y0, r.x1, r.y1), color=(1, 0, 1), width=1)
                    y += lead
        base = Image.frombytes("RGB", *(lambda m: ((m.width, m.height), m.samples))(p.get_pixmap(dpi=100)))
        top = q.get_pixmap(dpi=100, alpha=True)
        top = Image.frombytes("RGBA", (top.width, top.height), top.samples)
        base.paste(top, (0, 0), top)
        base.save(outdir / f"p{k:02d}.png")
    print("proofs in", outdir)
