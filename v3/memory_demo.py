"""Build a disposable WP03 project. Refuses to use an existing target directory."""
import argparse
import json
from pathlib import Path
from argparse import Namespace

import dorms
import memory
from memory import current


def section(sill):
    # Same 8.5 m room, bed and eye as the WP02 section. 10 mm per SVG unit.
    floor, eye = 420, 345
    bottom = floor - sill/10
    clear = sill < 750
    colour = "#006957" if clear else "#ab4323"
    delta = abs(750-sill)
    label = f"{delta} mm above sill" if clear else f"{delta} mm below sill"
    beds = "".join(f'<rect x="{185+i*190}" y="370" width="90" height="50" fill="#cfdbd3"/>'
                   for i in range(4))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 540">
<rect width="1000" height="540" fill="#faf8f0"/>
<g font-family="Arial,sans-serif" fill="#18352f">
<text x="60" y="48" font-size="16">WP03    /    SECTION THROUGH BED 01    /    ASSUMED DIMENSIONS</text>
<text x="60" y="100" font-size="35" font-family="Georgia">Sill at {sill} mm</text>
<path d="M910 175 V140 H60 V420 H910 V{bottom}" fill="none" stroke="#18352f" stroke-width="9"/>
<path d="M910 175 V{bottom}" stroke="#338886" stroke-width="3"/>
{beds}<circle cx="230" cy="{eye}" r="6" fill="{colour}"/>
<path d="M230 {eye} H{960 if clear else 910}" stroke="{colour}" stroke-width="4"/>
<text x="230" y="326" font-size="18">Eye 750</text>
<text x="878" y="277" text-anchor="end" font-size="23" fill="{colour}">{label}</text>
<text x="60" y="478" font-size="18">Horizontal sightline · empty room · 8500 mm long · glazing head 2450 mm</text>
<text x="60" y="506" font-size="16">Schematic only. Screen furniture, people, bedding and window frames omitted.</text></g></svg>"""


def drawing(root, slot, name, day):
    data = current.load(root / "current.yaml")
    current.promote(root, data, root / name, slot, date=f"2026-12-{day}")
    current.dump(data, root / "current.yaml")
    current.render(root, data)


def example(root):
    root = root.resolve()
    root.mkdir(parents=True, exist_ok=False)
    (root / "0_Spine").mkdir()
    board = dorms.build(Path(__file__).parent, root / "Study")
    for sill in (550,900):
        (root / f"sill-{sill}.svg").write_text(section(sill), encoding="utf8")
    drawing(root, "section", "sill-550.svg", 21)
    drawing(root, "plan-L1", "Study/A1.png", 21)
    # Isolate the original bed section from the combined WP02 sheet.
    import fitz
    with fitz.open(root / "Study/WP02-Rooms.pdf") as pdf:
        pdf[0].get_pixmap(clip=fitz.Rect(9,185,209,258)*(72/25.4),dpi=144).save(
            str(root / "Study/bed.png"))
    spec = dict(id="room-a", title="Room A · test the open entry",
                board=board.relative_to(root).as_posix(),
                next="Compare A with B before selecting a direction.",
                outputs={"Bed 01":dict(file="Study/bed.png",slots=["section"]),
                         "Corridor":dict(file="Study/A1.png",slots=["plan-L1"])})
    (root/"study.json").write_text(json.dumps(spec, indent=2), encoding="utf8")
    memory.checkpoint(root, Namespace(action="register", spec="study.json"))
    memory.checkpoint(root, Namespace(action="decide", id="room-a", status="accepted",
                      why="Synthetic trial only. Keep the 42.5 m² footprint for further testing.",
                      next="Verify the bed view against the latest sill before revising the section."))
    drawing(root, "section", "sill-900.svg", 23)
    return memory.checkpoint(root, Namespace(action="refresh"))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("destination", type=Path)
    print(example(p.parse_args().destination))
