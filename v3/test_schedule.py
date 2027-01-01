import csv
import json
import tempfile
import unittest
from pathlib import Path

from schedule import build


class ScheduleTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.src = self.root / "study.csv"
        self.brief = self.root / "brief.json"
        here = Path(__file__).parent
        self.raw = (here / "rooms.csv").read_text()
        self.config = json.loads((here / "brief.json").read_text())

    def run_study(self, data=None):
        self.src.write_text(self.raw if data is None else data)
        self.brief.write_text(json.dumps(self.config))
        summary, report = build(self.src, self.brief)
        self.html = report.read_text()
        with summary.open(encoding="utf-8-sig") as f:
            return list(csv.DictReader(f))

    def test_totals(self):
        rows = self.run_study()
        self.assertEqual(self.src.read_text(), self.raw)
        self.assertEqual([r["area_m2"] for r in rows], ["200", "170", "176"])
        self.assertEqual([r["reduction_pct"] for r in rows], ["0", "15", "12"])
        self.assertEqual([r["delta_m2"] for r in rows], ["30", "0", "6"])
        for r in rows:
            self.assertEqual((r["places"], r["target_m2"]), ("32", "170"))
            self.assertIn(r["exclusions"], self.html)

    def test_bad_input(self):
        for tail in ["A,X,1,,2,Net", "A,Dorm,1,1,2,Net", "A,X,1,1,-1,Net",
                     "A,X,1,1,2,Gross", "A,X,1,1,NaN,Net", "A,X,1.2,1,2,Net",
                     "A,X,1,1,2", "=bad,X,1,1,2,Net", "A,X,1,1,2,Net,extra"]:
            with self.subTest(tail=tail), self.assertRaises(ValueError):
                self.run_study(self.raw + tail)
        self.assertFalse(list(self.root.glob("*.html")))

    def test_invalid_brief(self):
        for key, value in [("baseline", "Z"), ("scope", ""), ("basis", "Gross"),
                           ("reduction_pct", 101), ("reduction_pct", -1)]:
            original = self.config[key]
            with self.subTest(key=key), self.assertRaises(ValueError):
                self.config[key] = value
                self.run_study()
            self.config[key] = original

    def test_capacity(self):
        row = self.run_study(self.raw.replace("8,42.5", "7,42.5"))[1]
        self.assertEqual(row["places"], "28")
        self.assertEqual(row["status"], "Capacity changed")
        self.assertIn("Capacity changed", self.html)

    def test_decimal_boundary(self):
        row = self.run_study(self.raw.replace("42.5", "42.5001"))[1]
        self.assertEqual(row["delta_m2"], "0.0004")
        self.assertEqual(row["status"], "Over target")
        self.assertIn("0.0004", self.html)

    def test_split_and_escape(self):
        data = self.raw.replace("A,Dorm,4", "A,East,2,8,42.5,Net\nA,West,2")
        row = self.run_study(data.replace("B,Dorm", "B<script>,Dorm"))[1]
        self.assertEqual(row["area_m2"], "170")
        self.assertNotIn("<script>", self.html)
        self.assertIn("B&lt;script&gt;", self.html)

    def test_savings_and_rounding(self):
        self.config["reduction_pct"] = 12.5
        row = self.run_study(self.raw.replace("42.5", "42.4975"))[1]
        self.assertEqual(row["target_m2"], "175")
        self.assertEqual(row["reduction_pct"], "15.01")
        self.assertEqual(row["delta_m2"], "-5.01")
        self.assertEqual(row["status"], "Meets target")

    def test_source_protection(self):
        self.src = self.root / "study.csv"
        self.src.write_text(self.raw)
        self.brief.write_text(json.dumps(self.config))
        self.src.with_suffix(".comparison.csv").hardlink_to(self.src)
        with self.assertRaises(ValueError):
            build(self.src, self.brief)
        self.assertEqual(self.src.read_text(), self.raw)
