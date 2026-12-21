"""shoot.py: screenshot each slide of an HTML page into PNGs (headless Chromium via Playwright).

    python shoot.py PAGE.html OUTDIR [--names 01_site,02_lodge] [--prefix slide] [--selector section.slide]
                    [--width 1440] [--height 900] [--scale 1] [--wait 1500]

One PNG per element matching --selector, in page order. Named from --names when given (extra slides fall back
to the prefix), otherwise <prefix><n>.png from 1. --scale 2 doubles the resolution.
Copied into tools/ in WP4 (2026-12-18) from the RAIC400 study copies (DD plan, lighting, comment sketches),
which differed only in these hardcoded values. No new features.
"""
import argparse
import pathlib

from playwright.sync_api import sync_playwright


def main(argv=None):
    ap = argparse.ArgumentParser(description="Screenshot each slide of an HTML page into PNGs.")
    ap.add_argument("page")
    ap.add_argument("outdir")
    ap.add_argument("--names", default="", help="comma-separated file names (no .png), in slide order")
    ap.add_argument("--prefix", default="slide")
    ap.add_argument("--selector", default="section.slide")
    ap.add_argument("--width", type=int, default=1440)
    ap.add_argument("--height", type=int, default=900)
    ap.add_argument("--scale", type=float, default=1)
    ap.add_argument("--wait", type=int, default=1500, help="ms to wait after load")
    a = ap.parse_args(argv)

    src = pathlib.Path(a.page).resolve()
    out = pathlib.Path(a.outdir)
    out.mkdir(parents=True, exist_ok=True)
    names = [n.strip() for n in a.names.split(",") if n.strip()]
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        pg = b.new_page(viewport={"width": a.width, "height": a.height}, device_scale_factor=a.scale)
        pg.goto(src.as_uri())
        pg.wait_for_timeout(a.wait)
        slides = pg.locator(a.selector).all()
        for i, s in enumerate(slides, 1):
            name = names[i - 1] if i <= len(names) else f"{a.prefix}{i}"
            path = out / f"{name}.png"
            s.screenshot(path=str(path))
            print(path)
        b.close()
    if not slides:
        raise SystemExit(f"no elements match {a.selector!r} in {src.name}")


if __name__ == "__main__":
    main()
