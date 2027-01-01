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
        self.assertIn("Check alignment", memory.checkpoint(self.root, Namespace(action="resume")))
        self.assertIn("Check alignment", workspace.build(self.root).read_text())
        memory_demo.drawing(self.root, "plan-L1", "Study/B0.png", 24)
        self.assertIn("plan-L1 revision changed", memory.checkpoint(self.root, Namespace(action="resume")))
        with self.assertRaisesRegex(ValueError, "before accepting"):
            memory.checkpoint(self.root, decision)
        self.assertNotIn("plan-L1", current.load(path)["stale"])

    def test_orphaned_review(self):
        memory_demo.example(self.root)
        store = self.root / memory.STORE
        saved = {self.root/n: (self.root/n).read_bytes() for n in (memory.PAGE, memory.NOTE)}
        original = store.read_bytes()
        store.unlink()
        for state in ("missing", "[]"):
            if state == "[]":
                store.write_text(state)
            for action in ("resume", "refresh"):
                with self.subTest(action=action, state=state), self.assertRaisesRegex(ValueError, "history"):
                    memory.checkpoint(self.root, Namespace(action=action))
            for selected in ("", "room-a"):
                with self.subTest(state=state, selected=selected):
                    page = workspace.build(self.root, {"active_study": selected})
                    self.assertIn("Restore the history", page.read_text())
            for path, content in saved.items():
                self.assertEqual(path.read_bytes(), content)

        store.write_bytes(original)
        self.assertIn("room-a", memory.checkpoint(self.root, Namespace(action="refresh")))
        self.assertNotIn("Restore the history", workspace.build(self.root).read_text())
        self.assertEqual(store.read_bytes(), original)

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
        self.assertIn("bed view", workspace.collect(self.root, {})["task"])
        self.assertEqual(workspace.collect(self.root, {"active_study":"entry-b", "task":"Manual"})["task"], "Manual")
        self.assertTrue(any("mm" in i["text"] and "feet" in i["text"] for i in model["issues"]))
        self.assertEqual(workspace.collect(self.root, {"task":"Manual"})["task"], "Manual")

    def test_review_dates_are_separate(self):
        workspace.create(self.root, "Trial", {})
        brief = self.root / "0_Spine/00_Brief.md"
        brief.write_text("## Frame\n```\nscope: Rooms\nunits: mm\nreviews: 2026-12-10 G1\ndeliverables: Plans\n```\n")
        before = brief.read_bytes()
        config = {"scope":"Rooms", "units":"mm", "dates":"Friday practice", "deliverables":"Plans"}
        model = workspace.collect(self.root, config)
        self.assertEqual(model["issues"], [])
        self.assertEqual(model["reviews"], "2026-12-10 G1")
        self.assertEqual(model["context"]["dates"], "Friday practice")
        config.update(scope="Site", units="m", deliverables="Section")
        model = workspace.collect(self.root, config)
        self.assertEqual({i["title"] for i in model["issues"]}, {"Scope", "Units", "Deliverables"})
        workspace.build(self.root, config)
        self.assertEqual(brief.read_bytes(), before)
        self.assertEqual(json.loads((self.root/workspace.CONFIG).read_text())["scope"], "Site")

    def test_failed_rebuild_preserves_previous_export(self):
        self.root.mkdir()
        out = self.root / "out"
        for name in ("rooms.csv", "brief.json", "dorms.json"):
            (self.root/name).write_bytes((HERE/name).read_bytes())
        board = dorms.build(self.root, out)
        previous = {p:p.read_bytes() for p in (board, out/"WP02-Rooms.pdf")}
        source = self.root/"rooms.csv"
        original = source.read_text()
        source.write_text(original.replace("A,Dorm,4,8,42.5,Net",
                                           "A,East,2,10,50,Net\nA,West,2,6,35,Net"))
        for dest in (out, self.root/"empty"):
            with self.assertRaisesRegex(ValueError, "uniform eight-place"):
                dorms.build(self.root, dest)
            self.assertIn("FAILED", (dest/"WP02-STATUS.txt").read_text())
        self.assertFalse((self.root/"empty"/board.name).exists())
        for path, content in previous.items():
            self.assertEqual(path.read_bytes(), content)
        source.write_text(original)
        dorms.build(self.root, out)
        self.assertIn("SUCCESS", (out/"WP02-STATUS.txt").read_text())

    def test_mixed_instance_mapping(self):
        self.root.mkdir()
        source = self.root/"rooms.csv"
        source.write_text((HERE/"rooms.csv").read_text().replace(
            "A,Dorm,4,8,42.5,Net", "A,East,2,10,50,Net\nA,West,2,6,35,Net"))
        rooms = [dict(instance_id=str(i), room_id="East" if i < 2 else "West",
                      places=10 if i < 2 else 6, area_m2=50 if i < 2 else 35)
                 for i in range(4)]

        def check(items):
            schedule.check_instances(source, HERE/"brief.json", "A", items)

        check(rooms)
        for change in (dict(room_id="North"), dict(room_id=""), dict(places=8),
                       dict(area_m2=49), dict(instance_id="1")):
            with self.subTest(change=change), self.assertRaises(ValueError):
                check([dict(rooms[0], **change), *rooms[1:]])
        with self.assertRaisesRegex(ValueError, "West"):
            check(rooms[:2])
        with self.assertRaisesRegex(ValueError, "East"):
            check(rooms + [dict(rooms[0], instance_id="extra")])
