"""WP6 tests for tools/project.py (plan: _foldback-2026-12/WP6-Project-Page.md, section 6).

    python -m unittest discover -s tools/tests -v

Tests 1-4 run on fixture projects (v1 tables and v2 headings with the same content). With RAIC400_CHECK=1
they also run on the real RAIC400 project. Browser tests use Playwright's Chromium if installed;
otherwise they are skipped and say so.
"""
import os
import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

TOOLS = Path(__file__).resolve().parents[1]
REPO = TOOLS.parent
sys.path.insert(0, str(TOOLS))
import project  # noqa: E402

RAIC400 = REPO / "Projects" / "RAIC400-Youth-Science-Centre"
CHECK_REAL = os.environ.get("RAIC400_CHECK") == "1" and RAIC400.exists()

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _pwshared  # noqa: E402  one browser per process, shared with test_current

_browser, _pw_err = _pwshared.browser, _pwshared.error


FRAME = """# Brief — Fixture

*Brief v0.3 · Date: 2026-10-01 · Source: invented*

## Frame
Text.

```
mode: studio
reviews: 2026-10-15 G1 · 2026-10-21 G2 · 2026-11-02 G3 · 2026-12-08 G4 · 2026-12-14 G5 (final)
freeze: 2026-12-08
```

## Project summary
A small **test** project.
"""

# the same five decisions and four questions, in both formats
DECISIONS = [  # (date, phase, title, why, rejected, reversed)
    ("2026-12-01", "DD / lighting", "Pendants hang from the ridge", "glare", "wall washers", False),
    ("2026-11-10", "Massing", "Hall moves to the north court", "sun on the court", "", False),
    ("2026-10-20", "Concept", "Parti is the hinge", "site splits city and wild", "object in a field", False),
    ("2026-10-05", "Site", "Glenmore Landing chosen", "forest edge", "Eau Claire", False),
    ("2026-09-22", "Client discovery", "Twelve-day session", "school calendar", "4-week cohorts", True),
]
QUESTIONS = [  # (n, raised, raised_in, question, blocks, next, status, state)
    (1, "2026-09-22", "Client discovery 2026-09-22", "Cohort size?", "program", "Ben", "resolved 2026-09-22", "closed"),
    (2, "2026-10-16", "Concept statement 2026-10-16", "Does the name carry?", "G2", "class crit", "open", "open"),
    (3, "2026-11-23", "Practice review 2026-11-23", "Roof drainage at the valley?", "DD", "mentor", "parked (DD)",
     "parked"),
    (4, "2026-12-02", "Ben 2026-12-02", "Night read of the path?", "", "lighting test bay", "open", "open"),
]


def v1_log():
    rows = ["# Decision log — Fixture", "", "| Date | Phase | Decision | Rationale | Rejected alternatives |",
            "|---|---|---|---|---|"]
    for date, phase, title, why, rej, rev in DECISIONS:
        dec = f"~~{title}~~ **REVERSED**" if rev else f"**{title}**"
        rows.append(f"| {date} | {phase} | {dec} | {why} | {rej} |")
    return "\n".join(rows) + "\n"


def v2_log():
    out = ["# Decision log — Fixture", ""]
    for n, (date, _, title, why, rej, rev) in enumerate(DECISIONS, 1):
        out += [f"### D-{len(DECISIONS) - n + 1} · {date} · {title}", f"why: {why}",
                f"status: {'superseded by D-9' if rev else 'working'}", "from: client"]
        if rej:
            out.append(f"rejected: {rej}")
        out.append("")
    return "\n".join(out)


def v1_oq():
    rows = ["# Open questions — Fixture", "", "| # | Question | Raised in | Blocks | Owner/next step | Status |",
            "|---|---|---|---|---|---|"]
    for n, _, rin, q, blocks, nxt, status, state in QUESTIONS:
        qq = f"~~{q}~~ **RESOLVED**" if state == "closed" else q
        rows.append(f"| {n} | {qq} | {rin} | {blocks} | {nxt} | {status} |")
    return "\n".join(rows) + "\n"


