"""Compare like-for-like room schedules offline. Areas are in square metres."""
import argparse
import csv
import json
import re
from decimal import Decimal, ROUND_HALF_UP, localcontext
from html import escape
from pathlib import Path

FIELDS = "scenario room_id rooms places_per_room area_per_room_m2 basis".split()


def label(value, field):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Missing {field}")
    value = value.strip()
    if value.startswith(("=", "+", "-", "@")) or not value.isprintable():
        raise ValueError(f"Unsafe spreadsheet text in {field}")
    return value


def number(value, field, integer=False):
    pattern = r"[0-9]{1,9}" if integer else r"[0-9]{1,9}(?:[.][0-9]{1,9})?"
    if not re.fullmatch(pattern, str(value)):
        raise ValueError(f"Invalid {field}: {value!r}")
    return int(value) if integer else Decimal(value)


def fmt(x):
    return format(x.normalize(), "f") if x else "0"


def compare(source, brief):
    return _read_schedule(source, brief)[0]


def check_instances(source, brief, scenario, instances):
    """Check one scenario against an explicit list of drawn room instances."""
    _, mappings = _read_schedule(source, brief)
    if scenario not in mappings:
        raise ValueError(f"Missing schedule for {scenario}")
    expected = mappings[scenario]
    counts = dict.fromkeys(expected, 0)
    seen = set()
    for item in instances:
        ident = label(item.get("instance_id"), "instance_id")
        if ident in seen:
            raise ValueError(f"Duplicate instance {ident}")
        seen.add(ident)
        kind = label(item.get("room_id"), f"room_id for {ident}")
        if kind not in expected:
            raise ValueError(f"No schedule mapping for {ident} ({kind})")
        _, places, area = expected[kind]
        if number(item.get("places"), "places", True) != places:
            raise ValueError(f"{ident} ({kind}) requires {places} places")
        if number(item.get("area_m2"), "area_m2") != area:
            raise ValueError(f"{ident} ({kind}) requires {fmt(area)} m²")
        counts[kind] += 1
    for kind, (count, _, _) in expected.items():
        if counts[kind] != count:
            raise ValueError(f"{kind} requires {count} drawn instances, found {counts[kind]}")


def _read_schedule(source, brief):
    config = json.loads(brief.read_text(encoding="utf-8-sig"), parse_float=str)
    if not isinstance(config, dict):
        raise ValueError("Expected a brief object")
    scope, basis, base, exclusions = (
        label(config.get(k), k) for k in ("scope", "basis", "baseline", "exclusions"))
    pct = number(config.get("reduction_pct"), "reduction_pct")
    if pct > 100:
        raise ValueError("Reduction must be between 0 and 100 percent")
    totals, seen, mappings = {}, set(), {}
    with source.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        if sorted(reader.fieldnames or []) != sorted(FIELDS):
            raise ValueError("Required CSV columns: " + ", ".join(FIELDS))
        for row in reader:
            try:
                if None in row:
                    raise ValueError("Extra column")
                name, room, count, places, area, kind = (label(row[k], k) for k in FIELDS)
                if kind.casefold() != basis.casefold():
                    raise ValueError(f"Expected {basis} basis, found {kind}")
                key = (name.casefold(), room.casefold())
                if key in seen:
                    raise ValueError(f"Duplicate room ID {room} in {name}")
                seen.add(key)
                count = number(count, "rooms", True)
                places = number(places, "places_per_room", True)
                area = number(area, "area_per_room_m2")
                if not count or not area:
                    raise ValueError("Rooms and area must be positive")
                mappings.setdefault(name, {})[room] = (count, places, area)
                t = totals.setdefault(name, dict(rooms=0, places=0, area=Decimal(0), types=set()))
                t["types"].add((places, area))
                t["rooms"] += count
                t["places"] += count * places
                t["area"] += count * area
            except ValueError as exc:
                raise ValueError(f"Line {reader.line_num}: {exc}") from exc
    if base not in totals or len(totals) < 2:
        raise ValueError("Include the named baseline and at least one alternative")
    if len({n.casefold() for n in totals}) != len(totals):
        raise ValueError("Use consistent scenario capitalization")
    start = totals[base]
    target = start["area"] * (100 - pct) / 100
    result = []
    for name in [base] + [n for n in totals if n != base]:
        t = totals[name]
        delta = t["area"] - target
        reduction = (start["area"] - t["area"]) * 100 / start["area"]
        if name == base:
            status = "Reference"
        elif t["places"] != start["places"]:
            status = "Capacity changed"
        else:
            status = "Over target" if delta > 0 else "Meets target"
        # Aggregate capacity and area alone cannot certify a repeated room drawing.
        places, area = next(iter(t["types"])) if len(t["types"]) == 1 else (None, None)
        result.append(dict(scenario=name, rooms=t["rooms"], places=t["places"],
                           area_m2=fmt(t["area"]), target_m2=fmt(target), delta_m2=fmt(delta),
                           reduction_pct=fmt(reduction.quantize(Decimal("0.01"), ROUND_HALF_UP)),
                           status=status, basis=basis, scope=scope, baseline=base,
                           target_reduction_pct=fmt(pct), exclusions=exclusions,
                           uniform_places_per_room=places,
                           uniform_area_m2=fmt(area) if area is not None else None))
    return result, mappings


