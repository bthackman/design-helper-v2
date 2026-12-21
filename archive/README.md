# Archive: v1 (2026-07 to 2026-09)

These files were archived on 2026-12-17 in fold-back package WP1, after the RAIC400 alpha test. The plan that replaces them is
`_foldback-2026-12/Fold-Back-Plan.html`. They are kept for history and are not part of the working tool. Nothing
outside `archive/` should depend on them.

## ui-2026-09/ — the Project Window and the Studios

**What it was:** `Project-Window.html` was a folder-picker shell with a phase rail, driver cards and a conscience panel.
Massing Studio and Test-Fit Studio were generated per project by `build-design-studio.js` and merged into
`Design-Studio.html`. Spine parsing, audit and self-tests ran in Node, and QA ran headless in Playwright (`_playwright/`).

**Post-mortem (evidence: `_foldback-2026-12/A3-Software-and-UI.md` §1, verified in the plan §B):**
- **Frozen before the alpha.** The last UI change was 09-10 and RAIC400 ran 09-22 to 12-17. It never learned what the
  project actually needed.
- **Showed the wrong things.** It showed Studios and phase templates. It could not see any of the ~100 HTML study
  pages where the real work lived, and RAIC400 never had a Studio file.
- **A second writer.** It was a read-write form competing with chat, where decisions were actually made and the spine
  actually written.
- **Stale, heavy data.** `state.json` froze on 10-18. The spine tables grew to 50-100 KB, which is unreadable in a panel.
- **Friction.** A folder picker every session. It needed Node, which is not installed on the work machine.
- **Polished before use.** It was built and tested headless on a pilot, not on a live project.
- **Ben's verdict:** "never felt friendly enough or easy to use - mostly just became a record of information."
  What was missing was a quick **Current Design** view of the latest site plan, plans and parti, with arrows back
  through earlier versions.

**Replaced by:** the read-only Current Design page (plan C8, WP3). Claude in chat stays the only writer.

## docs-2026-07-09/ — design documents for the v1 tool

The concept spec, the strategy map, the "dream" and two-stage-massing docs, the Project Window plan, the UI review, the
SKILL patches and the August session handoff. They describe a Studio-centred tool that RAIC400 did not use.
They are superseded by the fold-back plan and the v2 README.

**Carried forward from `Massing-Export-Roadmap.md` (unbuilt; backlog item C19, built only when a project needs it):**
- Rhino: headless `.3dm` export via `rhino3dm` (track B, R1). Note that RAIC400 instead drove Rhino 8 live via RhinoCode.
- Blender: the `import_massing.py` import engine plus a `.blend` template (track C). The template still lives in
  `_Export-Receivers/Blender`.
- Revit: `Massing-Import.dyn` plus `MassBox.rfa` remain in `_Export-Receivers/Revit` (kept dormant). RAIC400's richer
  Revit/Dynamo code is in its own private repo.
