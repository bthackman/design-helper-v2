# Rhino route (live, sandbox)

Purpose: how Claude builds and checks 3D studies in Rhino 8 unattended (RhinoCode pipe + headless document), without touching the user's own Rhino session.

When to load: Step 4-5 studies that need 3D over the massing (structure bays, kit parts, rings, corridors), or when the user asks for a Rhino model or capture.

## Scope

- Rhino is a **sandbox**, not the record. Scripts and `.3dm` outputs live in a study's `_scripts/` (or a project sandbox folder). The user's sketch, Revit model or chosen page stays the record.
- Use it to see a study in 3D over the closed massing; the 2D HTML page remains the record of the study.
- Never open, edit or link files into the user's own Rhino documents.

## How it works

1. **Calc in system Python first.** A calc script reads the model report (or the study's JSON), computes the layout and checks (fit, clearances, statics if wanted), and writes a JSON + a check PNG + a text report.
2. **Build in Rhino.** A second script, run inside Rhino 8 (CPython), reads that JSON and builds the geometry in a **headless document** (`RhinoDoc.CreateHeadless`; set it as the script context doc; `ActiveDoc` is None over the pipe). Write with `WriteFile`, then write a log file.
3. **Launch a separate instance.** Start Rhino from PowerShell (`Start-Process` with `/nosplash` and a `/runscript` start-up script that loads the remote-script plugin). Launchers live in a path without spaces and `exec` the real script.
4. **Wait for the pipe.** Poll `RhinoCode list` until a `rhinocode_remotepipe_<pid>` appears. Then loop a tiny probe script that writes a file, until the file appears: the pipe can be listed before Python is ready.
5. **Send the build** with `RhinoCode --rhino <pipe> script <file.py>`.
6. **Read back.** Open the written `.3dm` (or re-read it in a second script) and measure what was built: tops, spans, clearances. Quote only these numbers (claims.md).
7. **Kill only your own PID** afterwards.

## Pitfalls

- RhinoCode prints no errors. Wrap the launcher's `exec` in try/except and write the traceback to a file; errors at module load land outside the script's own log.
- The `/runscript` start-up script runs under legacy IronPython: `open(..., encoding=)` fails there. Use it only to load the plugin; build over the pipe.
- Run one Rhino at a time. With another instance open (especially a frozen one), a new instance's Python may never come up. Ask the user to close theirs, or wait.
- A launch from Bash with `&` may never register the pipe; launch from PowerShell.
- Edit scripts with Python or the Edit tool, not PowerShell `Set-Content` (it writes a BOM that breaks `exec`).
- Never link DXFs into the user's files (the importer can freeze Rhino). Convert DXF → JSON in system Python, then rebuild as native `.3dm` blocks.
- Run `CullDegenerateFaces` on meshes built from triangulations before adding them, or `AddMesh` silently fails.
- Every launch shows a Rhino window on the user's screen. Do not launch during the user's meetings, and never take a screenshot to debug: list window titles instead.

## Rules that apply

- **Host-app unknowns (S6):** one change per round; one in-app check before coding a fix; render or build one bay before the set; mark "NOT YET RUN" until run.
- **Generator contract (S7):** stated objective; compass headings; symmetry flag; fit check against the closed massing and walls; preview before hand-over; "argued" vs "solver" labels; conventions read from data. Show both directions of a directional element.
- **Tests (S8):** the calc script's solver or checks get unit tests against hand results first; redirect machine paths; print the real artefact.
- **Statics** (optional, design-side): a schematic frame check may help choose between options. Check serviceability per member against its own span. Report counter-intuitive results plainly. It is never an engineering sign-off.
- **Scripting budget:** tag sessions with a stream word in HANDOFF; suggest prototype depth until an earns-its-place declaration exists (gates.md).

## From Rhino to Revit

When a Rhino study is adopted: the Rhino script exports one JSON (types + placements), then two pre-wired Dynamo graphs build families and place them (revit-route.md). The user's markups over a section or a Rhino view come back as solved variants with a new variant name.

## Capture for Current Design

A viewport capture or rendered view of an adopted study can be promoted (e.g. Massing/3D, if that slot was added). Put the image in `_inbox/` or the study folder, then promote on the user's yes. Scripted capture into `_inbox/` is deferred (C27).

## Worked example

The first alpha project's Rhino sandbox held numbered calc/build pairs: model report → JSON (system Python), then a Rhino build of the scheme with structure blocks placed from node frames; a ring layout with a small 3D frame check sweeping a few hundred variants; a corridor calc read from the model report's wall centrelines. Copy the calc → build → read-back pattern, not the code.
