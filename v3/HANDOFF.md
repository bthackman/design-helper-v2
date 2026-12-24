# Design Helper V3 · Current handoff

23 December 2026 · `v3-studio` · **WP00 complete · WP01 next**

[Roadmap](ROADMAP.md) · [Session instructions](../AGENTS.md) · [Prototype](README.md)

**Next action.** Start [WP01](ROADMAP.md#wp01-build-brief) by checking V2 for reusable area and program calculations. Then write the fictional room schedule and expected totals before implementing the CSV and HTML comparison. Keep the scope to sleeping-room net area. Four eight-place rooms give 200 m² at baseline, 170 m² for A and 176 m² for B. B exceeds the target by 6 m².

**Verified baseline.** [dc96dc0](https://github.com/bthackman/design-helper-v2/commit/dc96dc07481395401d686bb051d09edf69a0d27a) plus documentation only. Python 3.12.16, temporary copy of the three prototype files.

- `python -m unittest discover -s v3` passed all 7 tests.
- `python v3/studio.py v3/example.json` produced a nonempty local board.

**Limits.** The board shows prepared critique. Export notes before refreshing. Browser interaction, drawing integration and live practice remain unverified. WP01 implementation has not started.

**Direction.** Deliver the practical output first. Explore freely when the question calls for it. Test the handoff between the two with one design change across WP01–03. Keep real project evidence private.

At session end follow [the handoff procedure](../AGENTS.md#handoff). [Previous checkpoints](https://github.com/bthackman/design-helper-v2/commits/v3-studio/v3/HANDOFF.md).
