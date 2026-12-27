"""WP02. Millimetres. x runs from entrance to window, y from lower to upper wall."""
import argparse
import json
from dataclasses import dataclass
from datetime import datetime, timezone
from decimal import Decimal
from tempfile import TemporaryDirectory
from itertools import combinations
from pathlib import Path

import schedule
import studio

WIDTH = 5000
WINDOW = (200, 4800, 550, 2450)
DOOR = (2000, 3000, 2100)
PILLOW = 750


@dataclass(frozen=True)
class Box:
    x: int
    y: int
    dx: int
    dy: int
    height: int

    def overlaps(self, other):
        return (self.x < other.x + other.dx and other.x < self.x + self.dx
                and self.y < other.y + other.dy and other.y < self.y + self.dy)

    def intercept(self, start, end):
        """First segment parameter touching a closed, floor-standing box."""
        lo, hi = 0., 1.
        for a, b, left, size in zip(start, end, (self.x, self.y, 0),
                                    (self.dx, self.dy, self.height)):
            if a == b:
                if not left <= a <= left + size:
                    return None
                continue
            u, v = sorted(((left - a) / (b - a), (left + size - a) / (b - a)))
            lo, hi = max(lo, u), min(hi, v)
            if lo > hi:
                return None
        return lo


def point(a, b, t):
    return tuple(x + t * (y - x) for x, y in zip(a, b))


class Room:
    def __init__(self, length, screen):
        self.length, self.screen = length, screen
        first = length - 7250
        self.beds = [Box(first + i * 1900, y, 900, 2000, 500)
                     for y in (0, 3000) for i in range(4)]
        self.targets = [(b.x + 450, 350 if b.y == 0 else 4650, PILLOW)
                        for b in self.beds]
        self.panels = [Box(first - 150, y, 50, screen, 1500)
                       for y in (0, WIDTH - screen)] if screen else []
        self.solids = self.beds + self.panels
        if any(b.x < 0 or b.y < 0 or b.x+b.dx > length or b.y+b.dy > WIDTH
               or b.dx <= 0 or b.dy <= 0 for b in self.solids):
            raise ValueError("Furniture outside room or invalid size")
        if any(a.overlaps(b) for a, b in combinations(self.solids, 2)):
            raise ValueError("Furniture overlap")
        if any(b.overlaps(Box(0, 2000, length, 1000, 1)) for b in self.solids):
            raise ValueError("Central aisle obstructed")

    def ray(self, eye, target):
        crossing = -eye[0] / (target[0] - eye[0])
        _, y, z = point(eye, target, crossing)
        if not (DOOR[0] < y < DOOR[1] and 0 < z < DOOR[2]):
            return "wall", crossing
        hits = [t for box in self.solids if (t := box.intercept(eye, target)) is not None]
        return ("screen", min(hits)) if hits else ("clear", 1.)

    def count(self, eye):
        return sum(self.ray(eye, p)[0] == "clear" for p in self.targets)

    def window_view(self):
        start = self.targets[0]
        end = (self.length, *start[1:])
        a, b, sill, head = WINDOW
        return (a < start[1] < b and sill < start[2] < head and
                all(box.intercept(start, end) is None for box in self.solids))


def validate(specs, rows):
    if [s.get("scenario") for s in specs] != ["A", "B"]:
        raise ValueError("Expected A and B in order")
    for s in specs:
        if s.get("scale") != 50:
            raise ValueError("Scale mismatch. Both drawings require 1:50")
        if not s.get("eye") or len(s["eye"]) != 3:
            raise ValueError("Missing corridor eye point")
        if s["eye"] != [-500, 2500, 1500]:
            raise ValueError("Eye point mismatch. Restore the common corridor station")
        name = s["scenario"]
        if any(type(s.get(k)) is not int for k in ("length", "screen")):
            raise ValueError("Use whole millimetres")
        row = next((r for r in rows if r["scenario"] == name), None)
        if not row or row["rooms"] != 4 or row["places"] != 32 or row["basis"] != "Net":
            raise ValueError("Expected the WP01 net schedule for four eight-place rooms")
        if row.get("uniform_places_per_room") != 8 or not row.get("uniform_area_m2"):
            raise ValueError(f"{name} requires uniform eight-place rooms with identical area")
        if Decimal(row["area_m2"]) * 1000000 != s["length"] * WIDTH * 4:
            raise ValueError(f"{name} disagrees with WP01 area")
    if [(s["length"], s["screen"]) for s in specs] != [(8500, 0), (8800, 1600)]:
        raise ValueError("Prepared critique requires the original geometry")
    return [Room(s["length"], s["screen"]) for s in specs]


