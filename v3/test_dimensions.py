import copy
import json
from pathlib import Path
import unittest

from dimensions import covered, load, parse, review

EXAMPLE = Path(__file__).with_name("dimensions.example.json")


class DimensionsTest(unittest.TestCase):
    def setUp(self):
        self.raw = json.loads(EXAMPLE.read_text(encoding="utf8"))

    def test_example_agrees_with_itself(self):
        d = load(EXAMPLE)
        self.assertEqual(d["scheme"]["name"], "Garden wall")
        self.assertEqual(d["rooms"]["living"]["drawn"], 29)
        self.assertEqual(review(d), [])

    def test_other_units_give_the_same_metres(self):
        mm = copy.deepcopy(self.raw)
        mm["units"] = "mm"
        for k in ("w", "d", "front", "back", "left", "right"):
            mm["site"][k] *= 1000
        mm["site"]["target"] *= 1e6
        for b in (b for s in mm["schemes"] for b in s["blocks"]):
            b.update({k: b[k] * 1000 for k in "xywdh"})
        for r in mm["rooms"]:
            r["area"] *= 1e6
            if "rects" in r:
                r["rects"] = [[v * 1000 for v in q] for q in r["rects"]]
        a, b = parse(mm), parse(self.raw)
        for k in ("site", "schemes", "rooms"):
            self.assertEqual(a[k], b[k])

    def test_overlaps_count_once(self):
        self.assertEqual(covered([[0, 0, 2, 2], [1, 0, 3, 2]]), 6)

    def test_review_catches_size_and_position(self):
        self.raw["rooms"][0]["rects"] = [[0, 0, 5, 5]]
        self.assertEqual(len(review(parse(self.raw))), 2)

    def test_room_may_cross_touching_blocks(self):
        self.raw["chosen"] = "west"
        self.raw["rooms"] = [{"id": "a", "rects": [[7, 18, 11, 22]]}]
        self.assertEqual(review(parse(self.raw)), [])

    def test_bad_files_are_refused(self):
        for edit in (lambda r: r.pop("units"), lambda r: r.update(schema="other"), lambda r: r.update(chosen="none"),
                     lambda r: r["schemes"][0]["blocks"][0].update(w="12"), lambda r: r["schemes"][0]["blocks"][0].update(w=0),
                     lambda r: r["rooms"].append(r["rooms"][0]), lambda r: r["rooms"][0].update(rects=[[2, 2, 1, 1]])):
            raw = copy.deepcopy(self.raw)
            edit(raw)
            with self.assertRaises(ValueError):
                parse(raw)


if __name__ == "__main__":
    unittest.main()
