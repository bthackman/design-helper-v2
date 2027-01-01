# Design Helper V3 development

Applies to V3 tool development on `v3-studio`. Keep project-specific design records separate. V1 and V2 are in `archive/`. Leave them, and `main`, unchanged unless explicitly requested.

## Resume

Read [v3/HANDOFF.md](v3/HANDOFF.md) at the latest remote branch tip, then the relevant package in [v3/ROADMAP.md](v3/ROADMAP.md). Check for newer commits, local work and conflicting changes before editing. Check the [live issues](https://github.com/bthackman/design-helper-v2/issues) and any designer-provided private research index against the handoff. Resume at the first unfinished acceptance check. Read only the files needed for that step. The architect may redirect the work.

## /handoff

Treat `/handoff` as a conversational request to checkpoint now. Also run this procedure at the end of every completed work-package session, even when the package spans multiple sessions. No reminder needed. This is a repository convention implemented by the working assistant.

1. Review the diff and the package acceptance criteria. Run relevant checks, including `python -m unittest discover -s v3`, `python v3/checks/test_browser.py` after any change to `v3/studio.html`, and the sample build where applicable. Record what actually ran. Keep generated boards out of Git.
2. Replace the current **development** handoff in `v3/HANDOFF.md`. Keep it short. Include date, package, status, tested revision or base plus changes, useful paths, observed results, untested items, decisions and next exact action. Label incomplete work explicitly. Advance only when acceptance criteria pass. Update the roadmap if scope changes.
3. Review the public diff. Include only intended tool changes, synthetic fixtures, tests and handoff. Exclude private design files, personal notes, client data, local paths, credentials and sharing links. Preserve unrelated work. For a partial session, checkpoint safe work and describe any unsaved gaps.
4. Commit and push the checkpoint to `v3-studio` with a subject such as `WP01 | checkpoint | verify area totals` or `WP01 | complete | schedule and comparison`. Include the handoff with the work. Use a fast-forward update. Stop on conflicting edits and never force-push. Skip duplicate checkpoints if nothing changed.
5. Read the remote branch back. Verify the commit and handoff contents. Report the commit link, tests, remaining risks and next action. If access or verification fails, report exactly what remains unpushed or unverified. A local commit alone is insufficient.

Use the commit containing the handoff as its checkpoint ID. Prior handoffs are available through the file's Git history.
