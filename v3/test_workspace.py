from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
import json

import workspace as ws
import workspace_demo
from memory import current, project


class WorkspaceTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()/"Project"

    def test_blank(self):
        page = ws.create(self.root, "Hilltop", {})
        self.assertTrue(page.exists())
        state = ws.collect(self.root,{})
        self.assertEqual(state["name"],"Hilltop")
        self.assertEqual(state["drawings"],[])
        self.assertFalse((self.root/"current.yaml").exists())
        self.assertIn(dict(name="Studio",href="Studio.html"),project.find_boards(self.root))
        with self.assertRaises(FileExistsError):
            ws.create(self.root,"Other",{})

    def test_setup(self):
        cfg = {k:"test "+k for k in ws.FIELDS[:6]}
        cfg["scope"] = "Room </script> & study"
        ws.create(self.root,"Example", cfg)
        page = ws.build(self.root).read_text(encoding="utf8")
        self.assertNotIn(cfg["scope"],page)
        model = json.loads(page.split('id="model">')[1].split("</script>")[0])
        for key,value in cfg.items():
            self.assertEqual(model["context"][key],value)

    def test_v2_without_memory(self):
        root = self.root
        (root/"0_Spine").mkdir(parents=True)
        brief = root/"0_Spine/00_Brief.md"
        brief.write_text("## Frame\n```\nunits: mm\n```\n")
        file = root/"view.svg"
        file.write_text("<svg/>")
        data = current.load(root/"current.yaml")
        current.promote(root,data,file,"section",date="2026-10-04")
        current.dump(data,root/"current.yaml")
        current.render(root,data)
        project.rebuild(root)
        before = {p:p.read_bytes() for p in root.rglob("*") if p.is_file() and p.name!="Project.html"}
        ws.build(root)
        ws.build(root)
        model = ws.collect(root,{})
        self.assertEqual(model["active"],"section")
        self.assertEqual(model["context"]["units"],"mm")
        for path,content in before.items():
            self.assertEqual(path.read_bytes(),content)
        self.assertFalse((root/"_studio/history.json").exists())
        self.assertEqual(len(project.find_boards(root)),1)

    def test_join_and_ranking(self):
        workspace_demo.example(self.root)
        cfg = json.loads((self.root/ws.CONFIG).read_text(encoding="utf8"))
        data = ws.collect(self.root,cfg)
        self.assertEqual(len(project.collect(self.root)["decisions"]),6)
        self.assertEqual(data["active"],"section")
        self.assertEqual(data["reasons"][0]["id"],"D-1")
        self.assertEqual([i["title"] for i in data["issues"]],["Bed 01"])
        self.assertEqual([s["state"] for s in data["studies"]],["accepted","declined","phase study"])
        self.assertEqual(len({p["url"] for s in data["studies"] for p in s["pages"]}),3)
        self.assertEqual(len(data["drawings"]),2)
        active = next(d for d in data["drawings"] if d["slot"]=="section")
        self.assertIn("900",active["image"])
        self.assertIn("550",active["previous"]["image"])
        log = self.root/"_studio/history.json"
        snap = log.read_bytes()
        ws.build(self.root)
        self.assertEqual(log.read_bytes(),snap)

    def test_direct_before_keyword_and_retired(self):
        text = "\n".join(f"### D-{i} · 2026-10-0{i} · {title}\nstatus: {state}"
                         for i,title,state in [(1,"Window","locked"),(2,"Frame","working"),
                                               (3,"Window","superseded")])
        log = project.parse_decisions(text,{})
        self.assertEqual([d["id"] for d in ws.rank(log,"Window","D2")],["D-2","D-1"])
        self.assertEqual(ws.rank(log,"unrelated",""),[])

    def test_reserved_and_escape(self):
        ws.create(self.root,"Test",{})
        with self.assertRaises(ValueError):
            ws.available(self.root,"../outside.svg")
        for name in (ws.PAGE,ws.LINK,project.PAGE_NAME):
            path = self.root/name
            prev = path.read_bytes()
            path.write_text("user file")
            with self.assertRaises(ValueError):
                ws.build(self.root)
            self.assertEqual(path.read_text(),"user file")
            path.write_bytes(prev)
