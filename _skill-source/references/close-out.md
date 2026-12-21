# Close-out and fold-back (step 7)

Purpose: finish a project so the tool learns from it, the project leaves public reach, and the design's history is kept.

When to load: after G5 (final review or delivery), when a project goes dormant, or when the user says "close out".

## Rules

- Fill the checklist in `0_Spine/05_Close-Out.md` from the record (HANDOFF, `handoff/`, decision log, intake notes, Tool-Learnings). Do not ask the user to write it.
- Each item is done, or marked "skipped: <reason>". Like gates, nothing blocks; but the user should see every skipped line before the project is called closed.
- Write the draft, render it with `tools/md2html.py`, and open it in the browser.
- Promote nothing into the tool or the roster without the user's yes. Close-out lists candidates; the user picks.

## Checklist

### 1. Tool-Learnings disposition

For every line in the project's Tool-Learnings, give one disposition:

| Disposition | Meaning |
|---|---|
| adopt-text | Change skill text or a template (name the file) |
| adopt-script | Promote a script into `tools/` (see item 3) |
| defer | Real but waiting for its trigger (name the trigger) |
| reject | Project-specific or wrong; one-line reason |
| done | Already folded back during the project |

Also list the steps, gates and tool parts the project **skipped or didn't need**. That list is evidence for cutting.

### 2. Questions into the roster

- Collect the reviewer questions and Critic questions that worked (from intake notes and predictions marked hit or pre-empted).
- **De-projectify** each: strip the project name, site, client and any person. Keep only the general question.
- Test by hand: would it make sense on a different project type? If not, drop it.
- Propose the survivors for the roster skill's question set and archetype notes. Text only.

### 3. Script promotion candidates

- List scripts used in 3+ studies of this project, or matching a pattern from an earlier project (rule of three, S9 in study-conventions.md).
- For each: what it does, where it lives, which arguments it would need, which tests exist.
- Promotion into `tools/` happens in a scheduled tool session inside the tool's build budget, not now.

### 4. Project to private storage

- Confirm the project folder lives outside the public tool repo, in its own private repo, committed and clean.
- Remove any `.gitignore` exception in the tool repo that pointed at this project.

### 5. Scan clean

- Run `python tools/scan.py` on the tool repo, and on any folder about to be shared or published.
- Zero hits before closing. Hits are fixed, never waived.

### 6. Current Design final snapshot

- Leave `Current-Design.html` at its final state. Do not retire anything at close.
- Each slot's arrow history is now the **"how it evolved"** record for the portfolio and for fold-back. Offer one pass: any slot with an obvious missing step (a drawing that changed but was never promoted)? Backfill only with the user's yes, dated to when the drawing was made.
- Read the final deck's image list: renders and 3D views often never reached a slot. Offer `massing` and `key-view` backfill from it, and set the Frame block's `final:` line to the delivered deck.

### 7. Look-back (short)

- Gate dates: planned (Frame block) vs actual.
- Predictions: hits, partials, misses, pre-empted.
- Scripting mirror at the end: sessions per stream vs what showed.
- One-line takeaway: if a future project reads one sentence from this file, what should it say?

### 8. Open questions closed

- Every row in `03_Open-Questions.md` that is still open, parked or in progress gets an outcome: resolved (cite the decision it was settled by), superseded (what made it moot), or closed (not resolved by the end; one clause on what was left).
- Cite only decisions that are in the log. The Project page should then show 0 open.

## Dormant projects

Fill what is known, mark the status `dormant`, write one line on what would restart it, and still do items 4 and 5.
