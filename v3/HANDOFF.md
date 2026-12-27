# Design Helper V3 · Current handoff

27 December 2026 · `v3-studio` · **WP04 follow-up · WP05 room study next**

[Roadmap](ROADMAP.md) · [Studio review 01](ROADMAP.md#studio-review-01) · [WP04 setup](WP04.md) · [Session instructions](../AGENTS.md)

## Studio review 02 · working direction

Use production support to free time for design study and independent judgment. In a pilot, record one extra investigation enabled, the decision the designer can explain unaided, and total production effort including setup and corrections. These are proposed tests, not measured gains.

- Keep Project as the organized record and Studio as the design workspace. Make the switch obvious. Use an optional floating navigator, search and filters over a lightweight site and model view. Phase supplies defaults. Reopen an earlier question without resetting project maturity.
- Prioritize a dedicated drawing board with pen and colour. Keep a reference overlay optional. Let successive traces share a fixed background until the designer requests a revision. Preserve the previous drawing, markups and branches. Leave precise modelling to the authoring tool.
- Support a first independent sketch, then ask about intent, challenge a self-imposed constraint and offer a reasoned alternative. Keep guest reviews limited to selected evidence. Track qualities lost as well as gained in a revision.
- Keep project records readable independently. Separate project history, optional personal learning and the reusable core. Preserve opposing critique and its provenance.
- WP05 trial after reliability checks: follow one occupant journey through comparable schemes. Test a site constraint and an experiential change. WP06–08 should preserve layered graphics through model updates and check HTML-to-PDF fidelity against a frozen milestone. Immersive creation and multidisciplinary simulation remain longer-term ideas.

## Checkpoint · issue review

Start with the [live issues](https://github.com/bthackman/design-helper-v2/issues) and any private research index provided by the designer. The ten issues (#2–11) have 34 acceptance checks. Passing automated tests alone does not complete the backlog.

Tested base `216eaaa` plus this change. See [regressions](test_continuity.py) and [recovery](WP04.md#recovery-checks).

- #2 · Historical import preserves the warning in live resume and Studio. A real replacement still requires review.
- #3 · Tested automatic and explicit selection with orphaned pages and restored history. Blank and unregistered V2 projects remain supported.
- #4 · A rejected schedule preserves prior exports and records failure in WP02-STATUS.txt. Status stays in the folder. Publication is per file, so interrupted builds require a fresh successful run. Mixed room instance checks use supplied records. Connect them to drawn instances in WP05.
- #5 · Declined tasks, explicit overrides, matching and conflicting Frame fields tested. Formal reviews appear separately from descriptive dates.
- Python 3.12 passed 43 tests with `python -m unittest discover -s v3`. Built example board and workspace demo. Chromium at 1440 px and 390 px with simulated touch exercised switching, comparison, plan, brief, filtering and search. #9 remains open for device downloads, note export, fallback and refresh checks. No live time or learning gains verified.

## Next action · WP05

Follow #6 and #8. Offer a neutral first view or immediate advice. Start a paired test using the same eight-place brief. First leave the footprint open for an independent sketch and distinct spatial ideas. Then supply a fixed boundary and verify fit. Include storage and occupied approaches. Test moving viewpoints and outlook before recommending screens. Keep this separate from the real site trial (#7). For the site trial, verify a constraint against a dated source, follow one occupant through both schemes and record a redraw prompted by an observed problem. Compare plan, section, massing and area. Retain the previous scheme and any quality lost. [Acceptance criteria](ROADMAP.md).
