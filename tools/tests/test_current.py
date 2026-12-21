"""WP3 tests for tools/current.py (Fold-Back Plan Rev B, K.1).

    python -m unittest discover -s tools/tests -v

Browser tests use Playwright's Chromium if installed; otherwise they are skipped and say so.
Test 1's "shows the 12-12 state" part is checked against the RAIC400 backfill once Ben approves it
(run with RAIC400_CHECK=1); here it is checked on a fixture project.
"""
import os
import re
import struct
import subprocess
import sys
import tempfile
import unittest
import zlib
from pathlib import Path

TOOLS = Path(__file__).resolve().parents[1]
REPO = TOOLS.parent
sys.path.insert(0, str(TOOLS))
import current  # noqa: E402

try:
    from playwright.sync_api import sync_playwright
    _pw = sync_playwright().start()
    _browser = _pw.chromium.launch()
except Exception as e:  # noqa: BLE001
    _browser, _pw_err = None, e


def tearDownModule():
    if _browser:
        _browser.close()
        _pw.stop()


def png(path: Path, rgb, w=40, h=30):
    raw = b"".join(b"\x00" + bytes(rgb) * w for _ in range(h))
    def chunk(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))
    path.write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))
                     + chunk(b"IDAT", zlib.compress(raw)) + chunk(b"IEND", b""))
    return path


class Project:
    def __init__(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name) / "Fixture-Project"
        self.root.mkdir()
        (self.root / "_inbox").mkdir()
        (self.root / "current.yaml").write_text((REPO / "_templates" / "current.yaml").read_text(encoding="utf-8"),
                                                encoding="utf-8")
        self.n = 0

    def img(self, name):
        self.n += 1
        return png(self.root / "_inbox" / name, (self.n * 37 % 256, self.n * 91 % 256, 120))

    def run(self, *args):
        return current.main(["--project", str(self.root), *args])

    def data(self):
        return current.load(self.root / "current.yaml")

    def page(self):
        return (self.root / "Current-Design.html").read_text(encoding="utf-8")

    def close(self):
        self.tmp.cleanup()


def floor_plan_history(p: Project):
    """Test fit -> concept layout -> schematic -> DD, promoted out of date order on purpose."""
    p.run("promote", str(p.img("test-fit.png")), "--slot", "plan-L1", "--date", "2026-10-01",
          "--why", "block test fit, brief v2")
    p.run("promote", str(p.img("concept-layout.png")), "--slot", "plan-L1", "--date", "2026-10-20",
          "--why", "concept layout")
    p.run("promote", str(p.img("dd-plan.png")), "--slot", "plan-L1", "--date", "2026-12-05",
          "--why", "DD plan", "--decision", "D-41")
    p.run("promote", str(p.img("schematic.png")), "--slot", "plan-L1", "--date", "2026-11-10",
          "--why", "schematic plan")  # backdated: joins history, does not take over
    p.run("promote", str(p.img("site.png")), "--slot", "site-plan", "--date", "2026-10-02",
          "--source", "Revit export")


class BrowserCase(unittest.TestCase):
    def open(self, p: Project):
        if not _browser:
            self.skipTest(f"Playwright Chromium not available: {_pw_err}")
        ctx = _browser.new_context()
        self.addCleanup(ctx.close)
        self.external = []
        def route(r):
            if r.request.url.startswith("file:"):
                return r.continue_()
            self.external.append(r.request.url)
            return r.abort()
        ctx.route("**/*", route)
        page = ctx.new_page()
        self.errors = []
        page.on("pageerror", lambda e: self.errors.append(str(e)))
        page.on("requestfailed", lambda r: self.errors.append("failed " + r.url))
        page.goto((p.root / "Current-Design.html").as_uri())
        page.wait_for_load_state("load")
        return page

    def slot(self, page, key):
        return page.locator(f'section[data-slot="{key}"]')

    def state(self, page, key):
        s = self.slot(page, key)
        return (s.locator(".count").inner_text(), s.locator(".cap .date").inner_text(),
                s.locator("h2 .badge").first.inner_text())


class T1_OfflineFileUrl(BrowserCase):
    def test_opens_from_file_url_with_no_network(self):
        p = Project(); self.addCleanup(p.close)
        floor_plan_history(p)
        html = p.page()
        self.assertNotRegex(html, r"(?i)(src|href)\s*=\s*[\"']?(https?:)?//")
        self.assertNotIn("@import", html)
        page = self.open(p)
        self.assertEqual(self.external, [], "page tried to reach the network")
        self.assertEqual(self.errors, [])
        # every visible image actually loaded
        for ok in page.locator("img").evaluate_all("els => els.map(e => e.complete && e.naturalWidth > 0)"):
            self.assertTrue(ok)
        self.assertEqual(self.state(page, "plan-L1")[:2], ("4 of 4", "2026-12-05"))
        self.assertEqual(self.state(page, "site-plan")[:2], ("1 of 1", "2026-10-02"))


