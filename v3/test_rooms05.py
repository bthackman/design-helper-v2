import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

import rooms05


class RoomStudyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = rooms05.catalogue()
        cls.fixed = cls.data["fixed"]

    def test_briefs(self):
        self.assertEqual(len({str(p["beds"]) for p in self.data["open"]}), 3)
        for p in self.data["open"] + self.fixed:
            self.assertEqual(p["area"], 42.5)
            self.assertEqual(len(p["beds"]), 8)
        for p in self.fixed:
            self.assertEqual((p["w"],p["h"]), (8500,5000))
            self.assertEqual(p["door"], [2000,3000])
            self.assertEqual(p["window"], [200,4800])

    def test_bag_and_occupied_outlook(self):
        self.assertEqual([len(p["clear"]) for p in self.fixed], [8]*5)
        self.assertEqual([p["bag"] for p in self.fixed[:3]], [[1,5], list(range(1,9)), []])
        self.assertEqual(self.fixed[2]["outlook"], [13,0,13,0,39,46,39,46])

    def test_moving_observer(self):
        a,b = self.fixed[-2:]
        for p in (a,b):
            self.assertEqual(p["beds"][2][0]-(p["panels"][2][0]+p["panels"][2][2]), 950)
            self.assertEqual(p["metrics"][0]["peak"], 2)
        self.assertEqual([p["metrics"][1]["peak"] for p in (a,b)], [4,2])
        self.assertEqual(rooms05.exposure(800,1000)[1][1]["peak"], 3)
        self.assertAlmostEqual(a["metrics"][1]["seconds"][2], .45, places=2)
        self.assertEqual(b["metrics"][1]["seconds"][2], 0)
        self.assertGreater(a["outlook"][1], b["outlook"][1])

    def test_offline(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp)/"study.html"
            rooms05.build(path)
            html = path.read_text()
            self.assertNotIn("__STUDY__", html)
            self.assertNotIn("<script src=", html)