def controls(eye):
    eyes = [(eye[0], eye[1]+d, eye[2]) for d in (-250, 0, 250)]
    return {(length, reach): [Room(length, reach).count(e) for e in eyes]
            for length in (8500, 8800) for reach in (0, 1600, 1650)}


def build(folder, output):
    """Validate and render separately so a rejected schedule leaves old drawings intact."""
    output.mkdir(parents=True, exist_ok=True)
    status = output / "WP02-STATUS.txt"
    if status.is_symlink() or (status.exists() and not status.read_text().startswith("WP02 · ")):
        raise ValueError("Existing status file belongs to another tool")

    def report(message):
        status.write_text(f"WP02 · {datetime.now(timezone.utc).isoformat()} · {message}\n",
                          encoding="utf8")

    report("IN PROGRESS · Treat all drawings as unverified.")
    try:
        with TemporaryDirectory(dir=output) as tmp:
            stage = Path(tmp)
            board = _render(folder, stage)
            for file in stage.iterdir():
                file.replace(output / file.name)
    except Exception as exc:
        report(f"FAILED · {exc}\nAny existing drawings are unverified. Do not use as a current export.")
        raise
    report("SUCCESS · WP02-Rooms.pdf and " + board.name)
    return output / board.name


def _render(folder, output):
    from plates import plate
    specs = json.loads((folder / "dorms.json").read_text(encoding="utf8"))
    rows = schedule.compare(folder / "rooms.csv", folder / "brief.json")
    rooms = validate(specs, rows)
    eye = specs[0]["eye"]
    counts = controls(eye)
    if not all(r.window_view() for r in rooms):
        raise ValueError("Pillow section changed. Review before publishing")
    if list(counts.values()) != [[7,8,7],[5,6,5],[5,4,5],[7,8,7],[5,4,5],[5,4,5]]:
        raise ValueError("Control results changed. Revise the critique")
    output.mkdir(parents=True, exist_ok=True)
    near = [Room(8500, 1650).count((-500, 2550, 1500)),
            rooms[1].count((-500, 2550, 1500))]
    if near != [5, 4]:
        raise ValueError("Near-centre sensitivity changed")
    plate(output / "WP02-Rooms.pdf", rooms, eye, counts, WINDOW, WIDTH, point)
    study = {
        "title": "Room for eight",
        "moment": "You arrive with a bag while someone is resting. Where do you look first? Now take the lower left bed and look towards the window.",
        "control": "Fictional rooms. Eight 900 × 2000 mm beds, 1000 mm aisle, 4600 mm glazing and the same drawing scale. B adds 300 mm at the entry and two 1600 mm screens. Open the PDF at A3 for 1:50.",
        "counter": "Try A with 1650 mm screens. From the centred station four pillow points remain visible, matching B within the 170 m² target. Shift just 50 mm along the corridor and screened A exposes a fifth point while B still shows four. At 250 mm both show five. Visibility is only a proxy for privacy.",
        "options": []}
    for i, room in enumerate(rooms):
        name = "AB"[i]
        study["options"].append(dict(
            move=["Open entry", "Screened entry"][i],
            image=name+"0.png", analysis_image=name+"1.png",
            scale=50, eye=eye,
            prediction=["The clear axis could help someone orient themselves quickly.",
                        "The first pair may feel less exposed while the window still draws you forward."][i],
            challenge=["Someone resting may feel on display.", "Someone entering with bags may value a deeper landing more than screening."][i],
            test=["Add screens to A. At 1600 mm six points remain visible from centre. Another 50 mm hides two more.",
                  "Remove the screens. All eight points become visible from centre despite the longer room."][i],
            evidence=f"{room.count(eye)} of 8 points visible from 500 mm outside the open door at 1500 mm height. Green reaches the point. Rust stops at the screen. The bed 01 ray clears the sill by 200 mm in an empty room.",
            production=["170 m² total. Draw the approach and door hardware with the screens in place.",
                        "176 m² total. Keep the extra 6 m² only if it earns its place in an occupied test."][i]))
    source = output / "rooms.json"
    source.write_text(json.dumps(study, indent=2), encoding="utf8")
    return studio.build(source)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    print(build(Path(__file__).parent, args.output))
