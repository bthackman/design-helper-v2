# Design Helper V3 · Current handoff

23 December 2026 · v3-studio · **WP03 complete · WP04 next**

[Roadmap](ROADMAP.md) · [WP03 workflow](WP03.md) · [Session instructions](../AGENTS.md)

**Next action.** WP04 · Test both a blank project and a copy of an existing V2 project. Surface the active drawing, next task and consequential discrepancies. Combine phase studies and registered studies without duplicates. Test whether an older governing decision outranks five recent script edits. Leave native drawing history intact.

**Verified** · Base 3a547e5 plus WP03. Python 3.12 with v3/requirements-wp02.txt. All 29 tests passed. The sample board and the WP01–03 synthetic project built. A new Python process recovered the accepted study, next task and one flagged view. Working, accepted and declined states left the drawing register unchanged.

**Reproduce.** Run `python v3/memory_demo.py ../Room-study` in a new destination, then `python v3/memory.py ../Room-study resume`. Only Bed 01 should flag. The fake selection does not approve any actual design.

**Limits.** Refresh explicitly after changes. Dependencies are declared at drawing slot level. The Project page link was checked in generated data. Browser interaction, cloud sync and Revit remain unverified. Keep project data private. [Session close](../AGENTS.md#handoff).
