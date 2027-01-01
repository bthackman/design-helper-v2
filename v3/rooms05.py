"""Synthetic WP05 plan studies. All geometry in millimetres, origin at entry corner."""
import argparse
import json
from collections import deque
from dataclasses import astuple
from itertools import combinations
from pathlib import Path

import dorms
from dorms import Box
import schedule

HERE = Path(__file__).parent
BAG = Box(1500, 2000, 600, 400, 350)


def approaches(beds, panels, bag=False, size=800, step=50):
    """Translate an axis-aligned square on a grid, permitting edge contact."""
    blocks = beds + panels + ([BAG] if bag else [])
    start = (0, 2500-size//2)
    queue = deque([start])
    visited = {start}
    reached = set()
    while queue:
        x, y = queue.popleft()
        if not (0 <= x <= 8500-size and 0 <= y <= 5000-size):
            continue
        probe = Box(x, y, size, size, 1)
        if any(probe.overlaps(b) for b in blocks):
            continue
        for i, b in enumerate(beds, 1):
            if b.dx == 900:
                beside = x+size == b.x or x == b.x+b.dx
                aligned = b.y <= y <= b.y+b.dy-size
            else:
                beside = y+size == b.y or y == b.y+b.dy
                aligned = b.x <= x <= b.x+b.dx-size
            if beside and aligned:
                reached.add(i)
        for pos in ((x-step,y), (x+step,y), (x,y-step), (x,y+step)):
            if pos not in visited:
                queue.append(pos)
                visited.add(pos)
    return sorted(reached)


def exposure(gap, offset=500):
    room = dorms.Room(8500, 0)
    panels = dorms.Room(8500,1700).panels + [Box(4050, y, 50, 1400-gap, 1500) for y in (gap, 3600)]
    room.solids = panels  # Rays stay above the mattresses.
    samples = []
    for y in range(1000, 4001, 5):
        eye = (-offset, y, 1500)
        hits = []
        for x, side, z in room.targets:
            hits.append([room.ray(eye, (x, d if side < 2500 else 5000-d, z))[0] == "clear"
                         for d in range(200, 501, 50)])
        samples.append(([h[3] for h in hits], [any(h) for h in hits]))
    metrics = []
    for mode in (0, 1):
        rows = [pair[mode] for pair in samples]
        # Trapezoidal integration along 3 m of travel at 1 m/s.
        seconds = [round((sum(col)-(col[0]+col[-1])/2)*.005, 3) for col in zip(*rows)]
        metrics.append(dict(peak=max(map(sum, rows)), seconds=seconds))
    return panels, metrics


def outlook(targets, panels):
    result = []
    for i, start in enumerate(targets):
        blocks = panels + [Box(x-200,y-200,400,400,1000) for j,(x,y,z)
                           in enumerate(targets) if i != j]
        result.append(sum(all(b.intercept(start, (8500,y,750)) is None for b in blocks)
                          for y in range(250,4800,100)))
    return result


def plan(key, title, question, beds, panels, width=8500, depth=5000, metrics=None):
    solids = beds + panels
    if len(beds) != 8 or any(sorted((b.dx,b.dy)) != [900,2000] for b in beds):
        raise ValueError("Expected eight single beds")
    if any(min(b.x,b.y)<0 or b.x+b.dx>width or b.y+b.dy>depth for b in solids):
        raise ValueError("Furniture outside shell")
    if any(a.overlaps(b) for a,b in combinations(solids,2)):
        raise ValueError("Overlapping furniture")
    area = width*depth/1e6
    # One typical plan repeated four times in the synthetic option A schedule.
    instances = [dict(instance_id=f"{key}-{n}", room_id="Dorm", area_m2=area,
                      places=len(beds)) for n in range(4)]
    schedule.check_instances(HERE/"rooms.csv", HERE/"brief.json", "A", instances)
    targets = [(b.x+350,b.y+450,750) if b.dx==2000 else
               (b.x+450,b.y+(350 if b.y==0 else 1650),750) for b in beds]
    data = dict(key=key, title=title, question=question, w=width, h=depth, area=area,
                beds=list(map(astuple,beds)), panels=list(map(astuple,panels)), heads=targets,
                door=[depth//2-500,depth//2+500], window=[depth//2-2300,depth//2+2300])
    if (width,depth)==(8500,5000):
        data.update(clear=approaches(beds,panels), bag=approaches(beds,panels,True),
                    outlook=outlook(targets,panels), metrics=metrics)
    return data


def catalogue():
    across = dorms.Room(8500,0).beds
    along = [Box(x,y,2000,900,500) for y in (0,4100) for x in (100,2200,4300,6400)]
    mixed = [Box(x,y,900,2000,500) for y in (0,3000) for x in (200,2300)]
    mixed += [b for b in along if b.x>=4300]
    shared = plan("hall","Common floor","Does a wide shared floor invite gathering or leave the beds on display?",along,[])
    retreat = plan("pairs","Two territories","Can the back four withdraw without losing a connection to the group?",
                   mixed,[Box(4000,y,50,1700,1500) for y in (0,3300)])
    court = plan("court","Facing pairs","Where can two people sit together without occupying the route?",
                 [Box(x,y,900,2000,500) for y in (0,4250) for x in (250,2050,3850,5650)],
                 [],6800,6250)
    fixed = [plan("base","Across","What changes if the first bag is put away?",across,[]),shared,retreat]
    for gap in (800,650):
        panels, metrics = exposure(gap)
        fixed.append(plan(str(gap),f"Screen · {gap} mm","What can a person in Bed 2 see past the panel?",
                          across,panels,metrics=metrics))
    return dict(open=[court,shared,retreat],fixed=fixed,bag=astuple(BAG))


def build(output):
    template = (HERE/"rooms05.html").read_text(encoding="utf8")
    output.write_text(template.replace("__STUDY__",json.dumps(catalogue())),encoding="utf8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    build(parser.parse_args().output)
