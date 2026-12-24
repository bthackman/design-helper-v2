# Design Helper V3 · Current handoff

23 December 2026 · `v3-studio` · **WP01 complete · WP02 next**

[Roadmap](ROADMAP.md) · [WP01 results](WP01.md) · [Session instructions](../AGENTS.md)

**Next action.** WP02 · Draw A and B at the same scale. Establish explicit room dimensions, bed footprints, window and door locations and a common eye point. Label invented assumptions. Check area, furniture fit and privacy sightlines before pairing the plans with a section or eye-level study. Reuse studio.py. Flag missing viewpoints and scale mismatches.

**Verified** · Base a7472e8 plus this checkpoint. Python 3.12.16, isolated working copy.

- `python -m unittest discover -s v3` passed 15 tests including all 7 original tests.
- `python v3/studio.py v3/example.json` built the comparison board.
- `python v3/schedule.py v3/rooms.csv v3/brief.json` produced CSV and HTML. Baseline 200 m², A 170 m², B 176 m². All program 32 places. B exceeds target by 6 m².
- Reviewed a one-page A4 landscape rendering with MuPDF and three manual response trials. Chromium print behaviour and live practice remain unverified.

**Limits.** The schedule tests declared inputs. It cannot establish physical fit, privacy or compliance. No model connection yet. Keep generated outputs private.

At session end follow [the handoff procedure](../AGENTS.md#handoff). [Previous checkpoints](https://github.com/bthackman/design-helper-v2/commits/v3-studio/v3/HANDOFF.md).