def v2_oq():
    out = ["# Open questions — Fixture", ""]
    for n, raised, _, q, blocks, nxt, status, _ in QUESTIONS:
        out += [f"### OQ-{n} · raised {raised} · {q}", f"status: {status}", f"next: {nxt}"]
        if blocks:
            out.append(f"blocks: {blocks}")
        out.append("")
    return "\n".join(out)


V1_DRIVERS = """# Design drivers — Fixture

**Status: LOCKED 2026-10-18**

## Locked drivers

| # | Driver | Test (can it fail?) | What it kills | Origin |
|---|---|---|---|---|
| 1 | **Blur.** Inside feels outside. | Every room sees the forest. | Corridors | Client |
| 2 | **Secret.** Hidden from the road. | No facade in view from the lot. | A public front | Site |
"""
V2_DRIVERS = """# Design drivers — Fixture

**Status: LOCKED 2026-10-18**

## Drivers

### W1 · Blur · status: locked 2026-10-18
test: Every room sees the forest.
from: Client
would kill: Corridors

### W2 · Secret · status: locked 2026-10-18
test: No facade in view from the lot.
from: Site
would kill: A public front
"""


class Fixture:
    def __init__(self, fmt: str):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name) / f"Fixture-{fmt}"
        spine = self.root / "0_Spine"
        spine.mkdir(parents=True)
        (spine / "00_Brief.md").write_text(FRAME, encoding="utf-8")
        (spine / "02_Decision-Log.md").write_text(v1_log() if fmt == "v1" else v2_log(), encoding="utf-8")
        (spine / "03_Open-Questions.md").write_text(v1_oq() if fmt == "v1" else v2_oq(), encoding="utf-8")
        (spine / "01_Design-Drivers.md").write_text(V1_DRIVERS if fmt == "v1" else V2_DRIVERS, encoding="utf-8")
        # studies: a dated folder with NOTES front matter, one without, a top-level page, and skipped folders
        s1 = self.root / "3_Massing" / "Hinge-2026-10-20"
        s1.mkdir(parents=True)
        (s1 / "options.html").write_text("<p>options</p>", encoding="utf-8")
        (s1 / "NOTES.md").write_text("---\nphase: concept\ndate: 2026-10-19\nstatus: kept\n---\n\n# Hinge options\n\n"
                                     "**Question:** where does the hinge sit?\n", encoding="utf-8")
        s2 = self.root / "5_Materiality" / "Palette-2026-11-29"
        s2.mkdir(parents=True)
        (s2 / "palette.html").write_text("<p>palette</p>", encoding="utf-8")
        (s2 / "board.html").write_text("<p>board</p>", encoding="utf-8")
        (self.root / "2_Site").mkdir()
        (self.root / "2_Site" / "Site-Analysis-2026-10-05.html").write_text("<p>site</p>", encoding="utf-8")
        for skipped in ("_scripts", "_backup-2026-12-01", "web"):
            d = s2 / skipped
            d.mkdir()
            (d / "old.html").write_text("<p>skip me</p>", encoding="utf-8")
        (self.root / "Board One.url").write_text("[InternetShortcut]\nURL=https://example.org/board\n",
                                                 encoding="utf-8")

    def close(self):
        self.tmp.cleanup()


def table_rows(path: Path) -> int:
    """Independent count: data rows of the first markdown table (header and divider excluded)."""
    lines = path.read_text(encoding="utf-8").splitlines()
    for i, line in enumerate(lines):
        if line.lstrip().startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|[\s:|-]+\|\s*$", lines[i + 1]):
            n = 0
            for row in lines[i + 2:]:
                if not row.lstrip().startswith("|"):
                    break
                n += 1
            return n
    return 0


