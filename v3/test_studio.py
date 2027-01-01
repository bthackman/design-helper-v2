import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from studio import build, render


class StudyTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.data = json.loads(Path(__file__).with_name("example.json").read_text(encoding="utf8"))

    def page(self):
        return render(self.data, self.root)

    def test_reveal(self):
        before, after = self.page().split('<section hidden id="crit">')
        for option in self.data["options"]:
            self.assertIn(option["move"], before)
            self.assertNotIn(option["prediction"], before)
            self.assertIn(option["production"], after)

    def test_escape(self):
        self.data["title"] = "</title><script>alert(1)</script>"
        self.assertNotIn("<script>alert", self.page())

    def test_scope(self):
        self.data["options"] *= 3
        with self.assertRaises(ValueError):
            self.page()

    def test_evidence(self):
        del self.data["options"][0]["evidence"]
        with self.assertRaisesRegex(ValueError, "evidence"):
            self.page()

    def test_image(self):
        (self.root / "a.png").write_bytes(b"abc")
        self.data["options"][0]["image"] = "a.png"
        self.assertIn("data:image/png;base64,YWJj", self.page())

    def test_paths(self):
        for path in ["../outside.png", "missing.jpg", "remote.svg"]:
            self.data["options"][0]["image"] = path
            with self.assertRaises(ValueError):
                self.page()

    def test_build(self):
        source = self.root / "review.json"
        raw = json.dumps(self.data)
        source.write_text(raw, encoding="utf8")
        result = build(source)
        self.assertEqual(result.name, "review.studio.html")
        self.assertEqual(source.read_text(encoding="utf8"), raw)
        self.assertEqual(result.read_text(encoding="utf8"), self.page())
