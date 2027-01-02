"""Portable dimensions interchange. Run from the repository root."""

import copy
import unittest

from dimensions import parse, review


class SpatialLevels(unittest.TestCase):
    def setUp(self):
        self.data = dict(
            schema="design-helper-dimensions/2",
            units="mm",
            schemes=[
                dict(
                    id="test",
                    blocks=[
                        dict(id="g", x=0, y=0, w=8000, d=6000, h=3000),
                        dict(id="u", x=0, y=0, w=6000, d=6000, z=3000, h=2500),
                    ],
                )
            ],
            rooms=[dict(id="a", rects=[[0, 0, 1000, 1000]])],
        )

    def test_base_and_legacy(self):
        self.assertEqual(parse(self.data)["scheme"]["blocks"][1]["z"], 3)
        legacy = copy.deepcopy(self.data)
        legacy["schema"] = "design-helper-dimensions/1"
        legacy["schemes"][0]["blocks"].pop()
        self.assertFalse(review(parse(legacy)))

    def test_uncertain_room(self):
        self.assertTrue(any("unresolved" in s for s in review(parse(self.data))))

    def test_invalid_level(self):
        self.data["schemes"][0]["blocks"][0]["z"] = float("inf")
        with self.assertRaises(ValueError):
            parse(self.data)

    def test_duplicate_ids(self):
        self.data["schemes"][0]["blocks"][1]["id"] = "g"
        with self.assertRaises(ValueError):
            parse(self.data)
