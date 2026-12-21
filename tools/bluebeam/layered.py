"""HTML deck -> editable 11x17 Bluebeam PDF in layers (RAIC400 final exporter, 2026-12-13). Flatten it in
Bluebeam yourself for a submission.

Built on text_boxes.py (the midterm exporter: its text-box code is reused as is). Each HTML sheet (1224 x 792 px = 11x17 in points, 1:1) becomes one PDF page in three layers:
  1. the sheet furniture: a screenshot with every word AND every image hidden (paper, rules, logo, colours);
  2. every image as its own PDF image object, at the size and crop it shows on the sheet (object-fit
     contain / cover / object-position followed), from the deck's own web/ copy, so it can be moved or swapped
     in Bluebeam. Full-bleed sheets (.wfull, .finp) carry a dark gradient over the picture for the white
     header: there the image is a screenshot of that area with the text hidden, so the gradient comes with it;
  3. every word on top as a Bluebeam Text Box (FreeText, DS + RC, Bluebeam rebuilds the appearance), in the
     template fonts. Text inside drawings (SVG, or baked into a picture) stays in the picture.

    python layered.py DECK.html OUT.pdf [--fonts DIR] [--author NAME]
Images are read from the deck's own relative paths. Launches Edge (channel msedge), as the original did.
Copied into tools/ unchanged in WP4 (2026-12-18) except: paths and author from arguments.
"""
import argparse, io, sys
from pathlib import Path
import pymupdf
from PIL import Image
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
DECK = None            # set by main(): the deck HTML
OUT = None             # set by main(): the output PDF
sys.path.insert(0, str(HERE))
import text_boxes as M   # noqa: E402  (GRAB, HIDE, boxes, add_box, and the fonts through it)

SCALE = 2.2            # furniture layer, ~160 dpi
BLEED_SCALE = 2.5      # full-bleed pictures taken as screenshots
JPEG_Q = 85

IMGS = r"""
(sec) => {
  const S = sec.getBoundingClientRect(), out = [];
  for (const im of sec.querySelectorAll('img')) {
    const cs = getComputedStyle(im);
    if (cs.visibility === 'hidden' || cs.display === 'none') continue;
    const r = im.getBoundingClientRect();
    if (r.width < 2 || r.height < 2 || !im.naturalWidth) continue;
    const nw = im.naturalWidth, nh = im.naturalHeight;
    const pl = parseFloat(cs.paddingLeft) + parseFloat(cs.borderLeftWidth), pt = parseFloat(cs.paddingTop) + parseFloat(cs.borderTopWidth);
    const bw = im.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight);
    const bh = im.clientHeight - parseFloat(cs.paddingTop) - parseFloat(cs.paddingBottom);
    const bx = r.left - S.left + pl, by = r.top - S.top + pt;
    const fit = cs.objectFit;
    const [px, py] = cs.objectPosition.split(' ').map(v => v.endsWith('%') ? parseFloat(v) / 100 : 0.5);
    let sx, sy;
    if (fit === 'contain' || fit === 'scale-down') { sx = sy = Math.min(bw / nw, bh / nh); if (fit === 'scale-down') sx = sy = Math.min(1, sx); }
    else if (fit === 'cover') sx = sy = Math.max(bw / nw, bh / nh);
    else if (fit === 'none') sx = sy = 1;
    else { sx = bw / nw; sy = bh / nh; }
    const dw = nw * sx, dh = nh * sy, dx = bx + (bw - dw) * px, dy = by + (bh - dh) * py;
    // visible part: the drawn picture clipped to its box and to the sheet
    const vx0 = Math.max(dx, bx, 0), vy0 = Math.max(dy, by, 0);
    const vx1 = Math.min(dx + dw, bx + bw, S.width), vy1 = Math.min(dy + dh, by + bh, S.height);
    if (vx1 - vx0 < 1 || vy1 - vy0 < 1) continue;
    const bleed = !!im.closest('.wfull, .finp');
    out.push({src: im.getAttribute('src'), bleed, rect: [vx0, vy0, vx1, vy1],
              crop: [(vx0 - dx) / sx, (vy0 - dy) / sy, (vx1 - dx) / sx, (vy1 - dy) / sy]});
  }
  return out;
}
"""
HIDE_IMG = "section.sheet img{visibility:hidden !important}"


