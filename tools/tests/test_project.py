"""WP6 tests for tools/project.py (plan: _foldback-2026-12/WP6-Project-Page.md, section 6).

    python -m unittest discover -s tools/tests -v

Tests 1-4 run on fixture projects (v1 tables and v2 headings with the same content). With RAIC400_CHECK=1
they also run on the real RAIC400 project. Browser tests use Playwright's Chromium if installed;
otherwise they are skipped and say so.
"""
import os
import re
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
        self.assertEqual(page.locator("#rail a").count(), len(project.STEPS))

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
