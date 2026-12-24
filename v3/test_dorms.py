import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

import dorms
import schedule
import studio

ROOT = Path(__file__).parent
EYE = (-500, 2500, 1500)


class DormTests(unittest.TestCase):
    def setUp(self):
        self.specs = json.loads((ROOT / "dorms.json").read_text())
        self.rows = schedule.compare(ROOT / "rooms.csv", ROOT / "brief.json")

    def test_geometry(self):
        a, b = dorms.validate(self.specs, self.rows)
        for r in (a, b):
            self.assertEqual(len(r.beds), 8)
            self.assertTrue(r.window_view())
            self.assertEqual(r.beds[1].x-r.beds[0].x-r.beds[0].dx, 1000)
        self.assertEqual((a.count(EYE), b.count(EYE)), (8, 4))
        self.assertEqual(b.ray(EYE, b.targets[1])[0], "screen")
        self.assertEqual(a.ray((-500,2250,1500), a.targets[0])[0], "wall")

    def test_impact(self):
        counts = dorms.controls(EYE)
        self.assertEqual(counts[8500, 1600], [5, 6, 5])
        self.assertEqual(counts[8800, 0], [7, 8, 7])
        self.assertEqual(counts[8500, 1650], counts[8800, 1600])
        for y in (2450, 2550):
            self.assertEqual([dorms.Room(l,s).count((-500,y,1500))
                              for l,s in [(8500,1650),(8800,1600),(8500,1700)]], [5,4,4])

    def test_solid(self):
        screen = dorms.Box(10, 0, 2, 15, 10)
        self.assertIsNone(screen.intercept((0,5,20), (20,5,12)))
        self.assertEqual(screen.intercept((0,15,10), (20,15,10)), .5)
        with self.assertRaisesRegex(ValueError, "aisle"):
            dorms.Room(8500, 2100)
        with self.assertRaisesRegex(ValueError, "outside"):
            dorms.Room(6000, 0)

    def test_input_mismatch(self):
        self.rows[1]["area_m2"] = "171"
        with self.assertRaisesRegex(ValueError, "area"):
            dorms.validate(self.specs, self.rows)
        self.specs[0]["scale"] = 100
        with self.assertRaisesRegex(ValueError, "Scale mismatch"):
            dorms.validate(self.specs, self.rows)
        self.specs[0].pop("eye")
        self.specs[0]["scale"] = 50
        with self.assertRaisesRegex(ValueError, "Missing corridor"):
            dorms.validate(self.specs, self.rows)

    def test_warnings(self):
        data = json.loads((ROOT / "example.json").read_text())
        data["options"][0].update(scale=50, eye=list(EYE))
        data["options"][1].update(scale=100)
        html = studio.render(data, ROOT).split('<section hidden')[0]
        self.assertIn("Mismatched scale", html)
        self.assertIn("Missing eye point", html)

    def test_output(self):
        import fitz
        with TemporaryDirectory() as tmp:
            out = Path(tmp)
            html = dorms.build(ROOT, out).read_text()
            front, back = html.split('<section hidden id="crit">')
            self.assertEqual(front.count("data:image/png"), 2)
            self.assertEqual(back.count("data:image/png"), 2)
            self.assertNotIn("1650 mm", front)
            self.assertIn("1650 mm", back)
            self.assertNotIn('role="alert"', html)
            with fitz.open(out / "WP02-Rooms.pdf") as pdf:
                self.assertEqual(len(pdf), 2)
                self.assertAlmostEqual(pdf[0].rect.width*25.4/72, 420, places=2)
                self.assertIn("8500", pdf[0].get_text())
                self.assertIn("8800", pdf[0].get_text())
                self.assertIn("4 of 8", pdf[1].get_text())
