# Step 4: Schematic, and Gate G3

Purpose: turn the G2 concept into a coordinated scheme (massing + space + structure choice + site pass 2) that proves the concept, in one program-first loop.

When to load: on entering Step 4 (after G2), on an L-Scheme or L-Part loop, and when preparing for G3 (midterm, SD sign-off or jury).

Inputs: G2 outputs (concept sentence, parti status, baseline layout, locked drivers), standing rules, the current brief version, the storyboard v0.

## Rules for this step

- Iterate freely inside the step. Nothing blocks: if an output below is skipped, log it in HANDOFF and proceed on the user's say-so.
- Claims come from geometry. Every area, height, fit, code or visibility claim carries a computed check or a model view beside it (see claims.md).
- The user's sketch or model is the record. A generated layout is an option until the user adopts it. If the user reworks a variant by hand or in Revit/Rhino, it gets a new variant name (study-conventions.md).
- Scripting is kept and budgeted. Suggest prototype depth until an earns-its-place declaration exists for the system (gates.md); the user may go deeper at any time. Tag scripting sessions with a stream word in HANDOFF.

## Precedent windows

Open each with one question on entry (precedent-method.md). 2-6 references; each leaves one line in the decision it informs: `from: <precedent> — <rule> → <move>`.

| Window | Question |
|---|---|
| PW2 Organisation/space | Adjacency, route, courts and cluster patterns that fit this program |
| PW3 Structure (choice) | Which systems look right at this scale; what is expressed, what is hidden |
| PW5 Materiality (concept) | What do the studies agree on; split by element; leads to the material concept sentence |

## The program-first loop

Massing and space planning are one loop, not two phases. Run it in this order and repeat:

1. **Program squares.** Rooms at true area from the current brief version, on a route or around courts. Label every output with the brief version.
2. **Fixed clusters.** Pairs or groups the user fixes (e.g. kitchen + hall + utilities) hold in every option. A layout that splits one is invalid, not a trade-off.
3. **Walk times.** Report walk time between key rooms at a stated pace (default 1.2 m/s), beside the adjacency check. This answers "how far can the parts pull apart?".
4. **Distributed services.** When parts separate, measure service-run lengths from the plant; prompt for satellite service rooms. Any new room goes back into the brief (version bump), not only into the script.
5. **Envelope over the layout.** Options for roof and enclosure drawn over the plan, not the other way round.
6. **Metrics, every option, same row.** Heated / covered (unheated) / open area, reported separately; the cap reads heated area. Area reconciled to the brief version (drawn vs brief, delta as a number). Conditioned links and corridors get a heated / sheltered / exposed call, not a yes/no.
7. **Arrival check.** For every entry door: "what is the first thing you see?" Answer from a plan sightline or an eye-level model view. An entry that faces a wall is a finding, logged as an OQ.
8. **Record.** The user's sketch or model becomes the plan of record; the model report (where a Revit route exists) drives every later study.

### Option fan-out

- Force real difference: different route, section, ground relationship or cluster logic. Three options sharing one parti are one option.
- Fan-out agents get the standing rules, locked drivers and brief version as constraints. They propose; they never edit the spine.
- Compile one page: each option's image isolated (no shared SVG ids), the same metric row for each, then "what they agree on / best move in each / what a merge keeps". Merge moves; never average options into a hybrid.
- Generators follow the generator contract (S7): stated objective, compass headings, symmetry flag, fit check against the closed massing and walls, preview before hand-over, "argued" vs "solver" labels.

### Variant pages and the baseline

- Variant page: one link, a variant table in the script, a fixed metric row per variant, newest on top, history in the script docstring (study-conventions.md).
- **Baseline lock.** When the user picks a layout to present from, mark it `baseline: locked` in the study header and log a decision. Later work is a revision against the baseline, with its delta stated.
- **Standing rules.** Rules the user sets during the loop (e.g. "pods always on exterior walls", "no tower") go into the drivers file's standing-rules section and are read by every generator. Re-test them at G3 against the parti: "does this rule serve the narrative, or only answer a past question?"

## Bounded structure pass

Scope is the same in every mode: choose a system and prove one bay. Do not turn this into an engineering module. Standard: "doesn't have to be engineering-realistic, but it must look right".