class T4_BothFormatsParseTheSame(unittest.TestCase):
    def test_v1_tables_and_v2_headings_agree(self):
        a, b = Fixture("v1"), Fixture("v2")
        self.addCleanup(a.close)
        self.addCleanup(b.close)
        da, db = project.collect(a.root), project.collect(b.root)
        # v1 rows name a phase; v2 entries only carry a date, so steps are checked per format below
        key_d = lambda d: [(x["date"], x["title"].replace(" REVERSED", ""), x["reversed"])  # noqa: E731
                           for x in d["decisions"]]
        key_q = lambda d: [(x["raised"], x["state"], x["title"].replace(" RESOLVED", ""))  # noqa: E731
                           for x in d["questions"]]
        self.assertEqual(key_d(da), key_d(db))
        self.assertEqual(key_q(da), key_q(db))
        self.assertEqual([plain_name(c) for c in da["drivers"]["cards"]],
                         [plain_name(c) for c in db["drivers"]["cards"]])
        self.assertEqual(da["gates"], {"G1": "2026-10-15", "G2": "2026-10-21", "G3": "2026-11-02",
                                       "G4": "2026-12-08", "G5": "2026-12-14"})
        self.assertEqual(da["brief"]["version"], "0.3")
        # expected values, not just agreement
        self.assertEqual([x["step"] for x in da["decisions"]],  # v1: phase cell first
                         ["resolution", "schematic", "concept", "context", "frame"])
        self.assertEqual([x["step"] for x in db["decisions"]],  # v2: by date against the gates
                         ["resolution", "resolution", "concept", "context", "context"])
        self.assertEqual([x["step"] for x in da["questions"]], ["frame", "concept", "resolution", "resolution"])
        self.assertEqual([x["state"] for x in da["questions"]], ["closed", "open", "parked", "open"])
        self.assertEqual(sum(x["reversed"] for x in da["decisions"]), 1)

    def test_studies_skip_scripts_backups_and_web(self):
        f = Fixture("v1")
        self.addCleanup(f.close)
        studies = project.collect(f.root)["studies"]
        hrefs = [p["href"] for s in studies for p in s["pages"]]
        self.assertEqual(len(studies), 3)
        self.assertFalse([h for h in hrefs if "old.html" in h])
        hinge = next(s for s in studies if s["folder"].endswith("Hinge-2026-10-20"))
        self.assertEqual((hinge["date"], hinge["step"], hinge["title"], hinge["status"]),
                         ("2026-10-19", "concept", "Hinge options", "kept"))  # front matter wins
        palette = next(s for s in studies if "Palette" in s["folder"])
        self.assertEqual((palette["date"], palette["step"], len(palette["pages"])), ("2026-11-29", "resolution", 2))


def plain_name(card):
    return project.plain(re.sub(r"<[^>]+>", "", card["name"])), project.plain(re.sub(r"<[^>]+>", "", card["test"]))


class T2_CountsMatchTheFiles(unittest.TestCase):
    def check(self, root: Path):
        d = project.collect(root)
        spine = root / "0_Spine"
        self.assertEqual(len(d["decisions"]), table_rows(spine / "02_Decision-Log.md"))
        self.assertEqual(len(d["questions"]), table_rows(spine / "03_Open-Questions.md"))
        return d

    def test_fixture(self):
        f = Fixture("v1")
        self.addCleanup(f.close)
        d = self.check(f.root)
        self.assertEqual((len(d["decisions"]), len(d["questions"])), (5, 4))

    @unittest.skipUnless(CHECK_REAL, "set RAIC400_CHECK=1 to run on the real RAIC400 project")
    def test_raic400(self):
        d = self.check(RAIC400)
        self.assertEqual(len(d["decisions"]), 108)  # 12-21 count; update when the log grows
        self.assertEqual(len(d["questions"]), 97)
        self.assertEqual(len(d["drivers"]["cards"]), 4)


class T3_StudyLinksResolve(unittest.TestCase):
    def check(self, root: Path):
        d = project.collect(root)
        missing = [p["href"] for s in d["studies"] for p in s["pages"] if not (root / p["href"]).is_file()]
        self.assertEqual(missing, [])
        self.assertTrue(d["studies"])

    def test_fixture(self):
        f = Fixture("v2")
        self.addCleanup(f.close)
        self.check(f.root)

    @unittest.skipUnless(CHECK_REAL, "set RAIC400_CHECK=1 to run on the real RAIC400 project")
    def test_raic400(self):
        self.check(RAIC400)