class T2_ArrowsInDateOrder(BrowserCase):
    def test_floor_plan_arrows_step_in_date_order(self):
        p = Project(); self.addCleanup(p.close)
        floor_plan_history(p)
        files = [Path(v["file"]).name for v in p.data()["slots"]["plan-L1"]]
        self.assertEqual([f.split("_", 1)[1] for f in files],
                         ["test-fit.png", "concept-layout.png", "schematic.png", "dd-plan.png"])
        page = self.open(p)
        s = self.slot(page, "plan-L1")
        s.focus()
        seen = [self.state(page, "plan-L1")[1]]
        for _ in range(3):
            page.keyboard.press("ArrowLeft")
            seen.append(self.state(page, "plan-L1")[1])
        self.assertEqual(seen, ["2026-12-05", "2026-11-10", "2026-10-20", "2026-10-01"])
        page.keyboard.press("ArrowLeft")  # stops at the first
        self.assertEqual(self.state(page, "plan-L1")[0], "1 of 4")
        s.locator("button").nth(1).click()
        self.assertEqual(self.state(page, "plan-L1")[:2], ("2 of 4", "2026-10-20"))
        self.assertEqual(self.state(page, "plan-L1")[2], "earlier")


class T3_RetireKeepsHistory(BrowserCase):
    def test_retire_keeps_version_reachable_and_marked(self):
        p = Project(); self.addCleanup(p.close)
        p.run("promote", str(p.img("a.png")), "--slot", "section", "--date", "2026-11-01")
        p.run("promote", str(p.img("b.png")), "--slot", "section", "--date", "2026-11-20", "--why", "roof lifted")
        p.run("retire", "section")
        vs = p.data()["slots"]["section"]
        self.assertEqual([v["status"] for v in vs], ["current", "retired"])
        for v in vs:
            self.assertTrue((p.root / v["file"]).is_file(), "nothing is deleted")
        page = self.open(p)
        self.assertEqual(self.state(page, "section")[:2], ("1 of 2", "2026-11-01"))
        self.slot(page, "section").focus()
        page.keyboard.press("ArrowRight")
        count, date, badge = self.state(page, "section")
        self.assertEqual((count, date, badge), ("2 of 2", "2026-11-20", "retired"))
        # retiring the last current version hides the slot but keeps the yaml history
        p.run("retire", "section")
        self.assertEqual([v["status"] for v in p.data()["slots"]["section"]], ["retired", "retired"])
        self.assertNotIn('"key": "section"', p.page())
        with self.assertRaises(current.ToolError):
            p.run("retire", "section")


class T4_NoRecordMarkup(unittest.TestCase):
    def test_page_has_no_oq_decision_table_metrics_or_forms(self):
        p = Project(); self.addCleanup(p.close)
        floor_plan_history(p)
        p.run("stale", "site-plan", "--reason", "massing reopened")
        html = p.page()
        for pat in [r"<table", r"<form", r"<input", r"<textarea", r"<select", r"contenteditable",
                    r"\bOQ-?\d", r"(?i)open questions?", r"(?i)decision log", r"(?i)score", r"<meter", r"<progress"]:
            self.assertIsNone(re.search(pat, html), pat)


class T5_InboxPromoteOneSentence(BrowserCase):
    def test_phone_photo_in_inbox_promoted_with_one_command(self):
        p = Project(); self.addCleanup(p.close)
        p.run("promote", str(p.img("old-sketch.png")), "--slot", "parti", "--date", "2026-10-10")
        photo = png(p.root / "_inbox" / "IMG_20261218_0915.jpg.png", (10, 200, 30))  # newest file
        os.utime(photo, None)
        # "promote the newest inbox photo as the parti; why: courts not bars" -> one command
        out = subprocess.run([sys.executable, str(TOOLS / "current.py"), "--project", str(p.root), "--step", "3",
                              "promote", "--inbox", "--slot", "parti", "--why", "courts not bars",
                              "--source", "sketch photo"], capture_output=True, text=True)
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertTrue(out.stdout.strip().splitlines()[-1].startswith("file:///"), "prints the page link")
        page = self.open(p)
        self.assertIn("Step 3 · Concept", page.locator("header").inner_text())
        count, date, _ = self.state(page, "parti")
        self.assertEqual(count, "2 of 2")
        self.assertIn("courts not bars", self.slot(page, "parti").locator(".cap").inner_text())
        self.assertIn("sketch photo", self.slot(page, "parti").locator(".cap").inner_text())


class Data(unittest.TestCase):
    def test_template_parses_and_roundtrips(self):
        p = Project(); self.addCleanup(p.close)
        d = p.data()
        self.assertEqual(d["project"], "Fixture-Project")
        self.assertEqual(set(d["slots"]), {"site-plan", "parti", "plan-L1", "section"})
        floor_plan_history(p)
        p.run("stale", "plan-L1", "--reason", 'quote " and colon: kept')
        d1 = p.data()
        current.dump(d1, p.root / "current.yaml")
        self.assertEqual(p.data(), d1)
        self.assertEqual(d1["stale"]["plan-L1"], 'quote " and colon: kept')

    def test_promote_clears_stale_and_rejects_duplicates(self):
        p = Project(); self.addCleanup(p.close)
        a = p.img("a.png")
        p.run("promote", str(a), "--slot", "plan-L2")
        p.run("stale", "plan-L2", "--reason", "x")
        with self.assertRaises(current.ToolError):
            p.run("promote", str(a), "--slot", "plan-L2")
        p.run("promote", str(p.img("b.png")), "--slot", "plan-L2")
        self.assertEqual(p.data()["stale"], {})

    def test_slot_order(self):
        self.assertEqual(current.sorted_slots(["section", "plan-L2", "key-view", "parti", "plan-L10", "plan-L1", "site-plan"]),
                         ["site-plan", "parti", "plan-L1", "plan-L2", "plan-L10", "section", "key-view"])


if __name__ == "__main__":
    unittest.main()