def render(rows):
    first = rows[0]
    title = escape(first["scope"])
    body = []
    for r in rows:
        state = {"Reference": "ref", "Meets target": "pass"}.get(r["status"], "check")
        delta = r["delta_m2"]
        sign = "+" if Decimal(delta) > 0 else ""
        body.append(f"""<tr><th scope="row">{escape(r['scenario'])}</th>
<td>{r['rooms']}</td><td>{r['places']}</td><td>{r['area_m2']}</td>
<td>{r['reduction_pct']}%</td><td>{sign}{delta}</td>
<td><span class="{state}">{r['status']}</span></td></tr>""")
    return f"""<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · Area comparison</title>
<style>
*{{box-sizing:border-box}}body{{margin:auto;max-width:1060px;padding:5%;font:16px/1.5 Arial,sans-serif;color:#173a38}}
header{{border-top:5px solid;padding-top:12px;letter-spacing:2px;font-size:12px;font-weight:bold}}
h1{{font:normal clamp(35px,5vw,58px) Georgia;margin:28px 0 8px;overflow-wrap:anywhere}}
.stats{{margin:16px 0}}.stats td{{text-align:left;border:0;padding:0 10px 0 0}}
strong{{display:block;font-size:26px}}div{{overflow:auto}}table{{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}}
th,td{{text-align:right;padding:10px 7px;border-bottom:1px solid #bdccca}}
th:first-child,td:last-child{{text-align:left;overflow-wrap:anywhere}}thead{{font-size:13px;background:#edf3ef}}
span{{font-size:14px;font-weight:bold}}.check{{color:#994117}}.pass{{color:#006353}}.ref,small{{color:#526563}}
small{{display:block;margin:12px 0 16px}}footer{{border-top:1px solid;padding-top:14px;overflow-wrap:anywhere}}
@page{{size:A4 landscape;margin:15mm}}@media print{{body{{padding:0;font-size:14px}}div{{overflow:visible}}tr,footer{{break-inside:avoid}}}}
</style>
<header>DESIGN HELPER &nbsp; / &nbsp; AREA STUDY</header>
<h1>{title}</h1>{escape(first['basis'])} area · {first['target_reduction_pct']}% reduction from {escape(first['baseline'])}
<table width="100%" class="stats" role="presentation"><tr><td>Reference<strong>{first['area_m2']} m²</strong></td>
<td>Target<strong>{first['target_m2']} m²</strong></td>
<td>Places to retain<strong>{first['places']}</strong></td></tr></table>
<div><table width="100%" aria-label="Scenario comparison"><thead><tr><th>Scenario</th><th>Rooms</th><th>Places</th>
<th>Area (m²)</th><th>Reduction</th><th>Δ to target (m²)</th><th style="text-align:left">Result</th></tr></thead>
<tbody>{''.join(body)}</tbody></table></div>
<small>Positive Δ means extra area above target. Percentages round to two decimal places.
Results use unrounded areas and require unchanged capacity.</small>
<footer><b>Excluded</b> · {escape(first['exclusions'])}<p>Places are programmed quantities.
Check furniture fit, accessibility and code requirements separately.</p></footer></html>"""


def build(source, brief):
    source, brief = Path(source), Path(brief)
    with localcontext() as ctx:
        ctx.prec = 64
        rows = compare(source, brief)
    summary = source.with_suffix(".comparison.csv")
    report = source.with_suffix(".comparison.html")
    for out in (summary, report):
        if out.is_symlink() or (out.exists() and any(out.samefile(p) for p in (source, brief))):
            raise ValueError(f"Output conflicts with input or link: {out}")
    with summary.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    report.write_text(render(rows), encoding="utf-8")
    return summary, report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("brief", type=Path)
    args = parser.parse_args()
    try:
        print(*build(args.source, args.brief), sep="\n")
    except (ValueError, csv.Error, OSError) as error:
        parser.error(str(error))
