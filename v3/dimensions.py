"""Read the shared dimensions file from a drawing or model script. Standard library only.

    from dimensions import load
    d = load("dimensions.json")          # every length in metres, every area in m²
    d["site"]["w"], d["scheme"]["blocks"], d["rooms"]["kitchen"]["rects"]

Run `python v3/dimensions.py dimensions.json` for an area schedule and a check of the file.
"""
import json
import math
import sys

SCHEMA = "design-helper-dimensions/1"
FACTORS = {"m": 1, "cm": .01, "mm": .001, "ft": .3048}
SITE = ("w", "d", "front", "back", "left", "right")
BLOCK = ("x", "y", "w", "d", "h")


def _number(value, where, low=-math.inf):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or value < low:
        raise ValueError(f"{where} needs a {'positive ' if low > 0 else ''}number.")
    return value


def _unique(items, where):
    ids = [item.get("id") for item in items]
    if any(not isinstance(i, str) or not i.strip() for i in ids):
        raise ValueError(f'Every entry in "{where}" needs an id.')
    if len(set(ids)) != len(ids):
        raise ValueError(f'"{where}" repeats an id.')
    return items


def covered(rects):
    """Area under a set of [x0, y0, x1, y1] rectangles, counting overlaps once."""
    xs = sorted({x for r in rects for x in (r[0], r[2])})
    total = 0
    for a, b in zip(xs, xs[1:]):
        end = -math.inf
        for y0, y1 in sorted((r[1], r[3]) for r in rects if r[0] < b and r[2] > a):
            total += (b - a) * max(0, y1 - max(y0, end))
            end = max(end, y1)
    return total


def parse(raw):
    if raw.get("schema") not in (SCHEMA, "design-helper-dimensions/2"):
        raise ValueError(f'Expected "schema": "{SCHEMA}".')
    if raw.get("units") not in FACTORS:
        raise ValueError('Set "units" to m, cm, mm or ft.')
    f = FACTORS[raw["units"]]
    size = lambda v, where, low=-math.inf: round(_number(v, where, low) * f, 5)
    area = lambda v, where: round(_number(v, where, 1e-9) * f * f, 5)
    given = raw.get("site", {})
    site = {k: size(given[k], f"Site {k}", 1e-9 if k in "wd" else 0) for k in SITE if k in given}
    if "target" in given:
        site["target"] = area(given["target"], "Site gross target")
    schemes = {}
    for o in _unique(raw.get("schemes", []), "schemes"):
        name = o.get("name") or o["id"]
        blocks = [{"id": b["id"], **{k: size(b.get(k), f"{name}, block {b['id']}, {k}", 1e-9 if k in "wdh" else -math.inf)
                                     for k in BLOCK}} for b in _unique(o.get("blocks", []), "blocks")]
        if raw["schema"].endswith("/2"):
            for block, source in zip(blocks, o["blocks"]):
                block.update(z=size(source.get("z", 0), "Elevation"), basis=source.get("basis", ""), use=source.get("use", ""))
        if not blocks:
            raise ValueError(f"{name} has no blocks.")
        schemes[o["id"]] = {"id": o["id"], "name": name, "blocks": blocks}
    rooms = {}
    for r in _unique(raw.get("rooms", []), "rooms"):
        name = r.get("name") or r["id"]
        rects = []
        for q in r.get("rects", []):
            if len(q) != 4:
                raise ValueError(f"{name} needs rectangles as [x0, y0, x1, y1].")
            q = [size(v, name) for v in q]
            if q[2] <= q[0] or q[3] <= q[1]:
                raise ValueError(f"{name} has a rectangle with no area.")
            rects.append(q)
        drawn = round(covered(rects), 5) if rects else None
        if "area" not in r and drawn is None:
            raise ValueError(f"{name} needs an area or rectangles.")
        rooms[r["id"]] = {"id": r["id"], "name": name, "block": r.get("block", ""), "rects": rects, "drawn": drawn,
                          "area": area(r["area"], name) if "area" in r else drawn}
    chosen = raw.get("chosen", next(iter(schemes), None))
    if schemes and chosen not in schemes:
        raise ValueError('"chosen" does not match a scheme.')
    return {"project": raw.get("project", ""), "revision": raw.get("revision", ""), "site": site, "rooms": rooms,
            "schemes": schemes, "scheme": schemes.get(chosen), "raw": raw}


def load(path):
    with open(path, encoding="utf8") as f:
        return parse(json.load(f))


def review(d):
    """Rooms drawn more than 5% off their brief, or outside the chosen scheme."""
    out = []
    blocks = [(b["x"], b["y"], b["x"] + b["w"], b["y"] + b["d"]) for b in d["scheme"]["blocks"]] if d["scheme"] else []
    for r in d["rooms"].values():
        if r["drawn"] is not None and abs(r["drawn"] - r["area"]) > r["area"] * .05:
            out.append(f"{r['name']} is drawn at {r['drawn']:.1f} m² against {r['area']:.1f} m² in the brief.")
        if blocks and r["rects"] and len({p.get("z", 0) for p in d["scheme"]["blocks"]}) > 1:
            out.append("Room containment unresolved across levels.")
            continue
        for a, b, c, e in r["rects"] if blocks else []:
            parts = [(max(a, k[0]), max(b, k[1]), min(c, k[2]), min(e, k[3])) for k in blocks]
            if covered([p for p in parts if p[2] > p[0] and p[3] > p[1]]) < (c - a) * (e - b) - .001:
                out.append(f"{r['name']} falls outside {d['scheme']['name']}.")
                break
    return out


def main(path):
    d = load(path)
    print(f"{d['project']} {d['revision']}".strip())
    for r in d["rooms"].values():
        print(f"{r['name']:<28}{r['area']:>8.1f} m²" + (f"{r['drawn']:>8.1f} m² drawn" if r["drawn"] is not None else ""))
    print(f"{'Total':<28}{sum(r['area'] for r in d['rooms'].values()):>8.1f} m²")
    if d["scheme"]:
        plates = d["scheme"]["blocks"]
        gross = sum(covered([(b["x"], b["y"], b["x"] + b["w"], b["y"] + b["d"]) for b in plates if b.get("z", 0) == z and b.get("basis") != "omit"]) for z in {p.get("z", 0) for p in plates})
        print(f"{d['scheme']['name'] + ', gross':<28}{gross:>8.1f} m²")
    problems = review(d)
    print("\n".join(problems) or "The file agrees with itself.")
    return bool(problems)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf8")
    if len(sys.argv) != 2:
        sys.exit("Usage: python v3/dimensions.py dimensions.json")
    try:
        sys.exit(main(sys.argv[1]))
    except (OSError, ValueError) as err:
        sys.exit(f"Not read. {err}")
