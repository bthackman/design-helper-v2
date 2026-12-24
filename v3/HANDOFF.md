# Design Helper V3 · Current handoff

23 December 2026 · v3-studio · **WP02 complete · WP03 next**

[Roadmap](ROADMAP.md) · [Drawing study](WP02.md) · [Session instructions](../AGENTS.md)

**Studio review 01** · [Working preferences](ROADMAP.md#studio-review-01) captured after WP02. The room study was a detail iteration. A broad design trial remains open for WP05. Keep studies discoverable without promotion and distinguish acceptance from actual model implementation.

**Next action.** WP03 · Inspect tools/current.py and tools/project.py. In a disposable project, link a deliberately accepted synthetic study to a drawing revision, change the window, and flag the dependent bed view alone. Test that declining a study leaves the current drawing untouched. Add a read-only link and verify fresh-session recovery. No real option has been approved.

**Baseline** · e9adc03 plus roadmap, companion instructions and handoff edits. Python 3.12, reportlab 4.4.10 and PyMuPDF 1.26.6. Install v3/requirements-wp02.txt before full discovery.

- `python -m unittest discover -s v3` passed 21 tests. Original sample still builds.
- `python v3/dorms.py private-study` builds offline plates and board. Checked both A3 pages, reveal separation and comparison warnings. Browser interactions remain unverified.
- A and B show 8 and 4 target points at centre. With 1650 mm screens, A matches B there but exposes one more at 50 mm offset. Trial 1700 before accepting extra area.

**Limits.** Fixed synthetic fixtures, idealized doorway, empty beds. Room use and compliance unverified. Keep generated files private. [Session close](../AGENTS.md#handoff).
