# Dimensions file

One JSON file holds the lot, room and block sizes. The Studio reads it, and so can the scripts that draw plans, sections and 3D models, so a number is only ever typed once.

- **In the Studio:** open **Site & massing**, then **Dimensions file**, and choose the file. The Studio lists every value that differs. **Use the file's values** copies them in. **Save dimensions file** writes the Studio's values back out and keeps any entries it does not use.
- **In a script:** `from dimensions import load`, then `load("dimensions.json")`. Lengths arrive in metres. `python v3/dimensions.py dimensions.json` prints an area schedule and checks the file.

The browser cannot watch the file. Choose it again after it changes on disk. While values differ, **Review & delivery** lists the mismatch as an open check.

## Format

[dimensions.example.json](dimensions.example.json) is a complete example.

| Entry | Meaning |
|---|---|
| `schema` | Always `design-helper-dimensions/1` |
| `units` | `m`, `cm`, `mm` or `ft`. Areas use the same unit squared |
| `site` | `w` east–west, `d` north–south, setbacks `front` (north), `back` (south), `left` (west), `right` (east), and `target` gross area |
| `schemes` | Options, each with an `id`, a `name` and `blocks` of `id`, `x`, `y`, `w`, `d`, `h` |
| `chosen` | The `id` of the current scheme |
| `rooms` | `id`, `name`, brief `area`, optional `block`, and optional `rects` as `[x0, y0, x1, y1]` |

`x` runs east and `y` runs south from the north-west lot corner. Keep each `id` the same for the life of the project. Rooms drawn more than 5% off their brief, or outside the chosen scheme, are reported. This checks arithmetic, not walls, structure or code compliance.
