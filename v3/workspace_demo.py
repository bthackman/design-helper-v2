"""Assemble the Studio demonstration in a new directory, without touching source projects."""
import argparse
import base64
import json
import shutil
from argparse import Namespace
from pathlib import Path
from tempfile import TemporaryDirectory

import memory
import memory_demo
import workspace


def example(root):
    if root.exists():
        raise ValueError("Use a new folder")
    with TemporaryDirectory() as tmp:
        source = Path(tmp)/"Eight beds"
        memory_demo.example(source)
        shutil.copytree(source, root)
    # Simulate an older policy followed by less relevant technical changes.
    log = ["# Decisions", "", "### D-1 · 2026-10-03 · Keep the forest visible from bed",
           "status: locked", "why: Give each child a direct view out while lying down.", ""]
    for i in range(2,7):
        log.extend([f"### D-{i} · 2026-12-{i+10} · Revise export script {i}",
                    "status: working","why: Adjust file naming.", ""])
    memory.write(root,"0_Spine/02_Decision-Log.md","\n".join(log))
    folder = root/"4_Space-Planning"
    folder.mkdir()
    # A small, explicitly fictional rejected experiment linking to the B layout.
    (folder/"Entry.html").write_text("""<!doctype html><meta charset="utf-8">
<title>Screened entry</title><main style="margin:auto;max-width:800px;font:18px system-ui">
<p>DECLINED · FICTIONAL EXAMPLE</p><h1>Screened entry</h1>
<p>Keep the 1,600 mm screen as a reference. Test the shorter room before adding 6 m² across the project.</p>
<img width="100%" alt="Room B" src="data:image/png;base64,"""+
        base64.b64encode((root/"Study/B0.png").read_bytes()).decode()+'"></main>',encoding="utf8")
    (folder/"Corridor visibility.html").write_text("""<!doctype html><meta charset="utf-8">
<title>Corridor visibility</title><main style="max-width:1200px;margin:auto;font:17px system-ui">
<h1>Corridor visibility</h1><p>Same observer, two entrances. Green rays reach the pillow.
Rust rays stop at a screen. Compare the geometry before drawing conclusions about privacy.</p>""" +
        "".join('<img width="49%" alt="Option '+name+'" src="data:image/png;base64,'+
                base64.b64encode((root/f"Study/{name}1.png").read_bytes()).decode()+'">'
                for name in "AB")+"</main>",encoding="utf8")
    spec = dict(id="entry-b",title="Longer room · screened entry",next="Keep for reference",
                board="4_Space-Planning/Entry.html",outputs={})
    memory.write(root,"alternative.json",json.dumps(spec,indent=2))
    memory.checkpoint(root,Namespace(action="register",spec="alternative.json"))
    memory.checkpoint(root,Namespace(action="decide",id="entry-b",status="declined",
                      why="Test the shorter room before adding 6 m².",next="Keep for reference"))
    config = json.loads(Path(__file__).with_name("workspace.example.json").read_text(encoding="utf8"))
    config.update(active_slot="section",active_study="room-a")
    return workspace.build(root,config)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("destination",type=Path)
    print(example(p.parse_args().destination.resolve()))
