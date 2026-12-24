import argparse
import json
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

import memory
import memory_demo
from memory import current


class MemoryTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        (self.root/"0_Spine").mkdir()
        for slot in ("section", "plan-L1"):
            self.promote(slot, "one")
        for name in ("study.html", "bed.png", "entry.png"):
            (self.root/name).write_text("fictional fixture")
        self.spec = {"id":"dorm","title":"Test <room>", "board":"study.html",
                     "next":"Check window",
                     "outputs":{"Bed":{"file":"bed.png","slots":["section"]},
                                "Entry":{"file":"entry.png","slots":["plan-L1"]}}}
        self.register()

    def promote(self, slot, name):
        (self.root/f"{name}.svg").write_text(f"<svg><title>{name}</title></svg>")
        memory_demo.drawing(self.root,slot,f"{name}.svg",21)

    def register(self):
        (self.root/"spec.json").write_text(json.dumps(self.spec))
        self.call("register",spec="spec.json")

    def call(self, action, **args):
        return memory.checkpoint(self.root,argparse.Namespace(action=action, **args))

    def decide(self, status):
        return self.call("decide",id="dorm",status=status,why="Trial",next="Revisit")

    def test_selective_and_resume(self):
        self.decide("accepted")
        self.promote("section","two")
        saved = (self.root/memory.NOTE).read_bytes()
        cmd = [sys.executable,memory.__file__,str(self.root),"resume"]
        fresh = subprocess.check_output(cmd,cwd=self.root,encoding="utf8")
        self.assertIn("Bed · section revision changed", fresh)
        self.assertIn("Entry · unchanged",fresh)
        self.assertIn("Revisit",fresh)
        self.assertEqual(saved,(self.root/memory.NOTE).read_bytes())
        self.call("refresh")
        self.assertEqual(fresh.strip(),(self.root/memory.NOTE).read_text().strip())
        page = (self.root/memory.PAGE).read_text()
        self.assertIn("Test &lt;room&gt;",page)
        self.assertIn('class="pair"',page)
        self.assertIn(memory.PAGE,(self.root/"Project.html").read_text())

    def test_no_promotion(self):
        def snapshot():
            return {p:p.read_bytes() for p in self.root.rglob("*")
                    if p.is_file() and (p.name in ("current.yaml","Current-Design.html")
                                        or "_current" in p.parts)}
        before = snapshot()
        for status in ("declined","working","accepted"):
            self.assertIn("["+status+"]",self.decide(status))
            self.assertEqual(before,snapshot())
        events,_ = memory.read(self.root)
        self.assertEqual([e["record"]["status"] for e in events],
                         ["working","declined","working","accepted"])

    def test_recheck(self):
        self.promote("section","two")
        with self.assertRaises(ValueError):
            self.decide("accepted")
        self.call("review",id="dorm",output="Bed",why="Rechecked",next="Compare")
        self.assertIn("Bed · unchanged",self.decide("accepted"))
        events,_ = memory.read(self.root)
        self.assertIn("one.svg",events[0]["record"]["outputs"]["Bed"]["sources"]["section"]["file"])

    def test_missing_and_changed(self):
        (self.root/"study.html").write_text("Revised")
        (self.root/"entry.png").unlink()
        (self.root/"bed.png").write_text("Updated")
        text = self.call("resume")
        for word in ("Review board","output missing","output changed"):
            self.assertIn(word,text)
        with self.assertRaises(ValueError):
            self.call("review",id="dorm",output="Entry",why="Check",next="Wait")

    def test_same_path_and_retirement(self):
        data = current.load(self.root/"current.yaml")
        (self.root/data["slots"]["section"][0]["file"]).write_text("Edited")
        self.assertIn("section revision changed",self.call("resume"))
        current.retire(data,"section")
        current.dump(data,self.root/"current.yaml")
        self.assertIn("section missing",self.call("resume"))

    def test_stale(self):
        data = current.load(self.root/"current.yaml")
        data["stale"]["section"]="New roof"
        current.dump(data,self.root/"current.yaml")
        self.assertIn("New roof", self.call("resume"))
        with self.assertRaises(ValueError):
            self.call("review",id="dorm",output="Bed",why="Test",next="Wait")

    def test_guardrails(self):
        with self.assertRaises(ValueError):
            self.register()
        self.spec.update(id="other", board="../private.html")
        with self.assertRaises(ValueError):
            self.register()
        (self.root/memory.LINK).write_text("Existing shortcut")
        with self.assertRaises(ValueError):
            self.call("refresh")
        self.assertEqual((self.root/memory.LINK).read_text(),"Existing shortcut")

    def test_independent_board_without_register(self):
        with TemporaryDirectory() as tmp:
            self.root = Path(tmp).resolve()
            (self.root/"0_Spine").mkdir()
            (self.root/"study.html").write_text("Sketch")
            self.spec["outputs"] = {}
            self.register()
            self.assertIn("Standalone board",self.call("resume"))
            self.assertIn("declined",self.decide("declined"))
            self.assertFalse((self.root/"current.yaml").exists())
            self.assertFalse((self.root/"Current-Design.html").exists())