def jpeg(im):
    buf = io.BytesIO()
    im.convert("RGB").save(buf, "JPEG", quality=JPEG_Q, optimize=True)
    return buf.getvalue()


def picture(rec):
    """The source picture, cropped to what the sheet shows. PNG kept as PNG (transparency, line drawings)."""
    p = (DECK.parent / rec["src"]).resolve()
    im = Image.open(p)
    l, t, r, b = rec["crop"]
    box = (max(0, round(l)), max(0, round(t)), min(im.width, round(r)), min(im.height, round(b)))
    if box != (0, 0, im.width, im.height):
        im = im.crop(box)
    if p.suffix.lower() == ".png":
        buf = io.BytesIO(); im.save(buf, "PNG", optimize=True); return buf.getvalue()
    return jpeg(im)


def build():
    doc = pymupdf.open()
    M.B.doc = doc
    nimg = nbox = 0
    with sync_playwright() as pw:
        br = pw.chromium.launch(channel="msedge", headless=True)
        pg = br.new_page(viewport={"width": 1400, "height": 900}, device_scale_factor=SCALE)
        pg.goto(DECK.resolve().as_uri())
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(1500)
        secs = pg.locator("section.sheet")
        n = secs.count()
        runs = [secs.nth(i).evaluate(M.GRAB) for i in range(n)]
        imgs = [secs.nth(i).evaluate(IMGS) for i in range(n)]
        pg.add_style_tag(content=M.HIDE)          # words off: what stays is pictures + furniture
        pg.wait_for_timeout(300)
        # full-bleed pictures with their gradient: screenshots of that area, words already hidden
        bleed = {}
        pg2 = br.new_page(viewport={"width": 1400, "height": 900}, device_scale_factor=BLEED_SCALE)
        pg2.goto(DECK.resolve().as_uri()); pg2.evaluate("document.fonts.ready"); pg2.wait_for_timeout(1500)
        pg2.add_style_tag(content=M.HIDE); pg2.wait_for_timeout(300)
        secs2 = pg2.locator("section.sheet")
        for i in range(n):
            for k, rec in enumerate(imgs[i]):
                if rec["bleed"]:
                    bb = secs2.nth(i).bounding_box()
                    x0, y0, x1, y1 = rec["rect"]
                    png = pg2.screenshot(clip={"x": bb["x"] + x0, "y": bb["y"] + y0, "width": x1 - x0, "height": y1 - y0}, full_page=True)
                    bleed[(i, k)] = jpeg(Image.open(io.BytesIO(png)))
        pg.add_style_tag(content=HIDE_IMG)        # pictures off too: the furniture layer
        pg.wait_for_timeout(300)
        for i in range(n):
            page = doc.new_page(width=1224, height=792)
            im = Image.open(io.BytesIO(secs.nth(i).screenshot()))
            page.insert_image(page.rect, stream=jpeg(im))
            for k, rec in enumerate(imgs[i]):
                stream = bleed.get((i, k)) or picture(rec)
                page.insert_image(pymupdf.Rect(*rec["rect"]), stream=stream, keep_proportion=False)
                nimg += 1
            for lines in M.boxes(runs[i]) if runs[i] else []:
                M.add_box(doc, page, lines)
                nbox += 1
        br.close()
    doc.save(OUT, garbage=3, deflate=True)
    print("saved", OUT, len(doc), "pages,", nimg, "images,", nbox, "text boxes,", f"{OUT.stat().st_size / 1e6:.1f} MB")


def main(argv=None):
    global DECK, OUT
    ap = argparse.ArgumentParser(description="HTML deck -> editable 11x17 Bluebeam PDF (furniture, images, text boxes)")
    ap.add_argument("deck"); ap.add_argument("out")
    ap.add_argument("--fonts"); ap.add_argument("--author", default=M.AUTHOR)
    a = ap.parse_args(argv)
    DECK, OUT, M.AUTHOR = Path(a.deck).resolve(), Path(a.out).resolve(), a.author
    M.B.load(M.B.find_dir(a.fonts))
    build()


if __name__ == "__main__":
    main()