def png(path: Path, rgb=(90, 140, 200), w=60, h=40) -> Path:
    import struct
    import zlib
    raw = b"".join(b"\x00" + bytes(rgb) * w for _ in range(h))

    def chunk(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))
    path.write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))
                     + chunk(b"IDAT", zlib.compress(raw)) + chunk(b"IEND", b""))
    return path


def bump(path: Path, seconds: float = 5):
    t = path.stat().st_mtime + seconds
    os.utime(path, (t, t))


class T5_StaleWarning(unittest.TestCase):
    def test_check_says_out_of_date_after_a_source_changes(self):
        f = Fixture("v2")
        self.addCleanup(f.close)
        self.assertEqual(project.main(["--project", str(f.root), "--check"]), 1)  # no page yet
        self.assertEqual(project.main(["--project", str(f.root), "--no-open"]), 0)
        self.assertEqual(project.main(["--project", str(f.root), "--check"]), 0)
        log = f.root / "0_Spine" / "02_Decision-Log.md"
        bump(log)
        data = project.collect(f.root)
        self.assertEqual([p.name for p in project.stale(f.root, data)], ["02_Decision-Log.md"])
        self.assertEqual(project.main(["--project", str(f.root), "--check"]), 1)
        project.main(["--project", str(f.root), "--no-open"])
        bump(f.root / project.PAGE_NAME, 10)
        self.assertEqual(project.main(["--project", str(f.root), "--check"]), 0)
        bump(f.root / "5_Materiality" / "Palette-2026-11-29" / "board.html", 30)  # a study page counts too
        self.assertEqual(project.main(["--project", str(f.root), "--check"]), 1)


class PromoteRebuildsProjectPage(unittest.TestCase):
    def test_current_promote_rebuilds_project_page(self):
        import current
        f = Fixture("v1")
        self.addCleanup(f.close)
        page = f.root / project.PAGE_NAME
        self.assertFalse(page.exists())
        img = png(f.root / "plan.png")
        current.main(["--project", str(f.root), "promote", str(img), "--slot", "plan-L1", "--why", "test"])
        self.assertTrue(page.exists())
        self.assertIn("Current-Design.html", page.read_text(encoding="utf-8"))  # Quick view points at it

    def test_promote_without_spine_still_works(self):
        import current
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            img = png(root / "plan.png")
            self.assertEqual(current.main(["--project", str(root), "promote", str(img), "--slot", "plan-L1"]), 0)
            self.assertFalse((root / project.PAGE_NAME).exists())


class Thumbnails(unittest.TestCase):
    def test_study_image_becomes_a_cached_thumbnail(self):
        f = Fixture("v1")
        self.addCleanup(f.close)
        pal = f.root / "5_Materiality" / "Palette-2026-11-29"
        png(pal / "a-older.png", (200, 30, 30))
        bump(png(pal / "b-newer.png", (30, 200, 30)), 5)
        png(pal / "_scripts" / "ignored.png")
        data = project.collect(f.root)
        made = project.add_thumbs(f.root, data["studies"])
        s = next(x for x in data["studies"] if "Palette" in x["folder"])
        try:
            import PIL  # noqa: F401
        except ImportError:
            self.assertEqual(s["thumb"], "5_Materiality/Palette-2026-11-29/b-newer.png")  # linked as is
            return
        self.assertTrue(s["thumb"].startswith(project.THUMB_DIR))
        self.assertTrue((f.root / s["thumb"]).exists())
        idx = (f.root / project.THUMB_DIR / "index.json").read_text(encoding="utf-8")
        self.assertIn("b-newer.png", idx)  # newest image wins
        self.assertEqual(made, 1)
        self.assertEqual(project.add_thumbs(f.root, project.collect(f.root)["studies"]), 0)  # cached
        hinge = next(x for x in data["studies"] if "Hinge" in x["folder"])
        self.assertEqual(hinge["thumb"], "")  # no image and no --thumbs: no shot taken
        self.assertFalse(any(x["folder"].startswith("_project") for x in project.collect(f.root)["studies"]))


