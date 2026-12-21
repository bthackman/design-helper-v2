# Revit route (live)

Purpose: how Claude works with Revit through pre-wired Dynamo graphs, so generated geometry, families and placements reach the user's model safely.

When to load: Steps 4-5 when the user models in Revit, or asks to place families, import massing, export a model report, or build elevations from sheets.

## How it works

Claude cannot drive Revit. Claude writes code; the user runs it and pastes the log back.

1. **Generator → JSON.** A system-Python generator in the study's `_scripts/` writes a JSON (types + placements) and a check PNG. Paths come from arguments, never literals (S1).
2. **Pre-wired graph.** Claude writes a `.py` and embeds the same code in a `.dyn` with numbered inputs (paths, scope, mode, Run = True) and a Watch node for the log. Ship graphs pre-wired; never ask the user to wire nodes.
3. **User runs it.** Manage → Dynamo, open the graph, set Run = True. The user pastes the Watch log if anything says ERROR, skipped or could not.
4. **Report mode first.** Any graph that edits the model has a `report` mode that changes nothing and selects what it would touch. Run that, read the log, then run the acting mode.
5. **Model report back.** A report graph exports `model.json` (masses, walls, roofs, rooms, levels, site furniture) plus a plan PNG. Every later study reads the report, not memory.
6. **Re-runs are safe.** Each graph replaces what it made last time (`keep` mode preserves the user's moves; `rebuild` replaces). The user closes and reopens a graph after its `.py` changes (Dynamo caches old code).

## Setup conventions

- Level 1 = site ground datum (internal 0). True heights live in shared coordinates; levels read them through the survey point. Do not put the building ~1 km above internal 0.
- The toposolid is hosted on a level just under the lowest ground, built from cleaned grid points, not raw contours.
- Shared parameters in one file so every model of the project carries the same fields (concept, room, zone, area).
- CAD links (site plan, 3D contours, analysis DXF) at Origin to Internal Origin, metres.

## Families and placement

- **Freeze → JSON + check image → family generator.** Mark every family or graph "NOT YET RUN in Revit" until the user has run it.
- Prefer native host-following elements (hosted components, toposolid subdivisions) over scripted shape edits. Ask that question before writing an edit script.
- When geometry must go in as data: build DirectShapes with Object Styles subcategories for materials (they cannot carry a Material parameter; say so up front). Ship a fallback chain of build methods, not one path.
- Each interchange element states one height rule: absolute top, height above grade, or height above the higher base.
- `supersedes` drops replaced zones at load on every run, so design rounds stack as files instead of rewrites.

## CPython3 / API gotchas (Dynamo 3.x)

- `.Name` on ElementTypes can fail; read it in a try, fall back to the type-name parameter.
- XYZ has no `+`/`-`; use `Add`, `Subtract`, `Multiply`.
- Wrap the main body in try/except that writes the traceback to OUT.
- Never implement a Revit callback interface (e.g. family load options) in a Python node: it can deadlock Revit. Load plainly; delete and reload families only when no instances are placed.
- A new reference plane needs a regenerate before it is dimensioned.
- One light source per family; light sources cannot follow parameters. Flex geometry outside the light.
- Debug from outside Revit with the Revit journal, the Dynamo logs, file timestamps and process CPU.

## Rules for host-app unknowns (S6)

- One change per round, so each test isolates one variable.
- For unknown host behaviour, ask for **one in-app screenshot** (glyph, family editor, render) before coding a fix. Do not guess twice.
- Render **one bay** before scripting a set (lighting, structure, screens).
- Quarantine unverified behaviour in its own family or type, so a failure stays local.
- Mark "NOT YET RUN" until it has run; list unverified assumptions in the log.
- Name things by what the user sees (the family, the screenshot), not internal run or branch names.

## Generator contract (S7)

Every generator that hands geometry to the model:
- states its objective (what it ranks by, and why);
- uses compass headings, not frame-relative left/right;
- raises a symmetry flag when output mirrors about an axis for no site or program reason;
- runs a fit check against the closed massing **and** the walls (and doors, routes, head height for structure);
- renders its own preview before hand-over;
- labels placements "argued" or "solver" (claims.md);
- reads conventions (wall centres, justification, roof slopes) from data, never assumed.

## Tests: mock-Revit harness (S8)

For any script that edits the model in bulk, or builds families, test first against a mock-Revit module:
- the mock fakes only real API names (checked against the API reference) and reproduces the relevant host behaviour (e.g. wall flip about the location line, sub-transaction rollback);
- the runner execs the real script unmodified on a real model report;
- **redirect every machine path** (templates, install folders), not just inputs, so tests cannot pass for the wrong reason;
- **print the real artefact** (generated file, IES, JSON), not only pass/fail;
- **mutant anchors assert they are found**, so a reworded line cannot silently disarm a mutant;
- depth follows S4: prototype = smoke test + check image; proven at one place = key tests; rolled out = full suite and mutants.

The mock cannot show rendering or host performance; that is what the one-bay render and the report-mode run are for.

Elevations: export the sheet, not the model (method in resolution.md).

## Worked example

The first alpha project's private Revit folder (outside the repo) held about 30 pre-wired graphs (site setup, massing import, model report, structure, lighting, topo, vignette views), a mock-Revit test folder, and a README with run steps per graph. Copy the pattern, not the code. Promoting the mock, graph builder, runner, interchange schema and report diff is deferred (C19) until a second project does Revit round-trips.
