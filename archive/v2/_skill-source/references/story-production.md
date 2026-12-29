# Step 6: Story + production, and Gate G5

Purpose: the audience leaves understanding the architecture. Build the talk and the sheets from the frozen model, on a time budget, with the experience thread carried from concept.

When to load: at Frame (to ask the format), at G2 and G3 (storyboard v0/v1, experience notes), on entering Step 6, at deck lock, before every run-through, and at G5.

Inputs: frozen model (G4), storyboard with experience notes, decision log with `from:` lines, the "explored and set aside" packages, review intake notes.

## Started early, not at the end

| When | What | Where |
|---|---|---|
| Step F | Ask the target format (default: Bluebeam 11×17 template), sheet cap and minutes; write them in the Frame block | Brief |
| Step 3 | Experience notes v1: stations, first view from each door, exposures; day-in-the-life shot list (PW7 for shot-list references) | Storyboard |
| G2 | Storyboard v0: narrative and sheet list (Coach) | Storyboard |
| Step 4 / G3 | Storyboard v1; experience notes updated after the arrival check | Storyboard |
| Step 5 | Day-in-the-life walkthrough names a model view per station | Storyboard |

**Experience checks live inside the storyboard** (no separate file). At every gate re-run: first view from each door, exposures per station, legibility before mystery, and the day-in-the-life shot list. Content is fixed early; rendering stays late.

## Rules for this step

- Nothing blocks. Skipped outputs are logged in HANDOFF; the user's say-so proceeds.
- Claims come from geometry (claims.md). Every number on a sheet has a check or a model view.
- One model version feeds every render. Changes after G4 follow L-Freeze (resolution.md): list the stale renders, prompts and sheets.
- Fonts are stored locally beside the page (OFL woff2). No CDN or web-font links in any deck or board. Verify by rendering with the network off.

## Order of work

1. **Section time budget, before any sheet.** Split the minutes by section. At least 50% goes to the architecture plus the day in the life. Context and process go fast. The practice timer scales by section weight, never evenly per slide.
2. **Sheet cap from the brief** (Frame block). Anything over the cap goes to the backup appendix.
3. **Storyboard from G2.** Start from the G2/G3 storyboard and its sheet list; do not restart.
4. **"What one point?" distil pass.** Every sheet answers it in one line. A sheet with two points splits or loses one.
5. **Vignettes: list → pick → batch render.** List every scene from the day-in-the-life stations and the first-view-from-each-door checks; sketch each lightly; the user picks; lock the set; render all of it in one batch from one model version. Record the model version on every render and prompt.
6. **Film (if in the format).** Geometry comes from the model (Revit, Rhino, Blender or Enscape base clips). AI restyles the environment only, with the building masked. **Never let AI repaint the building.** Run a cheap test package before paying for a tool. Image and video generation is not connected to Claude: Claude writes prompts as text; the user runs them.
7. **Decision sheets carry the trace.** Each architectural decision sheet prints its precedent → move line from the decision log `from:` line ("<precedent>: <rule> → <move>").
8. **Dropped directions.** Use "iterated away from this because…", with what it taught. Never "trashed", "killed" or "failed". The "explored and set aside" packages from G3 become backup slides.
9. **Backup appendix.** Dropped directions, extra process, technical detail, answers to predicted questions.
10. **Rehearsal timed by section.** Score each run against the section budget, not only the total. A run on time can still be too dense: check dwell.
11. **Bluebeam export last** (`python tools/bluebeam/layered.py <deck.html> <out.pdf>`; sheets are `section.sheet`, 1224 × 792 px). Pages → PNG with `shoot`, then the export. After export, open and save once in Bluebeam before sending to anyone without Bluebeam.

## Presentation Coach checklist

Runs automatically when the user says the deck is locked, and before each run-through. Claude fills it and reports gaps as warnings.

| # | Check | Pass when |
|---|---|---|
| 1 | Time by section | Each section's rehearsed time is within its budget; architecture + day in the life ≥ 50% |
| 2 | Dwell | Key architecture sheets get enough time to be read; no sheet flashes past under its content |
| 3 | One image, one point | Every sheet has a one-line point; the image carries it |
| 4 | `from:` trace | Every decision sheet names its precedent → move (or other origin) |
| 5 | Iterated-away language | Dropped directions say "iterated away from because…" |
| 6 | Colour-blind check | No red-on-green coding; each sheet checked under a deuteranopia simulation |
| 7 | Backup slides | Dropped directions and predicted questions have a backup slide |
| 8 | Parti in minute one | The concept sentence (parti in one sentence) is said in the first minute |
| 9 | Takeaways vs plan | Every stated takeaway matches the plan and model as drawn |
| 10 | Concept emphasis | On each drawing, the concept element carries the strongest weight, colour or material |
| 11 | Fonts local | Deck renders identically with the network off |

## Gate G5: Final review / delivery

- **Before the review** (juried and final reviews only, at most 2 predictions per project by default): about 10 prediction lines against the current deck, including one "challenge a locked decision" (roster skill). Expect delivery and narrative questions at a final.
- **After the review:** intake is automatic when notes are pasted (logs only, never acts). Score each prediction hit / partial / miss / **pre-empted** (pre-empted first). No formula.
- Fill the gate checklist page (gates.md).
- Then move to Step 7 close-out.

Voices: Presentation Coach (automatic, as above), Critic (final-stage quota: delivery and honesty).

## Current Design promotions

| Slot | Promote | Retires |
|---|---|---|
| Key view (only if added) | Hero vignette | Night read (stays in history) |

Ask "promote anything to Current Design?" at session end; promote only on a yes.

## Mode notes

- Studio: the deck is the deliverable; academic board layout with cited images; an invented client appears only on client sheets.
- Practice: client, board or DP packages; client-confidential naming rules for precedents.
- Competition: storyboard from day 1; boards read cold, so the one point per board must read without a speaker; name or motto fixed last.

See modes.md for the full table.