class FreshProject(unittest.TestCase):
    """A project copied straight from `_templates/` shows no decisions, questions or drivers: the templates'
    example entries are not real ones (found by the pre-alpha-2 smoke test, 12-21)."""

    def test_templates_give_an_empty_page(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name) / "New-Project"
        shutil.copytree(REPO / "archive" / "v2" / "_templates", root)
        data = project.collect(root)
        self.assertEqual((len(data["decisions"]), len(data["questions"]), len(data["drivers"]["cards"])), (0, 0, 0))
        self.assertEqual(data["studies"], [])
        self.assertTrue(project.rebuild(root).exists())

    def test_placeholder_rule(self):
        for p in ("[Short title]", "YYYY-MM-DD", "raised YYYY-MM-DD", "", "[name]"):
            self.assertTrue(project.is_placeholder(p), p)
        for p in ("2027-03-01", "Hall moves north", "[TBD] hall", "raised 2027-03-01"):
            self.assertFalse(project.is_placeholder(p), p)
        # a real entry that still has one bracketed part is kept
        e = project.heading_entries("### D-2 · 2027-03-01 · [Short title]\nwhy: x\n", "D")
        self.assertEqual(len(e), 1)


class FinalState(unittest.TestCase):
    """Frame `final:` line -> the project's end state: Quick-view banner + featured card in its step."""

    def fixture(self, line: str) -> Fixture:
        f = Fixture("v2")
        self.addCleanup(f.close)
        brief = f.root / "0_Spine" / "00_Brief.md"
        brief.write_text(FRAME.replace("freeze: 2026-12-08\n", f"freeze: 2026-12-08\n{line}\n"), encoding="utf-8")
        deck = f.root / "7_Presentation" / "Final-2026-12-10"
        deck.mkdir(parents=True)
        (deck / "Flipthrough.html").write_text("<p>deck</p>", encoding="utf-8")
        png(deck / "Final-Deck.png", (20, 60, 120))
        return f

    def test_parsed_with_defaults(self):
        f = self.fixture("final: 7_Presentation/Final-2026-12-10/Final-Deck.png")
        fin = project.collect(f.root)["final"]
        self.assertEqual((fin["date"], fin["label"], fin["step"]), ("2026-12-14", "Final presentation", "story"))
        self.assertEqual(fin["folder"], "7_Presentation/Final-2026-12-10")

    def test_parsed_with_date_and_label_and_thumb(self):
        f = self.fixture("final: 7_Presentation/Final-2026-12-10/Final-Deck.png · 2026-12-15 · Jury deck")
        data = project.collect(f.root)
        fin = data["final"]
        self.assertEqual((fin["date"], fin["label"], fin["step"]), ("2026-12-15", "Jury deck", "closeout"))
        project.add_thumbs(f.root, data["studies"], final=fin)
        try:
            import PIL  # noqa: F401
        except ImportError:
            return
        self.assertTrue((f.root / fin["thumb"]).exists())
        self.assertIn("Final-Deck.png", "\n".join(str(p) for p in project.sources(f.root, data)))

    def test_missing_file_is_reported_not_fatal(self):
        f = self.fixture("final: 7_Presentation/nope.pdf")
        data = project.collect(f.root)
        self.assertEqual(data["final"], {"missing": "7_Presentation/nope.pdf"})
        self.assertIn("NOT FOUND", project.summary(data))
        self.assertTrue(project.rebuild(f.root).exists())

    def test_no_line_no_final(self):
        f = Fixture("v1")
        self.addCleanup(f.close)
        self.assertIsNone(project.collect(f.root)["final"])

    def test_page_shows_banner_and_card(self):
        if not _browser:
            self.skipTest(f"Playwright Chromium not available: {_pw_err}")
        f = self.fixture("final: 7_Presentation/Final-2026-12-10/Final-Deck.png")
        (f.root / "Current-Design.html").write_text("<p>cd</p>", encoding="utf-8")
        page = project.rebuild(f.root)
        pg = _browser.new_page()
        self.addCleanup(pg.close)
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto(page.as_uri())
        self.assertIn("Final presentation", pg.locator("#t-quick .finalbar").inner_text())
        self.assertEqual(pg.locator("#t-quick .finalbar a").count(), 2)  # the file + the study's page
        pg.goto(page.as_uri() + "#phases/story")
        pg.wait_for_selector("#pmain .finalcard")
        pg.goto(page.as_uri() + "#phases/concept")
        pg.wait_for_function("document.querySelector('#pmain h2').textContent==='Concept'")
        self.assertEqual(pg.locator("#pmain .finalcard").count(), 0)  # only in its own step (and All steps)
        self.assertEqual(errs, [])


