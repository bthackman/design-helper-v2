# Design Helper V3 · Current handoff

27 December 2026 · `v3-studio` · **WP04 reliability checks passed · WP05 next**

[Roadmap](ROADMAP.md) · [Studio review 01](ROADMAP.md#studio-review-01) · [WP04 setup](WP04.md) · [Session instructions](../AGENTS.md)

## Studio review 02 · working direction

Use production support to free time for design study and independent judgment. In a pilot, record one extra investigation enabled, the decision the designer can explain unaided, and total production effort including setup and corrections. These are proposed tests, not measured gains.

- Keep Project as the organized record and Studio as the design workspace. Make the switch obvious. Use an optional floating navigator, search and filters over a lightweight site and model view. Phase supplies defaults. Reopen an earlier question without resetting project maturity.
- Prioritize a dedicated drawing board with pen and colour. Keep a reference overlay optional. Let successive traces share a fixed background until the designer requests a revision. Preserve the previous drawing, markups and branches. Leave precise modelling to the authoring tool.
- Support a first independent sketch, then ask about intent, challenge a self-imposed constraint and offer a reasoned alternative. Keep guest reviews limited to selected evidence. Track qualities lost as well as gained in a revision.
- Keep project records readable independently. Separate project history, optional personal learning and the reusable core. Preserve opposing critique and its provenance.
- WP05 trial after reliability checks: follow one occupant journey through comparable schemes. Test a site constraint and an experiential change. WP06–08 should preserve layered graphics through model updates and check HTML-to-PDF fidelity against a frozen milestone. Immersive creation and multidisciplinary simulation remain longer-term ideas.

## Checkpoint

Tested base `fd3fd1d` plus this change. Reproduced the failures in disposable projects. See [regressions](test_continuity.py) and [recovery](WP04.md#recovery-checks).

- Backdated imports preserve current warnings and block acceptance. Missing or empty history with surviving review files blocks resume and refresh. Studio warns. Empty projects still work.
- The schedule reports uniform room capacity and area. A mixed schedule can meet totals but cannot justify the repeated drawing. Studio flags conflicting Frame fields and skips declined tasks.
- The shared importer and Project template changed only on this branch. Project and Studio switch in the same tab. Rebuild snapshots to see changes.
- Python 3.12 passed 40 tests with `python -m unittest discover -s v3`. Built the example board and workspace demo. Local Chromium at 1440 px and 390 px with simulated touch exercised switching, comparison, previous, plan, brief, declined filter and corridor search. Physical device downloads, SharePoint execution and live project adoption remain untested.

## Next action · WP05

Start a paired test using the same eight-place brief. First leave the footprint open for an independent sketch and distinct spatial ideas. Then supply a fixed boundary and verify fit. Keep this separate from the real site trial. For the site trial, verify a constraint against a dated source, follow one occupant through both schemes and record a redraw prompted by an observed problem. Compare plan, section, massing and area. Retain the previous scheme and any quality lost. [Acceptance criteria](ROADMAP.md).