1. **System chosen** (PW3), with its `from:` line and the concept sentence that carries it.
2. **One bay proven** at one named place, in 3D over the closed massing where a model exists (the 2D page is the record). Read the enclosing walls, not just the mass boxes.
3. **Door and route clearance.** Nothing in a door opening (+150 mm); door-to-door walking bands kept clear; any member crossing a route checked against head height (2.1 / 2.4 m); leave a "gate" bay where a route crosses a kit line.
4. **Expressed vs hidden**, tagged from the start. Expressed structure is a design decision; hidden structure lives in the wall.
5. **No default mirroring.** Flag any symmetry that comes from code rather than site or program. Show both directions of any directional element (low end / high end) from the start; ask, don't assume.
6. Stop there. Rolling the system out is Step 5, after an earns-its-place declaration.

## Other outputs this step

- **Site pass 2** (site.md): the layer series that argues the position, a flows-and-arrival site plan, and the scheme checked against the boundary. If the layout crosses the boundary or can't be argued from the site, take loop L-Site.
- **Material concept sentence** (from PW5): one sentence, split by element (what is of the place, what is the journey). No swatch board yet; palette is Step 5.
- **VE "what survives".** If the budget cuts 10-15%, what goes first, and does the concept survive losing it? Measure the saving on the geometry (enclosure, envelope length, roof), not by estimate.
- **"Where is this experienced?"** for every kit part or repeated system: inside / outside / hidden, and the special places named. Default to simple everywhere, special at chosen places; the user names the places. A part that fails goes to L-Part.
- **Storyboard v1 by G3** (story-production.md): narrative, sheet list, experience notes updated (first view from each door, exposures, day-in-the-life shot list).

## Gate G3: Scheme (midterm or SD sign-off)

Claude fills the gate checklist page from HANDOFF, the decision log and intake notes (gates.md). Warn on gaps; the user's say-so proceeds and is logged in HANDOFF.

| Criterion | Present when |
|---|---|
| Comment → move table | Every open reviewer comment has a move, a "no, because", or a `defer-to-DD` OQ |
| Matrix of modes | Critics pull opposite ways: show the options as a matrix of modes. Never an averaged hybrid |
| Parked options | Packaged as "explored and set aside" backup: what, why set aside, what it taught |
| Earns-its-place declaration | One per system to be rolled out in Step 5 (concept sentence, where experienced, special places, proven at one place, one review or explicit override) |
| Scripting mirror | Sessions per stream vs visible in the deck/storyboard; flag at 3+ unless tagged `learning` |
| Experience notes | Updated in the storyboard: arrival view per door, exposures, day-in-the-life shots |
| Locked rules | Re-tested against the parti |
| Critic challenge | One locked decision challenged (roster skill) |

**Revision dream (after a review).** Input: the locked baseline, the review comments, the standing rules. Output: a comment → move table, a revised plan built on the existing generator or model (never a fresh start), a compare sheet, measured deltas, and a rules check. Every number comes from the geometry.

Voices: Critic panel (practitioner juror archetypes; experience, cost and commitment), Coach on the deck, Client. Run intake automatically when review notes are pasted.

## Named loops from this step

| Loop | Trigger | Returns to | Required sweep |
|---|---|---|---|
| L-Scheme | Space planning breaks the massing | Step 4 | Area reconciliation to the brief version; standing rules re-checked; a new Current Design version with its `why` |
| L-Part | A part fails "where experienced?" or a review | Step 4, prove at one place | Backup package "explored and set aside" |

## Current Design promotions

Ask "promote anything to Current Design?" at session end; promote only on a yes (`current.py promote <file> --slot <slot> --why ... --decision D-n`).

| Slot | Promote | Retires |
|---|---|---|
| Floor plan(s), one per level | Schematic plans | Concept layout |
| Section | Key section | Earlier section |
| Site plan | Position and flows plan | Layout on site |
| Massing/3D (only if added) | Massing view | Earlier massing |

The parti stays unless redrawn. Every massing reopen (L-Scheme) adds a version with its `why`. No change at G3 itself.

Tools: the Revit route (revit-route.md) and the Rhino route (rhino-route.md), project scripts in the study's `_scripts/`.