class T1_OpensOfflineWithoutErrors(unittest.TestCase):
    def open(self, root: Path, build=True):
        if not _browser:
            self.skipTest(f"Playwright Chromium not available: {_pw_err}")
        if build:
            project.render(root, project.collect(root))
        ctx = _browser.new_context()
        self.addCleanup(ctx.close)
        external = []

        def route(r):
            if r.request.url.startswith("file:"):
                return r.continue_()
            external.append(r.request.url)
            return r.abort()
        ctx.route("**/*", route)
        page = ctx.new_page()
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
        page.goto((root / project.PAGE_NAME).as_uri())
        page.wait_for_load_state("load")
        return page, errors, external

    def walk_tabs(self, page, d):
        for tab in ("phases", "decisions", "questions", "drivers", "quick"):
            page.click(f'nav a[data-t="{tab}"]')
            page.wait_for_selector(f"#t-{tab}.on", state="visible", timeout=3000)
        page.click('nav a[data-t="decisions"]')
        self.assertEqual(page.locator("#dlist .card").count(), len(d["decisions"]))
        page.click('nav a[data-t="questions"]')
        page.wait_for_selector("#t-questions.on", state="visible", timeout=3000)
        page.select_option("#qstate", "")
        self.assertEqual(page.locator("#qlist .card").count(), len(d["questions"]))
        page.select_option("#qstate", "open")
        self.assertEqual(page.locator("#qlist .card").count(), sum(q["state"] == "open" for q in d["questions"]))
        page.click('nav a[data-t="phases"]')
        self.assertEqual(page.locator("#rail a").count(), len(project.STEPS) + 1)  # + "All steps"
        self.assertEqual(page.locator("#pmain .study").count(), len(d["studies"]))  # opens on All steps
        # test 6 (a): "newest massing study" = Phases > All steps > Massing > first card
        massing = [s for s in d["studies"] if s["phase_folder"] == "3_Massing"]
        page.click('#pmain .topics a:has-text("Massing")')
        page.wait_for_function(f"document.querySelectorAll('#pmain .study').length=={len(massing)}", timeout=3000)
        self.assertEqual(page.locator("#pmain .study h3").first.inner_text(), massing[0]["title"])

    def test_fixture(self):
        f = Fixture("v1")
        self.addCleanup(f.close)
        (f.root / "Current-Design.html").write_text("<!doctype html><p>current</p>", encoding="utf-8")
        page, errors, external = self.open(f.root)
        self.walk_tabs(page, project.collect(f.root))
        self.assertEqual(page.locator(".boards a").count(), 1)
        page.click('nav a[data-t="decisions"]')
        page.wait_for_selector("#t-decisions.on", state="visible", timeout=3000)
        page.fill("#dq", "glenmore")
        self.assertEqual(page.locator("#dlist .card").count(), 1)
        self.assertEqual(errors, [])
        self.assertEqual(external, [])  # the board link is never fetched, only shown

    @unittest.skipUnless(CHECK_REAL, "set RAIC400_CHECK=1 to run on the real RAIC400 project")
    def test_raic400(self):
        page, errors, external = self.open(RAIC400)
        self.walk_tabs(page, project.collect(RAIC400))
        self.assertEqual(errors, [])
        self.assertEqual(external, [])


if __name__ == "__main__":
    unittest.main()
