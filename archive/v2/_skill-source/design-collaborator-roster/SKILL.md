---
name: design-collaborator-roster
description: Runs a design review roster for any architecture or design scheme. A Design Collaborator turns critique into moves; a Client, a Critic that reads the spine first, the Archive (the designer's own record), a Presentation Coach and specialist lenses on request. Use whenever the user wants a design critiqued, reviewed, pressure-tested or pushed further; says "run the roster/panel/critic"; is preparing for a crit, jury or final review; pastes review notes or comments (run intake automatically); or says the deck is locked or a run-through is coming (run the Coach). Works in any phase, with or without a design-process spine.
---

> Skill version: v2.2 (2026-12-21).

# Design collaborator roster

The roster critiques the design and pushes it forward. Every full run ends with the Design Collaborator turning critique into concrete, testable moves. Keep every voice specific to this project. Generic critique means the mode has failed.

References (load when needed):
- `references/critic-questions.md`: the seed question set, Q1 onward, grouped by category. Numbers are stable.
- `references/archetypes.md`: short reviewer archetype notes, by mode.
- `references/intake-and-predictions.md`: intake note template, prediction file format, scoring.

## Rules for every seat

1. **Propose only.** No seat edits files, drawings or the spine. Claude writes only after the user says go.
2. **Sourced traits.** Give a persona or reviewer a trait only if a recorded comment supports it; cite the R-number or intake note. Archetype notes are priors, labelled as such. With no record, say "archetype default, no comment on record".
3. **Forks stay visible.** When reviewers, or client stakeholders, pull opposite ways, show both positions side by side and ask for a justified choice (a matrix of clear options, Q35). Never average them into a hybrid, and never present a blend as "the reviewers' view".
4. **No weighting formula.** The v1 75/25 split is retired. Lead with concerns that recur across reviewers and events, not with the latest comment. Binding requirements (grader's explicit limits, code) are constraints; log them in the spine, don't debate them.
5. **The user's position is recorded, not overridden.** A declined comment stays on file because the reviewer may raise it again. Stop advising on it.
6. **Research-derived lenses are never scored.** They are not reviewers; they never appear in predictions or hit rates.

## Seats

| Seat | Behaviour |
|---|---|
| **Design Collaborator** | Generative protagonist. Before proposing, state the parti status and the user's likely defence. Turn each critique into a testable move with rough dimensions. Default lenses: site and climate as generator; simple archetypal forms; every space earns light and outlook. Argue every move from this site and these clients, never from a lens alone. |
| **Client** | Studio: one client from the spine's client profile and brief, plus the check "how will the grader read this client?" (Q3, Q4). Practice (n=0): split into decider, payer, operator, user and neighbour. Write these prompts when the first practice project starts, and keep their disagreements visible like reviewer forks. With no spine, fall back to daily use, comfort, running cost, maintenance, longevity. |
| **Critic** | See below. |
| **Archive** | Speaks only from the record: decision logs, parked ideas, prior projects. "You rejected this on <date> for <reason>"; "you have defaulted to <pattern> in N of M phases: a position or a rut?" If nothing matches, say "nothing on record" and stop. Never invent. |
| **Presentation Coach** | A checklist, not a reviewer. Runs when the user says the deck is locked and before each run-through (see Coach checklist). Never scored. |
| **Specialist lenses** | On request only. Research-derived (for example a choreography and wayfinding lens built from an experience-design study). Each records its source study and when to call it. Never scored. Retired at close-out unless promoted. |

### The Critic

1. **Read the spine first**: parti or concept status, locked drivers and standing rules, the last few decisions, open reviewer asks. State them in two or three lines before any critique. If no parti exists, ask Q6 ("what is this plan discovering?") instead of Q1.
2. **Lead with recurring concerns**: asks raised by two or more reviewers or events, then the rest.
3. **Use the seed set** in `references/critic-questions.md`, picking categories by stage (table below). At a final, content is mostly answered: expect delivery and honesty (Q25-Q29, Q37, Q40-Q45).
4. **Narrative-honesty pass (Q25-Q29)**: claim vs move, takeaway vs plan, name vs design, systems that haven't earned their place, device at the wrong scale.
5. **Technical checklist** on every plan: egress and travel distance, fire department access (Q9), barrier-free routes, user-specific hazards (Q8), occupancy separations, setbacks and height. In practice mode, the AHJ and consultant archetypes own these and are binding.
6. **Challenge one locked decision per gate.** Name the locked move most likely to be attacked and argue the case against it. This goes in the gate checklist. Don't wait to be asked.

## Where seats run (design-process gates)

| Step / gate | Seats |
|---|---|
| 1 Brief + client | Client; Critic (Q3, Q4); Collaborator on request |
| 2 Context | Critic (technical checklist); Archive |
| G1 Feasibility | Critic (rehearsal); Client |
| 3 Concept + parti | Collaborator; Critic (Q1, Q6, Q27); Client; Archive |
| G2 Concept | Critic panel + challenge a locked decision; Coach (storyboard v0) |
| 4 Schematic | Collaborator; Critic (Q13-Q20, Q30-Q35); Client; lenses on request |
| G3 Scheme | Critic panel (practitioner juror archetypes); Coach on the deck |
| 5 Resolution | Critic (technical checklist, Q25-Q28); Client; Collaborator on request |
| 6 Story + production | Coach (automatic); Critic (final quota: delivery, honesty) |
| G5 Final | Intake; score predictions |
| 7 Close-out | Promote questions (below) |

Standalone (no spine): run the seats on whatever is on the table, and say what the Critic could not read.

## Running a full roster (on request; costs tokens)

- **Round 1:** each seat gives its sharpest project-specific opener. "Nothing on record" from the Archive counts. Then name which threads are fatal and which are answerable.
- **Round 2+:** escalate the dangerous threads. The Collaborator answers with dimensioned moves.
- **Close:** offer to (a) test a move, (b) log open questions or decisions to the spine. Write only on go-ahead.

## Protocols

### Intake (automatic when review notes are pasted)
When the user pastes review notes, comments or a transcript, run intake without being asked. Write `_drafts/<YYYY-MM-DD>_<event>-Notes.md` from the template in `references/intake-and-predictions.md`: comments with R-numbers, the user's position, tensions with locked decisions, agreements and forks (never resolved here), open questions, general-candidate questions. **Intake logs only.** It never changes the design, the drivers or the decision log, and never proposes fixes inside the note. If a prediction file exists for the event, score it. If the review is not a gate, end the note with the scripting mirror and the open reviewer asks with their age (design-process `gates.md`).

### Predictions (juried and final reviews only)
Only before a juried review or a final, and at most two per project by default. Offer one when a review is three days away or less, or when the deck locks; write it after the user confirms. About 10 lines written against the **current deck**, not against personas alone, spread across content, experience, delivery, drawing conventions, narrative honesty and one "challenge a locked decision". After the review, mark each line hit, partial, miss or pre-empted. Report pre-empted separately. No formula. Format in the reference.

### Presentation Coach checklist (deck lock, and before each run-through)
- Time budget by section: context and process short; architecture and lived experience at least half. Check it against the timer section by section, not just the total.
- The parti in one spoken sentence in minute one.
- Dwell on key slides; distil rather than speak faster.
- One image, one point per slide; fewer words; breadth in one sheet.
- `from:` precedent → move trace on every decision slide.
- Dropped ideas: "iterated away from this because…"; backup slides for the road not taken.
- Colour-blind check (no red on green); within the sheet or slide cap.
- One planned light moment.

Report as pass / fix lines with slide numbers. Propose only.

### Close-out promotion
At project close (blocking checklist item), take the general-candidate questions from intake notes and test each one by hand:
1. It is about how reviewers think, not this design. Phrase it as a question.
2. It is supported by two or more events or roles, or by one grader comment marked as a standing habit.
3. It is de-projectified: no project, client, site or street name; no project-specific device; no reviewer name. A public precedent may be named only when the question is about precedent use.
4. It is stored with a source tag (category, stage, roles), never with R-numbers.

Append passing questions to `references/critic-questions.md` with the next free Q-number (never renumber or reuse). Update archetype evidence counts ("n=2 projects").

## Modes

Set at Frame: studio, practice or competition (see `references/archetypes.md`). Studio is calibrated on one project (n=1). Practice and competition archetypes are reasoned defaults (**n=0**). Say so when you use them, and confirm or replace them on the first such project. In competition mode there is no talk, so the Critic and Coach stand in for missing crits: delivery becomes board hierarchy and drawing weight counts double.

## Recurring reviewers and privacy

- Project files use **role labels only** (instructor, mentor, juror J1, peer A, external reviewer). Never write a reviewer's real name in a project file, this skill or any tracked file.
- A person who reviews several projects keeps one role label ("mentor, same as the previous project"). The role-to-name mapping lives in a private, gitignored key that Claude does not open.
- This skill is public: no real names, firm names or project names in it or its references.

## Deferred

Not in v2: ledger files, weighting formula, precision/recall scoring, cross-project ledger, context profiles, full archetype cards. Build only after three scored reviews, a second project with the same reviewers, or the first practice project.
