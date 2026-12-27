"""Recovery and drawing checks using disposable projects."""
import unittest
from argparse import Namespace
from pathlib import Path
from tempfile import TemporaryDirectory

import dorms
import json
import memory
import memory_demo
import schedule
import workspace
import workspace_demo
from memory import current

HERE = Path(__file__).parent


class ContinuityTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve() / "Trial"

    def test_backdated_plan_keeps_warning_and_blocks_acceptance(self):
        memory_demo.example(self.root)
        path = self.root / "current.yaml"
        data = current.load(path)
        current.retire(data, "section")
        current.dump(data, path)
        decision = Namespace(action="decide", id="room-a", status="working",
                             why="Check alignment", next="Check the plan")
        memory.checkpoint(self.root, decision)
        data["stale"]["plan-L1"] = "Check alignment"
        current.dump(data, path)
        before = memory.revision(self.root, data, "plan-L1")
        decision.status = "accepted"
        with self.assertRaisesRegex(ValueError, "before accepting"):
            memory.checkpoint(self.root, decision)
        memory_demo.drawing(self.root, "plan-L1", "Study/A0.png", 19)
        data = current.load(path)
        self.assertEqual(len(data["slots"]["plan-L1"]), 2)
        self.assertEqual(memory.revision(self.root, data, "plan-L1"), before)
        with self.assertRaisesRegex(ValueError, "before accepting"):
            memory.checkpoint(self.root, decision)
        memory_demo.drawing(self.root, "plan-L1", "Study/B0.png", 24)
        self.assertNotIn("plan-L1", current.load(path)["stale"])

    def test_orphaned_review(self):
        memory_demo.example(self.root)
        store = self.root / memory.STORE
        saved = {self.root/n: (self.root/n).read_bytes() for n in (memory.PAGE, memory.NOTE)}
        store.unlink()
        for state in ("missing", "[]"):
            if state == "[]":
                store.write_text(state)
            for action in ("resume", "refresh"):
                with self.subTest(action=action, state=state), self.assertRaisesRegex(ValueError, "history"):
                    memory.checkpoint(self.root, Namespace(action=action))
            with self.subTest(state=state):
                self.assertIn("Restore the history", workspace.build(self.root).read_text())
            for path, content in saved.items():
                self.assertEqual(path.read_bytes(), content)

    def test_empty_refresh_is_repeatable(self):
        workspace.create(self.root, "Blank", {})
        for action in ("refresh", "resume", "refresh"):
            memory.checkpoint(self.root, Namespace(action=action))
        self.assertFalse(workspace.collect(self.root, {})["issues"])

    def test_equal_totals_do_not_prove_room_fit(self):
        self.root.mkdir()
        src = self.root / "rooms.csv"
        for places, area in [(10, 50), (8, 50), (10, 42.5), (8, 42.5)]:
            with self.subTest(places=places, area=area):
                src.write_text((HERE/"rooms.csv").read_text().replace(
                    "A,Dorm,4,8,42.5,Net",
                    f"A,East,2,{places},{area},Net\nA,West,2,{16-places},{85-area},Net"))
                rows = schedule.compare(src, HERE/"brief.json")
                self.assertEqual(rows[1]["area_m2"], "170")
                specs = json.loads((HERE/"dorms.json").read_text())
                if places == 8 and area == 42.5:
                    dorms.validate(specs, rows)
                else:
                    with self.assertRaises(ValueError):
                        dorms.validate(specs, rows)

    def test_declined_fallback_and_brief_conflict(self):
        workspace_demo.example(self.root)
        brief = self.root / "0_Spine/00_Brief.md"
        brief.write_text("## Frame\n\n```\nunits: mm\n```\n")
        model = workspace.collect(self.root, {"active_study":"entry-b", "units":"feet"})
        self.assertIn("bed view", model["task"])
        self.assertTrue(any("mm" in i["text"] and "feet" in i["text"] for i in model["issues"]))
        self.assertEqual(workspace.collect(self.root, {"task":"Manual"})["task"], "Manual")
