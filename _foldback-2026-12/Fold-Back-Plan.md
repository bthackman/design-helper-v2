# Design Process Tool v2: fold-back plan from the RAIC400 alpha

**Rev B** · 2026-12-17 · **Author:** synthesis agent (A5), revised after an independent red-team review · **Inputs:** 00-Ben-Answers (binding, items 1-10), A1 Critical Elements, A2 Order of Operations, A3 Software and UI, A4 Personas, Red-Team-Review; checked against `_skill-source/`, project `Tool-Learnings.md` (TL), `Reviewer-Persona.md` (RP, R1-R78), project `HANDOFF.md` (HO) and the decision log (DL).
**Public-safe:** role labels only; the employer is "the practice"; the Windows account is `<user>`. `_private/` was not opened.
**Reading key:** A1 §3 = report A1, section 3. "Cn" = change ID in section E (IDs kept from Rev A so section J still points correctly). "WPn" / "DWPn" = MVR / deferred work package in section K. "Bn" / "Ln" = decision in section L. "RTn" = red-team finding n (section M).

### Rev B changelog (after the red team)

- **Build split in two.** A **minimum viable rebuild (MVR)** of six packages: risk fixes, archive the old UI, the skill rewritten as text, one Current Design script, three already-reused scripts copied as they are, and a paper replay. Everything else is **deferred until project 2 shows the need twice**. The rule of three now applies to the tool itself (RT1).
- **Skill first, toolkit after** (RT4).
- **Ceremony cut to what survived RAIC400** (RT2):
  - Session end = one HANDOFF entry + "promote anything to Current Design?".
  - A gate = one checklist page Claude fills from the record, read in under 2 minutes.
  - The study header has 4 fields.
  - Decisions get one optional `from:` line, replacing `source:` + `origin:`.
  - Predictions are made only before juried and final reviews.
  - No state file.
- **Current Design** (RT3, RT11):
  - Manual "promote this" from chat is the primary path, from any source via `_inbox/`. Auto-promotion is secondary.
  - 4 default slots.
  - Promoted images are copied, not pointed to.
  - Baseline and post-freeze marks are dropped.
  - Retired versions stay in the arrow history (tested).
- **Nothing blocks scripting** (RT7, Ans. 5). "Earns its place" is a declaration, and gates warn. One review on the part, or Ben's say-so, is enough.
- **Fixed:** priority inversions (RT5), wrong dependency IDs (RT6), the double backfill (RT8), ordering slips and the command list (RT12).
- **Labelled n=0 and deferred** (RT9): persona machinery, context profiles, the Record page, the status file, the interchange, and the Explorer-based folder argument. The mode-variant table stays as text.
- **Decision list rebuilt** (RT13): 8 decisions before the MVR, defaults written into the skill unless Ben objects, and the rest later. Added: the alpha-2 project and the rebuild budget.
- **New section M** answers each red-team finding.

## A. Executive summary

- **Build less, sooner.** Rev A repeated the old UI's mistake. It built about 20 commands, a persona system and a Revit interchange before any second project had used them. Rev B builds a **minimum viable rebuild (MVR)** of about 10 sessions:
  - risk fixes;
  - archive the old UI;
  - rewrite the skill as text;
  - one Current Design script;
  - copy the three scripts RAIC400 already reused, as they are;
  - a paper replay test.

  Then alpha 2 starts. Everything else waits until project 2 shows the need twice.
- **The order is gated-iterative** (Ans. 7): Frame → Brief/Client → Context → **G1 Feasibility** → Concept/Parti → **G2 Concept** → Schematic (massing + space + structure choice + site pass 2) → **G3 Scheme** → Resolution → **G4 Design freeze** → Story/Production → **G5 Delivery** → Close-out. Each gate is one checklist page that Claude fills from the record. Gates **warn; they never block**.
- **New phases for work RAIC400 did outside the tool:**
  - Concept/Parti, with a one-question name test at G2 (R78);
  - Story/Production, with a section time budget, a sheet cap and a storyboard from G2 (R31, R75-R77);
  - a bounded structure pass: choose the system, prove one bay.
- **Precedent windows** (Ans. 8). On entering each phase, Claude asks one question: "any references for this move?" A window is 2-6 references, each written as one line, "rule → the move it informs", inside the decision-log entry. The trace the final reviewers asked for (R71, R72) is just those lines.
- **Scripting is kept and never blocked** (Ans. 5).
  - Before scaling a system, Ben declares the concept sentence that carries it, where it is experienced, and whether it is proven at one place.
  - At each gate, Claude reads HANDOFF and reports sessions per stream against what the next review judges.
  - Both are mirrors, not gates.
- **Current Design is the one page** (Ans. 9, 10).
  - Four default slots: site, parti, floor plans, section.
  - Each slot shows the latest version, with arrows to step back through dated versions.
  - The main path is one sentence in chat: "promote this as the L1 plan". It works from any source: a generated page, a Revit or Rhino export, a phone photo of a sketch, or a Miro export dropped into `_inbox/`.
- **Bookkeeping is cut to what survived RAIC400:**
  - session end = one HANDOFF entry + a promotion prompt;
  - a 4-field study header;
  - one optional `from:` line per decision;
  - predictions only before juried and final reviews;
  - no hand-kept state file.
- **Package 0 is risk control, before anything else:**
  - the installed skill is the July version;
  - ~30k lines of Revit/Dynamo code have no version control;
  - the tool repo has 264 uncommitted changes;
  - 35 tracked files in the public repo contain the Windows account name.

## B. Spot-check of load-bearing claims

| # | Claim (report) | What I checked | Result |
|---|---|---|---|
| 1 | The installed `design-process` skill is a stale July version (A3 §1.7) | Synced plugin copy vs `_skill-source` | **Verified.** Installed SKILL.md 18,365 B vs 35,410 B; phase-4 1,540 B vs 17,303 B; phase-3 5,685 B vs 21,366 B; no `state.json` mention; latest date stamp 2026-07-11. Sync timestamp is 12-14, but the content is July. |
| 2 | The UI was last changed 09-10 (A1 §0, A3 §0) | File mtimes and git log on `_UI` | **Verified, with a nuance.** App files are dated 08-28 to 09-10. The last git commit touching `_UI` is 10-18, but it only changed 2 QA-scratch files (6 lines). |
| 3 | Node is not installed (A3 §1.4) | PATH, Program Files | **Verified.** Not on PATH; no `nodejs` folder. |
| 4 | The Windows username is in tracked files of the public repo (A3 P9) | `git grep -l` | **Verified: 35 files** (31 under `Projects/`, 2 `_UI`, 2 `_Export-Receivers`). |
| 5 | `state.json` frozen 10-18; five phase templates blank (A1 §0) | File content; diff against `_templates/` | **Verified.** `updated: 2026-10-18`, massing "in-progress", space planning "not-started". All five files are byte-identical to their templates. |
| 6 | About 40 HANDOFF sessions 11-13 to 12-06, mostly scripting (A1 §0.2) | HANDOFF headings | **Verified (36 headings).** Most are Rhino/Revit structure, dorm, corridor and lighting work. |
| 7 | Revit/Dynamo code outside any git repo (A3 P2) | `git rev-parse` in that folder | **Verified.** Not a repository. Also verified: 264 uncommitted changes in the tool repo; `_foldback-2026-12/` is not gitignored (so this plan is public). |
| 8 | Skill source last committed 09-28 (A3 §0) | git log | **Verified.** |
| 9 | 22 storyboard rounds in two days (A1 §5) | HO headings | **Partly verified.** Rounds 1-18, versions 9→28, on 10-28 and 10-29, after the 10-27 start. |
| 10 | 27 files in `_drafts/` (A1 §7) | Count | **Partly verified.** 23 `.md`, plus `.html` twins. |
| 11 | Roster has four voices and a fixed 75/25 critic weighting (A4 §1.1) | Roster SKILL.md | **Verified.** I did not check the claim of duplicated text. |
| 12 | 419 code files / ~84k lines in the project (A3 §4.1) | Not counted | **Not verified.** The order of magnitude fits the folder listing. Treat it as an estimate. |

**Consequence of #1.** Some "the skill rule didn't hold" lessons may come from rules Claude never loaded. The rebuild does not depend on resolving this, but WP0 adds a version line that Claude checks at session start, so it can't recur.

## C. Reconciliation: where the reports agree and where they conflict

### C.1 Consensus (consolidated)

| Theme | A1 | A2 | A3 | A4 | Ben |
|---|---|---|---|---|---|
| Add a concept/parti phase; the name drove the design (R78) | §1.1 | D2, §3.2 step 3 | — | Q27 in question set | — |
| Gate formal systems before scale-up (R40-R43, R73) | §1.2 | D8, D10, L-Part | — | "challenge a locked decision" | Ans. 5 (as the channel) |
| Precedent → move trace (R71, R72) | §1.3 | D1 two passes | `precedents:` in study header | Coach check | Ans. 8 (windows) |
| Presentation phase with time budget (R31, R75, R77) | §1.5 | step 6, G4 | `dpt bluebeam` | Presentation Coach | — |
| Experience thread / day in the life (R34, R36, R76) | §1.4 | step 5 | — | EXP category, Q21-Q24 | — |
| Review intake protocol, critics propose only | §1.10 | gates = external reviews | — | §2.5 | — |
| Program-first massing; space planning inside massing | §1.8 | D7 | Studios unused | Q36 | — |
| Kill Studios / Project Window | §2 | — | §1, Option A | — | Ans. 2 |
| Derive state; HANDOFF + studies are the record | §1.7 | — | data model 1-5 | — | — |
| Late driver lock, working/retired states | §1.11 | D4 | — | — | Ans. 7 |

### C.2 Conflicts and recommendations

| # | Conflict | Side 1 | Side 2 | Recommendation and reason |
|---|---|---|---|---|
| X1 | **Phase skeleton** | A1: 7 topic phases (client, site, concept, massing+space, structure, materiality, presentation) plus cross-cutting strands | A2: gated-iterative F-7 with G1-G5 | **A2's skeleton, A1's content.** Ben accepted A2's gates (Ans. 7). A1's structure, materiality and lighting become bounded passes inside Schematic and Resolution, not phases. That avoids re-creating the "structure as a 3-week phase" sink (A1 §1.12 caution). |
| X2 | **Name discipline** | A1: move-origin tag + challenge at gates; hard quarantine optional | A2: neutral codename until G2; client brand labelled "identity" | **`from: name` tag + one name-test question at G2 by default; codename optional** (B5). In studio the branded client sheet is graded (RP R34 landed), so banning the name costs real marks. The tag plus the G2 question catches R78 at lower cost. Competition: name or motto fixed last (A2 §3.5). |
| X3 | **`state.json`** | A2: holds mode, review calendar, deliverables, external sequence (hand-set) | A3: derive it; "if a field can't be derived, it doesn't belong" | **Neither file, for now.** A Frame block at the top of the brief holds the hand-set inputs. `state.json` is killed. A derived status file is deferred until something needs to read it (RT9). |
| X4 | **Mock-test depth** | A1: 200+ tests on a questioned system was waste; gate test depth | A3: mock-Revit harness is Tier 1 (caught real bugs; highest loss risk) | **Advise depth by gate state; promote the harness when C19 triggers.** Prototype = smoke test + check image. Proven at one place = key tests. Rolled out = full suite and mutants. The harness is cheap once promoted; the waste was depth before the system earned its place. |
| X5 | **Persona prediction** | A1: kill the prediction score as a success metric | A4: prediction v2 with precision, recall, "pre-empted" | **Keep predictions as a pre-review checklist, only before juried and final reviews.** Mark each line hit / partial / miss / pre-empted; no formula. A4's rescoring (about 6 of 9 pre-empted at the final) shows the value was in prompting fixes, which is A1's point. Precision/recall and calibration are deferred until 3 or more scored events (RT2, RT9). |
| X6 | **Effort-vs-grade check** | A1 §1.6: flag streams over X sessions not in the deck | Ben Ans. 5: keep scripting time | **A mirror, never a block.** Claude computes it from HANDOFF stream tags at each gate. Streams tagged `learning` are reported but not flagged. |
| X7 | **Precedent depth** | A1 §1.14: just-in-time by default; full campaign optional | A2 D1: two passes (typology, concept) | **Ben Ans. 8 supersedes both:** a typology sweep plus windows per phase. A1's "full campaign" survives as the optional deep-search mode for an unknown typology or a competition. |
| X8 | **Ledger and log format** | A4: markdown table or CSV (leans CSV) | A3: heading-per-entry for DL and OQs | **Heading-per-entry for the decision log and OQs in new projects.** Review comments stay in intake notes (A4 §3.3 template); a structured ledger is deferred. RAIC400 migration is deferred (L1). |
| X9 | **Persona file location** | A4: `_skill-source/personas/` + `Library/personas/` | A3: repo layout `skill/...` with no Library | **MVR: everything lives as prompt text inside the roster skill** (question set, short archetype notes). When C12's machinery triggers, archetype and context files ship with the roster skill and the sanitized general ledger goes in `library/personas/`. Per-person notes stay in `_private/` (local only). |
| X10 | **Gate ownership** | A2: gates are external reviews; the self-critic is a rehearsal | Current skill: self-run critic is the gate | **A2.** Real gates on RAIC400 were external reviews (A2 table row G). When no external review exists (competition, a solo phase), the Critic plus the Coach stand in, and the gate output list is the same. |
| X11 | **Structure in practice** | A1: bounded pass; don't build an engineering module | A2 Q5: system choice + one proven bay, then hand off to consultants? | **Same scope in all modes:** system choice, one proven bay, door and route clearance, expressed vs hidden. Generators stay optional design-side tools. In practice the structural consultant is binding (L6). |
| X12 | **Library / vault promotion rituals** | A1: little evidence they ran; keep only at close-out | A4: general-ledger promotion at close-out, blocking | **Agree; close-out only.** Fold-back is a close-out checklist item so the 12-17 situation (persona §3 staged all term) doesn't repeat; it warns, like every other check. |
| X13 | **What the landing page shows** | A3: "Project Home" with state, newest studies, blocking OQs, last ~10 decisions, changes since last session | Ben Ans. 9: a "Current Design" quick view with only the latest key drawings; "strip all overkill" | **Ben's answer wins.** Current Design is the one page. A3's Record content is deferred; until then Claude answers "what's open?" in chat from HANDOFF and the logs (RT9, E.2). |

## D. Design principles for v2 (each from evidence)

| # | Principle | Evidence |
|---|---|---|
| P1 | **Conversation is the only writer.** Claude writes files on the go-ahead. Browser pages are generated, read-only and opened from a link printed in chat. | `_UI` unused, 101 generated HTML pages used (A3 §1); Ben Ans. 2 |
| P2 | **Gate by evidence, not by sequence.** Free iteration inside a step; gates show what is missing and warn; back through a named loop with a sweep. | A2 §2 net reading (errors were gating errors); Ans. 7 |
| P3 | **Prove at one place, review, then scale.** Applies to kits, structure, lighting, the dissolve, generators and test depth. | R40-R45, R73; TL 11-16, 12-03, 12-17 |
| P4 | **Effort is not evidence.** Every system and move names the driver or concept sentence that carries it, and its origin (site, client, precedent, reviewer, name). | TL 12-17; R73, R78 |
| P5 | **Claims come from geometry.** No area, height, fit, code or visibility claim without a computed check or a model view next to it. | Eight incidents (A1 §1.9) |
| P6 | **Design for what the next review judges.** Experience and delivery are built from concept onward, not at the end. | R36 open ~30 days; final 6 of 8 comments delivery or narrative (A4 §2.8) |
| P7 | **Record what actually happens, with the least bookkeeping.** HANDOFF, studies and logs are the record; Claude fills checklists from them. Anything not kept up for 4 weeks gets deleted. | `state.json`, 5 blank templates (verified, §B) |
| P8 | **Channel scripting, don't suppress it.** Budget it, declare before scaling, promote what repeats; never block it. | Ans. 5; A3 P1 (same-name modules copied ×22) |
| P9 | **Calibrated, sourced critique.** No persona trait without a cited comment; forks never averaged; the critic reads the spine first and attacks locked decisions on schedule. | A4 §1.2-1.3; TL 10-25 |
| P10 | **Public tool, private projects.** No project in the public repo; a scan runs before every commit and publish. | 35 files with the username (verified); earlier student-ID incident (TL) |
| P11 | **One stack.** Python for tools; vanilla JS only inside generated pages. | Node absent; all working scripts Python (A3 P7) |
| P12 | **Mode-aware, not mode-specific.** One core sequence with studio, practice and competition adapters set at Frame. | Ans. 3; A2 §3.5 |
| P13 | **One glance shows where the design is.** A single current-state page holds the latest key drawings only. Every phase promotes into it and retires what it replaces. | Ben Ans. 9; Window showed blank forms and tables, never the drawings (A3 §1.1) |
| P14 | **The tool earns its place too.** Build only what a project has used twice; everything else waits for its trigger. | RT1; Window built ahead of any use (A3 §1.5) |

## E. Ranked change list

IDs are kept from Rev A. The rank is the build order of value. **Ships as** says what carries the change: skill text, a template line, or a script. No MVR item depends on a deferred one (RT5).

### E.1 Minimum viable rebuild (ranked)

| Rank | ID | Change (Rev B scope) | Why / evidence | Size | Ships as | Depends on |
|---|---|---|---|---|---|---|
| 1 | C22 | **Skill router rewrite** (<12 KB) + phase references + a `version:` line; Claude checks the installed version line against the source at session start | Installed copy is the July version (§B1); A3 §4.5, P4; chat is where Ben works (Ans. 2); RT4 | M | Skill text | WP0 |
| 2 | C21 | **Privacy**: projects out of the public repo; one-off scan script (username, practice name, reviewer key read locally, IDs, claude.ai links, EXIF GPS) | §B4 (35 files); A3 P9, §5 | S-M | WP0 + `tools/scan.py` | — |
| 3 | C1 | **Gated-iterative order** with named loops; each gate = one checklist page Claude fills from HANDOFF, the decision log and open asks; gates warn | Ans. 7; A2 §3.2-3.3; RT2, RT7 | M | Skill text | C22 |
| 4 | C8 | **Current Design page**: 4 default slots, latest by default, arrows through dated versions, manual promote from chat as the main path, `_inbox/` for outside sources; old UI archived | Ans. 9, 10, 2; A3 §1.1; RT3, RT11 | M | `tools/current.py` + static page | — |
| 5 | C2 | **Concept/Parti phase**: sort ideas as concept/parti/purpose/element; merge, not winner; demote; one-sentence concept at G2 (parti diagram optional); name test = one question at G2 on every `from: name` decision | A1 §1.1; A2 D2, D6, §3.4; R5, R24, R78 | M | Skill text | C1 |
| 6 | C3 | **"Earns its place" declaration** before scaling a system + **scripting mirror** Claude computes from HANDOFF stream tags at each gate | A1 §1.2, §1.6; A2 D8, D10; R40-R43, R73; Ans. 5; RT7 | S | Skill text | C1 |
| 7 | C4 | **Precedent windows**: typology sweep at the start, one question on each phase entry, 2-6 references, each written as one line "rule → move" in the decision entry's `from:` line; cards optional | Ans. 8; A1 §1.3, §1.14; R71, R72; RT10 | S | Skill text + decision template line | C1 |
| 8 | C6 | **Story/Production phase**: ask the format at Frame; sheet cap from the brief; section time budget (≥50% architecture + day in the life); storyboard from G2; distil pass; backup sheets; Bluebeam export as the last step | A1 §1.5; A2 step 6; R31, R65, R74-R77 | M | Skill text + existing bluebeam script | C1, C9 |
| 9 | C7 | **Claims-from-geometry rule** and "argued" vs "solver" labels (the model-report contract is deferred with C19) | A1 §1.9; eight incidents in TL | S | Skill text | C22 |
| 10 | C12 | **Roster as prompt text**: critic reads the spine first, proposes only, retire the 75/25 weighting, seed question set (A4 §3.1), challenge one locked decision per gate | A4 §1.3, §3.1; A1 §1.10; TL 10-25, 11-16 | S-M | Skill text | C22 |
| 11 | C18 | **Automatic review intake** when notes are pasted (A4 §3.3 template, logs only) | A4 §2.5; TL review intake | S | Skill text | C12 |
| 12 | C13 | **Presentation Coach** as a checklist that runs at deck lock and before run-throughs | A4 §2.8; delivery at every jury | S | Skill text | C6 |
| 13 | C14 | **Massing + space as one program-first loop**; Revit and Rhino routes documented as live | A1 §1.8; A2 D7; TL fold-back #2, #3 | M | Skill text | C1 |
| 14 | C15 | **Bounded structure pass**: system choice + one proven bay; door/route clearance; expressed vs hidden; no default mirroring | A1 §1.12; A2 D8; TL 11-16, 11-21 | S | Skill text | C3 |
| 15 | C16 | **Drivers rework**: philosophy (optional), working/locked/retired, lock at G2, coined-word definitions, locked rules re-tested in the gate checklist | A1 §1.11; A2 D4 | S | Text + template | C1 |
| 16 | C5 | **Experience checks inside the storyboard**: first view from each door, exposures, day-in-the-life shot list started at concept (a separate file is deferred) | A1 §1.4; R34, R36, R47, R76 | S | Skill text | C6 |
| 17 | C17 | **Design freeze (G4)**: date in the Frame block; after it, Claude lists stale renders, prompts and sheets by hand | A2 G4; TL 12-08 | S | Skill text | C1 |
| 18 | C20 | **Site in two passes**: selection (G1 test fit on a frozen brief version, walk before concept) and "site argues the position" | A1 §1.13; A2 D3, D5; R6, R17 | S | Skill text | C1 |
| 19 | C11 | **Light formats**: HANDOFF rollover (current + last 3 sessions); decision log one heading per entry with ID, `why:`, optional `from:`; Frame block at the top of the brief; `defer-to-DD` OQ status; kill `state.json`. New projects only | A3 data model 2, 5; A1 §1.7; RT2 | S | Templates | — |
| 20 | C10 | **Study header, 4 fields** (phase, date, status, optional `promotes`); kill blank phase docs | A1 §1.7; §B5 (5 blank templates); RT2 | S | Template | — |
| 21 | C9 | **Tools as they are**: md2html, shoot, bluebeam copied into `tools/`, paths from arguments, no new features | A3 §4.2 Tier 1 #1-3 (already reused); RT1 | S | Scripts | WP0 |
| 22 | C25 | **Close-out = fold-back checklist** (Tool-Learnings disposition, de-projectified questions into the roster, promotion candidates, scan clean) | A1 §2; A4 §2.9 | S | Skill text | C22 |
| 23 | C23 | **Mode variants as a text table** in the skill (practice and competition labelled n=0) | Ans. 3; A2 §3.5; RT9 | S | Skill text | C1 |

### E.2 Deferred until project 2 shows the need

The rule: build an item only when its trigger fires. The default trigger is that alpha 2's Tool-Learnings shows the need twice.

| ID | Deferred item | From | Build trigger |
|---|---|---|---|
| C8 (part) | Record page (A3's Project Home) | A3 Option A | Ben asks Claude for a project overview twice, or a colleague needs one. Until then Claude answers "what's open / what changed" in chat from HANDOFF and the logs. |
| C9 (rest) | `dpt` package, `page` templating, `doctor`, `skill build`, CI, golden tests, pytest sample project | A3 §4 | A second user, or 3 tool scripts copied into project 2 |
| C10/C11 (rest) | Derived `status.json`, generated phase indexes, RAIC400 log migration, folder renumbering | A3 data model; A2 Q8 | Something needs to read status or logs by script; alpha 2 shows how studies are browsed |
| C12 (rest) | Persona machinery: ledger as a structured file, weighting formula, precision/recall and calibration, generic-baseline test, Layer-3 ledger, context-profile files, practice archetype cards beyond a short list | A4 §2.1-2.9 | 3 scored review events, a second project with the same reviewers, or the first practice project |
| C7 (part), C17 (part), C19 | Model-report contract, interchange schema v1, `dpt.revit` port (mock API, dyn builder, runner), `dpt diff` | A3 §4.2 #5-6; TL 11-28, 11-30, 12-08 | Project 2 does Revit/Dynamo round-trips (the code is versioned in WP0 meanwhile) |
| C5 (part) | Experience file as its own spine document | A1 §1.4 | Storyboard checks prove too thin |
| C23 (part) | Practice and competition context profiles | A2 §3.5; A4 §2.3 | Such a project starts |
| C24 | Tier-2 modules: draw, site, markup, elevations, photos, sweep | A3 §4.2 Tier 2 | Each when its pattern is used twice in project 2 |
| C27 (new) | Capture automation (scripted Revit view export, Rhino viewport capture into `_inbox/`) | RT3 | Manual export proves to be the Current Design bottleneck |
| C26 | Colleague readiness (SETUP, init, sample project, pre-commit hook, history tooling, pilot) | A3 §5; Ans. 1 | After alpha 2 |

## F. Keep / Kill / Add / Change, every current component

**MVR** = done in the minimum viable rebuild. **Deferred** = see E.2.

| Component | Verdict | Detail |
|---|---|---|
| `_skill-source/SKILL.md` (35 KB) | **CHANGE (MVR)** | Rewrite as a router under 12 KB, with a version line. Contents: sequence, gate checklist format, loops, spine rules, the 2-step session end, when to load each reference. Remove "ALWAYS build in Massing-Studio" and "Revit parked". |
| `references/phase-0-drivers.md` | **CHANGE (MVR)** | Split into `frame-and-brief.md` + `drivers.md`. Keep the realism review, reframe grep and lock disposition. Add philosophy, working/locked/retired, lock at G2, coined words. |
| `references/phase-1-precedents.md` | **CHANGE → method (MVR)** | Becomes `precedent-method.md`, used in every window (Ans. 8): typology sweep; targeted window (one question on phase entry, 2-6 references, "rule → move" lines in the decision log); cross-domain window with VERIFIED tags; optional deep search (Search Plan, rings, awards ladder). Also: "open every drawing", credits at intake, derivative-risk line. |
| `references/phase-2-site.md` | **CHANGE (MVR)** | Two passes (selection; position). Full matrix, principles above criteria, walk before concept, boundary logged, sourced setbacks or `[placeholder]`, no building on analysis sheets. |
| `references/phase-3-massing.md` | **CHANGE (MVR)** | Merge with phase 4 into `schematic.md`: program-first loop, option fan-out, variant pages, baseline lock, standing rules, heated/covered/open, revision dream, structure pass. Studio text goes to archive. |
| `references/phase-4-space-planning.md` | **MERGE (MVR)** | Into `schematic.md` (fixed clusters, walk times, distributed services, arrival check). |
| `references/phase-5-materiality.md` | **CHANGE (MVR)** | Material concept sentence at Schematic (from a window); palette, finishes, night read at Resolution. Kit-of-parts sheet only after an earns-its-place declaration. |
| `references/collaborator-voices.md` | **CHANGE (MVR)** | Fold into the roster skill; remove duplicated text. |
| *New references (text)* | **ADD (MVR)** | `concept.md`, `gates.md` (checklist page, earns-its-place declaration, mirror), `story-production.md` (Coach checklist, experience checks, AI video "never repaint the building", Bluebeam), `claims.md`, `study-conventions.md` (incl. scripting policy), `revit-route.md`, `rhino-route.md`, `modes.md` (text table, n=0 columns), `close-out.md`. |
| `design-collaborator-roster` skill | **CHANGE (MVR)** | Prompt text only: seats (Collaborator, Client, Critic, Archive, Coach); critic reads the spine first and proposes only; seed question set (A4 §3.1); short archetype notes; intake rule; challenge one locked decision per gate; retire 75/25. Layer and profile files are deferred. |
| `design-process.skill`, `design-collaborator-roster.skill` | **CHANGE (MVR)** | Repackage at each release with the version line. A build command is deferred. |
| Installed account copy of the skill | **CHANGE (WP0)** | Replace with the current source; Claude compares version lines at session start. |
| `_templates/0_Spine/00_Brief.md` | **KEEP + CHANGE (MVR)** | Add a version header and a **Frame block** at the top (mode, external sequence, review dates, limits, format, freeze date). |
| `_templates/0_Spine/01_Design-Drivers.md` | **CHANGE (MVR)** | Philosophy (optional), working/locked/retired, coined-word definitions, standing rules. |
| `_templates/0_Spine/02_Decision-Log.md`, `03_Open-Questions.md` | **CHANGE (MVR, new projects)** | One heading per entry with an ID; `why:`, `status:`, optional `from:` (precedent rule → move, reviewer, site, client or name); OQ adds `defer-to-DD`. RAIC400 migration deferred. |
| `_templates/0_Spine/04a/04b_Client-Profile` | **KEEP + CHANGE (MVR)** | Keep the 12-row matrix. Add the stakeholder split and the "reviewer's read of this client" check. Brand labelled "identity, not concept". |
| `_templates/0_Spine/05_Close-Out.md` | **KILL → REPLACE (MVR)** | Close-out checklist (fold-back format). |
| `_templates/0_Spine/state.json` | **KILL (MVR)** | Inputs move to the Frame block. A derived status file is deferred. |
| `_templates/1_Precedents ... 5_Materiality` phase folders and blank docs | **KILL (MVR)** | Five stayed blank (verified). Keep the folders empty; studies go inside them with the 4-field header. Indexes and renumbering deferred. |
| *New templates* | **ADD (MVR)** | `HANDOFF.md` (rollover rule), `_drafts/` naming rule, `_inbox/`, Study `NOTES.md` (4 fields), intake note (A4 §3.3), rules-and-forces card (optional), academic board template (studio). `Reviewers/` folder and `experience.md` deferred. |
| `_UI/Project-Window.html`, `spine-parse.js`, `audit.js`, `inspect-project.js`, `runtest.js`, `audittest.js`, `probe.html`, `_selftest.html`, `_playwright/` | **KILL (archive, MVR)** | `archive/ui-2026-09/` with a one-paragraph post-mortem (A3 §1). Drop Node. Replaced by Current Design. |
| Massing Studio, Test-Fit Studio, Design Studio, `build-design-studio.js` | **KILL (archive, MVR)** | Never opened on RAIC400. |
| *Current Design page* | **ADD (MVR, core)** | `Current-Design.html` + `current.yaml` + `_current/` (dated copies). One script: promote, retire, regenerate. See §I.1. |
| `_Export-Receivers/Revit` | **KEEP dormant; CHANGE deferred** | Fold into `dpt.revit` when C19 triggers. |
| `_Export-Receivers/Blender` | **KEEP (dormant)** | No work until a project uses Blender. |
| ROOT `README.md`, `LICENSE`, `GLOSSARY.md` | **KEEP + CHANGE (MVR)** | README for v2; glossary terms: gate, window, study, stream, slot. |
| ROOT `HANDOFF.md` (105 KB) | **CHANGE (MVR)** | Roll over: current + last 3 sessions; history to `handoff/YYYY-MM.md`. |
| ROOT `00_Tool-Concept-Spec.md` | **KILL (archive, MVR)** | Superseded by this plan + the new README. |
| 11 dated 09-09/10 design docs, `Containment-And-TradeSpace` | **KILL (archive, MVR)** | Design history for an unused Studio-centred tool. |
| `Project-Window-Plan.md`, `UI-Review-2026-09-07.md`, `Massing-Export-Roadmap.md`, `SKILL-patches.md`, `SESSION-HANDOFF-2026-08-27.md`, `Tool-Strategy-Map.md/.svg` | **KILL (archive, MVR)** | Move any open interchange items from the Roadmap into the C19 backlog first. |
| `config.local.example.json` | **CHANGE (MVR)** | Replaced by the Frame block plus arguments to the tool scripts. |
| `Library/` | **KEEP** | Cross-project store. Promotion only at close-out. The general persona ledger is deferred. |
| `Repo/` (empty) | **KILL (MVR)** | Empty folder. |
| `Projects/Nonimuss-Residence`, `Projects/RAIC400-...` in the public repo | **KILL from public repo (WP0)** | Move to private storage. A synthetic sample project is deferred. History: B3. |
| RAIC400 `HANDOFF.md`, `Tool-Learnings.md`, `Reviewer-Persona.md`, `_drafts/` | **KEEP (private record)** | RAIC400 is the Current Design backfill test and the paper replay case. |
| `md2html.py`, a `shoot.py` copy, `build_bluebeam.py` ×2 | **COPY AS-IS (MVR)** | Into `tools/`, with paths from arguments. No new features. |
| `build_page.py`/`template.html`, font folder | **DEFER** | `page` templating with local woff2 when C9 triggers. The fonts rule (no CDN) goes into `story-production.md` now. |
| Revit/Dynamo folder (outside repo) | **VERSION NOW (WP0, private git); promotion deferred** | Mock API, dyn builder, runner and interchange move into the toolkit when C19 triggers. |
| `svgkit` family, `geom.py`, site analysis generators, `extract.py`, elevation and photo scripts | **DEFER (C24)** | Promote each when its pattern is used twice in project 2. |
| Design-specific generators, `_rhino-sandbox`, vignette prompt builder | **KEEP as project code** | Cited as worked examples in `revit-route.md` / `rhino-route.md`. |
| `.url` artifact links, `.lnk` shortcuts | **KEEP local only** | The scan flags claude.ai links. |
| `.gitignore` project exceptions | **CHANGE (WP0)** | Removed once projects leave the repo. Note: `_foldback-2026-12/` is tracked (public); keep it name-free. |
| `_private/` | **KEEP (local, unopened)** | Reviewer key and name list, read only by the local scan script. |

## G. New order of operations

**Rules for every step.**
- Iterate freely inside a step.
- Move forward through a gate; move back through a named loop with its sweep.
- **Nothing blocks.** A skipped output is logged in HANDOFF, and Ben's say-so always proceeds (Ans. 5, RT7).
- Every pasted review gets an automatic intake.

**The gate checklist page** is one page that Claude fills from HANDOFF, the decision log and the intake notes. Ben reads it in under 2 minutes. It holds:
1. the gate's outputs: present or missing;
2. the scripting mirror (sessions per stream vs visible in the deck/storyboard);
3. locked rules re-tested against the parti;
4. open reviewer asks with their age;
5. one locked decision challenged by the Critic.

**Session end (two steps only):** one HANDOFF entry (with a one-word stream tag on scripting work), and "promote anything to Current Design?".

**Tools named in the steps.**
- In the MVR, only these exist: md2html, shoot, bluebeam, current, scan. Everything else runs as project scripts.
- Modules marked *(deferred)* are built when E.2's trigger fires.

**Precedent windows (Ans. 8).**
- A window opens when Claude asks one question on entering a phase ("any references for this move?"), or when a reviewer names a reference. Reviewer-named references are logged "unconfirmed" until Ben confirms the match.
- A window is 2-6 references. Each one leaves a single line in the decision entry it informs: `from: <precedent> — <rule> → <move>`. That line is the precedent → move trace (R71, R72).
- Cards and a "where they agree, where they fork" synthesis are optional.

| Window | Opens in | Typical question |
|---|---|---|
| PW0 Typology sweep | Step 2 | How do buildings of this type organise program, users, site? |
| PW1 Concept/parti | Step 3 | Which moves carry this idea elsewhere, and what is our own? |
| PW2 Organisation/space | Step 4 | Adjacency, route, courts, cluster patterns |
| PW3 Structure/tectonics | Step 4 (choice), 5 (detail) | Systems that look right at this scale; expressed vs hidden |
| PW4 Envelope/facade/elevation | Step 5 | Openings, rhythm, glazing line, roof edge |
| PW5 Materiality | Step 4 (concept sentence), 5 (palette) | What do the studies agree on; split by element |
| PW6 Lighting/night read | Step 5 | What lights the signature material after dark |
| PW7 Presentation/film/mood | Steps 3 (shot list), 6 | Story structure, mood references, film language |
| PWx Cross-domain experience | Any, on request | Theme parks, trails, gardens; claims tagged VERIFIED / FAN-SOURCE / UNVERIFIED |

### Step F: Frame
- **Purpose:** set the rules of the game before design.
- **Inputs:** course outline or contract, calendar, deliverable spec, Ben's mode.
- **Outputs:** a Frame block at the top of the brief: mode, external sequence (if a grader sets the order), review dates mapped to gates, deliverable limits (sheet cap, minutes), target format (default: Bluebeam 11×17 template), freeze date, model folders. Optional codename (B5). Template folder copied.
- **Gate:** none. Frame must exist before step 1 writes anything.
- **Voices:** none.
- **Tools:** none (copy the template folder; Claude checks the skill version line).
- **Current Design:** page created with the header only (no slots yet).

### Step 1: Brief + client
- **Purpose:** an argued brief and a client worth designing for.
- **Inputs:** typology, client source (invented, interviewed or given).
- **Outputs:** brief v0.x with a version header; client profile matrix and stakeholder split; motives; OQs; realism review (fresh context). Client brand stays on the client sheet, labelled "identity, not concept".
- **Gate:** feeds G1.
- **Voices:** Client (stakeholder set), Critic (archetype panel: "is the client trying to do too much?", "which user need does this come from?"), Collaborator on request.
- **Precedent window:** none (PW0 runs in parallel in step 2).
- **Tools:** md2html.
- **Current Design:** nothing promoted; the header shows the brief version.

### Step 2: Context (site pass 1 + typology sweep, in parallel)
- **Purpose:** choose where, and learn the type.
- **Inputs:** brief version, client motives, philosophy/working drivers.
- **Outputs:** principles table above the criteria; scorecard with the full matrix; site facts battery (sourced setbacks or `[placeholder]`, user-specific hazards); site walk board before concept; PW0 board with 3-6 lessons scored against working drivers.
- **Gate:** feeds G1.
- **Voices:** Critic (technical checklist: flood, utilities, hazards, access); Archive.
- **Precedent window:** PW0.
- **Tools:** project scripts; `dpt.site` and `dpt photos` *(deferred)*.
- **Current Design:** optional shortlist map into the Site plan slot.

### Gate G1: Feasibility
- **Criteria:** brief version frozen for the test fits; program-first block test fits on the top 1-2 sites, labelled with the brief version; site chosen and logged; boundary logged with what's in and out; constraint set dated.
- **Reviewer:** instructor crit, or client (practice).
- **Voices:** Critic (rehearsal), Client.
- **Current Design:** Site plan ← chosen site + boundary (retires the shortlist map). Floor plan ← block test fit, captioned with the brief version.

### Step 3: Concept + parti
- **Purpose:** one idea the building can carry, and a layout it lives in.
- **Inputs:** site, brief, working drivers, PW0 lessons, site walk.
- **Outputs:**
  - philosophy layer and working drivers;
  - dream then converge, with ideas sorted as concept / parti / purpose / element;
  - a merge table ("moves kept, from where");
  - program squares on a route or around courts (block grain);
  - a one-sentence concept (required); parti diagram, or an explicit "emerging from the plan" note;
  - concept statement mapping each part to a move;
  - experience notes in the storyboard, first draft: stations, first view from each door, exposures, and the vignette shot list;
  - drivers locked, after a site-argues-back pass on the baseline;
  - **name test**: one question at G2 on every decision with `from: name`: "would this move exist without the name?"; no driver may exist only because of the name;
  - material concept sentence, optional here.
- **Gate:** G2.
- **Voices:** Collaborator (generative), Critic (Q1, Q6 "what is this plan discovering?", Q27 name vs design), Client, Archive. The Critic reads the stated parti status first.
- **Precedent windows:** PW1, PW7 (shot list only).
- **Tools:** project scripts (option fan-out, area and walk-time checks); rename sweep by grep if a concept word changes.
- **Current Design:** Parti/concept diagram ← the parti or concept sketch (hand sketch scanned). Floor plan ← concept layout (retires the test fit). Site plan ← layout on site. Each with `why` from the converge decision.

### Gate G2: Concept
- **Criteria:**
  - concept sentence, parti status and baseline layout;
  - drivers locked;
  - name decision logged;
  - experience notes v1 in the storyboard;
  - intake of the review;
  - prediction file (if a jury is coming).
- **Warning, not a block:** DD-level modelling, families or roll-out scripts before G2 prompt an earns-its-place declaration. Ben's say-so proceeds; Claude notes it in HANDOFF.
- **Reviewer:** crit or client SD presentation (practice: written authorization).
- **Voices:** Critic panel + "challenge a locked decision", Coach (storyboard v0: narrative and sheet list).
- **Current Design:** no change.

### Step 4: Schematic (massing + space + structure choice + site pass 2, one loop)
- **Purpose:** a coordinated scheme that proves the concept.
- **Inputs:** G2 outputs, standing rules, brief version.
- **Outputs:**
  - envelope options over the layout; the user's sketch or model is the record;
  - model report v1 (contract), with area reconciliation to the brief version;
  - heated / covered / open metrics;
  - adjacency with fixed clusters; walk times; distributed-services check;
  - arrival check ("first thing you see from each door");
  - **structure pass:** system chosen, **one bay proven**, door/route clearance, expressed vs hidden;
  - site pass 2 (layer series that argues the position, flows and arrival plan);
  - material concept sentence;
  - VE "what survives" pass;
  - "where is this experienced?" for every kit part;
  - storyboard v1 by G3.
- **Gate:** G3.
- **Voices:** Collaborator, Critic (Q13-Q20, Q30-Q35), Client, specialist lenses on request.
- **Precedent windows:** PW2, PW3 (choice), PW5 (concept sentence).
- **Tools:** Revit and Rhino routes as documented (project code, versioned); generator contract S7. Interchange schema and `dpt.revit` *(deferred)*.
- **Scripting:** Claude suggests prototype depth until an earns-its-place declaration is made; Ben may go further at any time.
- **Current Design:** Floor plan(s) per level, Section, Site plan (position and flows); Massing/3D only if that slot was added. The concept layout retires from the floor-plan slot; the parti stays unless redrawn. Every massing reopen (L-Scheme) adds a version with its `why`.

### Gate G3: Scheme (midterm or SD sign-off)
- **Criteria:**
  - comment → move table;
  - a matrix of modes if critics pull opposite ways (never a hybrid by averaging);
  - parked options packaged as "explored and set aside" backup;
  - an earns-its-place declaration for every system to be rolled out;
  - scripting mirror reviewed;
  - experience notes updated.
- **Reviewer:** jury or client.
- **Voices:** Critic panel (practitioner juror archetypes), Coach on the deck.
- **Current Design:** no change.

### Step 5: Resolution (DD)
- **Purpose:** roll out what earned its place; make it buildable-looking and lived-in.
- **Inputs:** G3 outputs.
- **Outputs:**
  - proven parts rolled out;
  - structure on the real plans with an architectural check;
  - palette and finishes;
  - night read, with a lighting test bay rendered before the set;
  - elevations (from sheet export);
  - day-in-the-life walkthrough;
  - a "does the concept carry this?" check on every system added since G2.
- **Gate:** G4.
- **Voices:** Critic (technical checklist, honesty pass Q25-Q28), Client, Collaborator on request.
- **Precedent windows:** PW3 (detail), PW4, PW5 (palette), PW6.
- **Tools:** Revit route (families, placement; full mock suites once the part is declared proven); elevation-from-sheet-export method. `dpt diff` *(deferred)*.
- **Current Design:** DD floor plans and section (retire the schematic ones); Elevation, Materials and Key view only if those slots were added.

### Gate G4: Design freeze
- **Criteria:** freeze date from the Frame block (default: 6 days before final issuance, B7, decided 12-17); the model version noted; a list of downstream outputs (renders, prompts, sheets) that depend on it.
- **After G4:** changes are allowed. Claude logs each one in HANDOFF and lists which renders, prompts and sheets it makes stale (by hand until `dpt diff` exists; loop L-Freeze).
- **Current Design:** promotion continues as normal; the freeze exception lives in HANDOFF, not on the page.

### Step 6: Story + production
- **Purpose:** the audience leaves understanding the architecture.
- **Inputs:** frozen model, storyboard with experience notes, decision log with `from:` lines.
- **Outputs:**
  - section time budget set before sheets;
  - sheet cap enforced, with a backup appendix;
  - a "what one point?" distil pass on every sheet;
  - vignette list → pick → batch render from one model version;
  - film (geometry from the model; AI repaints the environment only);
  - precedent → move trace printed on each decision sheet;
  - "iterated away from because…" sheets;
  - rehearsal timed by section;
  - Bluebeam export.
- **Gate:** G5.
- **Voices:** Presentation Coach (automatic at deck lock and before each run-through), Critic (final-stage quota: delivery and honesty).
- **Precedent window:** PW7.
- **Tools:** shoot, bluebeam; Coach checks (colour-blind, timer by section).
- **Current Design:** Key view ← hero vignette, if that slot was added.

### Gate G5: Final review / delivery
- **Criteria:** intake logged; predictions scored (pre-empted first).

### Step 7: Close-out + fold-back
- **Purpose:** the tool learns.
- **Outputs (blocking checklist):**
  - Tool-Learnings disposition;
  - general-candidate questions promoted (de-projectified);
  - roster question set and archetype notes updated (text);
  - script promotion candidates listed;
  - project moved to private storage;
  - scan clean.
- **Current Design:** final snapshot kept; the full per-slot history becomes the "how it evolved" record for the portfolio and fold-back.

### Named loops

| Loop | Trigger | Returns to | Required sweep |
|---|---|---|---|
| L-Reframe | Reviewer or client changes who the client is (R1) | 1 | Brief version bump, stale-phrase grep, test fits re-labelled |
| L-Site | Layout crosses the boundary or can't be argued from the site | 2 / G1 | New dated constraint set; old options keep theirs |
| L-Concept | Concept doesn't read; a new big move after G2 (the dissolve) | 3 | Name-test question re-run on `from: name` decisions; rename sweep by grep if a concept word changes |
| L-Scheme | Space planning breaks the massing | 4 | Area reconciliation; standing rules re-checked |
| L-Part | A part fails "where experienced?" or a review (R40-R43) | 4 (prove at one place) | Backup package "explored and set aside" |
| L-Freeze | Change after G4 | 5 | List stale renders and prompts (by hand until `dpt diff`) |

### Mode variants (set at Frame)

This table is skill text only. The practice and competition columns are **n=0**: they are written from A2's review of published frameworks (CHOP, AIA, RIBA) and from Ans. 3, not from use. Confirm them on the first such project (RT9).

| | Studio | Practice | Competition |
|---|---|---|---|
| Sequence owner | Instructor (`external_sequence` mapped onto F-7; working drivers for whatever comes first) | Contract phases (pre-design, SD, DD; CD out of scope) | Brief + deadline |
| Step 1 | Invented client + realism review; brand labelled identity | Real stakeholders; brief sign-off | Brief given: interrogate, don't rewrite |
| Step 2 / G1 | Site may be open; choose by test fit | Site given: G1 = feasibility + zoning envelope + cost check | Site given; fast envelope check |
| Step 3 / G2 | Long; parti asked at every crit | SD part 1; client written authorization | Concept is everything; G2 in week 1; name or motto fixed **last** |
| Steps 4-5 | Structure self-checked; DD-lite | Consultants own structure and MEP (binding archetypes); AHJ review before G3; cost at each gate | Step 5 only for what the boards need |
| G4 / 6 | Freeze ~final −10 d; deck is the deliverable | Freeze = SD/DD issue; client/board/DP packages | Storyboard from day 1; early freeze; boards read cold |
| Panel | Instructor (grader), jurors, mentor, peers, external final | Client decider, operator/users, AHJ (binding), cost, contractor, consultants | Competition juror only; Critic + Coach stand in for missing crits |
| Precedents | PW0 + windows; academic board template | Windows; client-confidential naming rules | PW0 + PW1 deep search; heavy PW7 |

## H. Persona system design (A4, reconciled; MVR vs deferred)

**MVR: prompt text in the roster skill, no new files to maintain.**

| Seat | MVR behaviour |
|---|---|
| Design Collaborator | Keep. States the parti status and Ben's likely defence before proposing. |
| Client | Studio: one client plus "how will the grader read this client?" (R1, R2). Practice: split into decider, payer, operator, user and neighbour as text prompts, written when the first practice project starts (n=0). |
| Critic (was Studio Critic) | Reads the spine first (parti status, locked rules, recent decisions). Proposals only, never edits. Uses the seed question set (A4 §3.1, grouped by category) and leads with concerns that recur across reviewers. Stage advice: at a final, expect delivery and honesty questions. Runs the narrative-honesty pass (Q25-Q29) and the technical checklist (egress, fire access, accessibility, hazards). Challenges one locked decision per gate in the gate checklist. The 75/25 weighting is retired. |
| Archive | Keep (retrieves Ben's prior decisions; never invents). |
| Presentation Coach (new) | A checklist that runs when Ben says the deck is locked and before each run-through: time by section, dwell, one image one point, `from:` trace on decision slides, "iterated away from because…", colour-blind check, backup slides, the parti in one sentence in minute one. |
| Specialist lenses | On request; research-derived; never scored (the Choreographer study is the template). |

**MVR protocols.**
- **Intake (automatic when notes are pasted).** Claude writes `_drafts/<date>_<event>-Notes.md` from A4's §3.3 template:
  - comments with R-numbers;
  - Ben's position;
  - tensions with locked decisions;
  - forks, never resolved in intake;
  - OQs.

  It logs only and never acts.
- **Predictions (only before juried and final reviews; ≤2 per project by default).** About 10 lines written against the current deck, always including one "challenge a locked decision". After the review, each line is marked hit, partial, miss or **pre-empted**. There is no formula.
- **Recurring reviewers.** Role labels in the project. Any per-person notes stay in `_private/` (decision L3).
- **Close-out.** Questions that pass the A4 §2.9 de-projectification test (checked by hand) are appended to the roster's question set.

**Deferred (E.2, C12):**
- the layer folders and a structured ledger;
- the weighting formula;
- precision/recall, calibration and the generic-baseline test;
- the cross-project ledger;
- context-profile files and full practice archetype cards.

A4 §2-3 stays in this folder as the spec for that build. Trigger: 3 scored events, a second project with the same reviewers, or the first practice project.

## I. Software architecture (A3, reconciled; MVR first)

**Principle.** Claude writes, scripts build, the browser shows, the CAD apps model. Nothing in the browser writes back. Python only; Node is absent (§B3).

### I.1 Core requirement: Current Design (Ben answers 9 and 10)

**What it is.** `Current-Design.html` at the project root is the one page Ben bookmarks. It answers one question: where does the design sit right now? It is generated and read-only: a quick view, not a record or a form.

**What is on it, and nothing else:**
- A one-line header: project name, date, current step.
- A grid of slots. Each slot shows its **latest version** large, with a caption (version date, plus a one-line "why it changed" if one was given) and **back/forward arrows** with a counter ("4 of 7"). Arrow keys work too.
- One stale badge, set when Claude notes that a later decision changed what a slot shows (e.g. a massing reopen logged in HANDOFF), or when Ben says so.
- Nothing else. No OQs, decision lists, metrics, scores, persona output, forms or editing. Empty slots are hidden.

**Slots.** The default four are Site plan, Parti/concept diagram, Floor plan(s) (one slot per level, added as levels appear) and Section. Massing/3D, Elevation, Materials or Key view are added only when Ben asks (decision B6).

**Data.**
- `current.yaml` holds, per slot, an ordered list of versions. Each version has `date`, `file`, optional `why`, optional `decision` (a decision-log ID), optional `source` ("Revit export", "sketch photo", "Miro", a study name) and `status` (`current` or `retired`).
- Promoted images are **copied** into `_current/<slot>/YYYY-MM-DD_<name>.<ext>`. Exports are often rewritten in place, and a pointer would let history change silently. Copies keep retired versions fixed.
- Nothing is ever deleted.

**How versions get registered:**
1. **Primary: promote from chat.** Ben says "promote this as the L1 plan", or "promote the newest inbox image as the site plan; why: arrival moved".
   - Sources: a page or PNG Claude just generated, a Revit view exported to PNG or PDF, a Rhino viewport capture, a phone photo of a paper sketch, a Miro export.
   - Anything not already on disk goes into `_inbox/` (OneDrive syncs phone photos).
   - Claude runs `current.py promote <file> --slot <slot> [--why ...] [--decision D-n]`. That copies the file, retires the previous current version and regenerates the page.
   - Cost: one sentence from Ben, one command from Claude.
2. **The session-end prompt.** Claude lists drawings made or changed this session and asks "promote any?". Nothing is promoted without a yes.
3. **Secondary: study header.** If a study header has `promotes: {slot: file}`, the session-end prompt pre-fills it. This is optional; the page never depends on it.
4. **Correction.** `current.py retire <slot>` retires the latest version, and the one before becomes current again. The retired version **stays in the arrow history**, marked "retired". WP3 tests this.
5. **Backfill once (first test).** For RAIC400, Claude proposes a dated version list per slot from the dated study folders and the decision log. Ben approves it once; `current.yaml` is then the record. Nothing re-derives it later (RT8).

The page regenerates on every promote and retire, and Claude prints the link.

### I.2 Phase promotion rules (default slots; added slots in brackets)

| Step / gate | Promotes to | Retires |
|---|---|---|
| F, 1 | Nothing (header only) | — |
| 2 | Site plan ← shortlist map (optional) | — |
| G1 | Site plan ← chosen site + boundary; Floor plan ← block test fit (caption: brief version) | Shortlist map |
| 3 | Parti ← parti/concept sketch; Floor plan ← concept layout; Site plan ← layout on site | Test fit |
| G2, G3, G4 | No change; promotion continues as normal | — |
| 4 | Floor plan(s) per level ← schematic plans; Section ← key section; Site plan ← position/flows plan; [Massing/3D] | Concept layout (the parti stays unless redrawn). Each massing reopen adds a version with its `why`. |
| 5 | Floor plans ← DD plans; Section ← DD section; [Elevation], [Materials], [Key view: night read] | Schematic plans |
| 6 | [Key view ← hero vignette] | — |
| 7 | The page is kept as the final state; slot histories are the "how it evolved" record | — |

### I.3 MVR software

| Item | What | Notes |
|---|---|---|
| `tools/md2html.py` | The RAIC400 converter (97 lines, stdlib), copied as it is | Renders any spine file, draft, HANDOFF or plan |
| `tools/shoot.py` | One of the 13 shoot copies, with paths from arguments | Page → PNG per `section.slide` |
| `tools/bluebeam/` | The two RAIC400 `build_bluebeam.py` scripts (the final imports the midterm one) | No new features |
| `tools/current.py` + page template | promote, retire, regenerate; vanilla JS arrows | Works from `file://`, offline |
| `tools/scan.py` | Public-safety scan: user paths, practice name, reviewer key (read locally from `_private/`), IDs, claude.ai links, EXIF GPS | Run by hand before commits; a hook is deferred |
| Skill version line | Claude compares installed and source version lines at session start | Replaces `doctor` for now |

**Data model (MVR):**
1. **HANDOFF.md** holds the current state + the last 3 sessions; older entries go to `handoff/YYYY-MM.md`. Scripting work carries a one-word stream tag, e.g. `[stream: hall-structure]`, or `[stream: lighting, learning]`.
2. **Decision log** has one heading per entry, e.g. `### D-142 · 2026-11-30 · Hall F replaces rev E zones`, then `why:`, `status:` and an optional `from:`. A `from: name` entry triggers the G2 name-test question.
3. **Study `NOTES.md` header**: phase, date, status, plus optional `promotes`. Any other field is optional.
4. **Frame block** at the top of the brief: mode, external sequence, review dates, limits, format, freeze date.
5. **`current.yaml` + `_current/`.**

There is no `state.json`, no `status.json` and no generated index.

### I.4 Deferred target (built as E.2 triggers fire)

A3's target layout stays the destination:
- a `dpt` package;
- `skill/`, `dynamo/`, `receivers/`, `templates/`;
- `examples/sample-project`;
- `tests/` (pytest, golden HTML, mock-Revit suites with mutant anchors, network-blocked font render);
- `archive/`;
- the Record page and a derived status file;
- interchange schema v1;
- `doctor`, `skill build`, CI and a pre-commit scan.

Per-user Python via `uv` needs an IT check first (decision L4). Playwright would use the installed Edge. One part of the target is already MVR: projects never go in the public repo (WP0).

### I.5 Scripting policy (Ans. 5: keep it, budget it, channel it, promote it; never blocked)

| Rule | Content | Evidence |
|---|---|---|
| S1 Home | Scripts live in the study's `_scripts/` from the first run. Paths come from arguments or the Frame block, never literals. Generators have a `--check` that writes a PNG. | TL 10-09; A3 §4.3 |
| S2 Stream tag | One word in the HANDOFF entry. `learning` marks deliberate skill-building. | Ans. 5; A1 §1.6 caveat |
| S3 Mirror | In each gate checklist, Claude counts sessions per stream from HANDOFF and whether the stream shows in the deck or storyboard. Streams at or over the threshold (B8) that don't show are flagged, unless tagged `learning`. Warning only. | A1 §1.6; R36 open ~30 days |
| S4 Depth ladder | Advice, not a rule: prototype (smoke test + check image) → proven at one place (key tests) → rolled out (full suite, mutants). Claude suggests the depth; Ben decides. | X4; TL 11-16, 12-03 |
| S5 Earns its place | A **declaration** before rolling a system out, tying systems together, or building a family set. It covers: the concept sentence that carries it, where it is experienced, the special places named, proven at one place yes/no, and one review on the part **or** Ben's explicit override. Logged as a decision entry. Never blocks. | A1 §1.2; R40-R45, R73; RT7 |
| S6 Host-app unknowns | One change per round; ask for one in-app screenshot before coding a fix; render one bay before scripting a set; quarantine unverified behaviour in its own family; mark "NOT YET RUN" until run. | TL 12-03, 12-04 |
| S7 Generator contract | State the objective (what it ranks by); compass headings; symmetry flag; fit check against the closed massing and walls; preview before hand-over; "argued" vs "solver" labels; read conventions from data. | TL 11-14 to 11-21 |
| S8 Tests | Redirect every machine path; print the real artefact; mutant anchors assert they are found. | TL 12-04 |
| S9 Promotion (rule of three, tool included) | A pattern used in 2 projects or 3 studies is promoted into `tools/` at close-out or a scheduled tool session, inside the rebuild budget (B2). The tool's own deferred items follow the same rule. | A3 P1; RT1 |
| S10 Version control | Each project in its own private repo; no `_backup-*` copies; commit from one machine at a time. | A3 P3 |

## J. Tool-Learnings coverage

**Rev B note.** Dispositions are unchanged in substance. Anything ADOPTed into skill text or a template is in the MVR. Anything ADOPTed into a `dpt` module, the interchange (C19), persona machinery or a Tier-2 module is **deferred** until its E.2 trigger fires. `project.yaml` now means the Frame block, and `dpt check` means `tools/scan.py`.

Disposition codes: **ADOPT** (into the named change or package), **MERGE** (absorbed by a broader change), **DONE** (already in the tool; keep), **REJECT** (project-specific; stays a worked example), **DECIDED** (settled by this plan).

### J.1 Top fold-back candidates (TL list)

| # | Candidate | Disposition |
|---|---|---|
| 1 | Concept/parti phase; lock after it | ADOPT C2, C16 |
| 2 | Program-first massing mode | ADOPT C14 |
| 3 | Un-park Revit/Dynamo route | ADOPT C19, `revit-route.md` |
| 4 | Site layer series, second pass | ADOPT C20, `dpt.site` |
| 5 | Review intake; subagents propose only | ADOPT C12, C18 |
| 6 | Project record conventions | ADOPT C10, C11 (`state.json` killed; Frame block for inputs) |
| 7 | Philosophy layer, retire state | ADOPT C16 |
| 8 | Precedent verification and image rules | ADOPT C4, `dpt check` |

### J.2 Phase entries (TL lines 27-790)

| Entry | Disposition |
|---|---|
| Ask for the user's meaning of a coined word | ADOPT C16 |
| Drivers locked after concept layout (working state) | ADOPT C1, C16 |
| Philosophy layer above drivers | ADOPT C16 |
| RETIRED state for working drivers | ADOPT C16 |
| Reframe protocol | ADOPT loop L-Reframe + "dream, then converge" method |
| Fresh-context realism review | DONE (keep) |
| External sequence case | ADOPT Frame (`external_sequence`) |
| Hotlinked image fallbacks | ADOPT `dpt page` card template |
| `credits.json` at image intake | ADOPT precedent method + `dpt check` (uncredited images) |
| Reviewer-named references "unconfirmed" | ADOPT precedent method |
| Concept-stage precedent pass | MERGE into precedent windows (Ans. 8) |
| Copyrighted images local only if licensed/private | ADOPT (simpler once projects are private) |
| Academic board template | ADOPT studio-mode template |
| Shortlist change log per version | MERGE into study `supersedes` + PW0 template |
| Open every drawing before "verified" | ADOPT precedent method + subagent prompt rule |
| "Drawings required" gate | ADOPT in deep-search option only |
| Dated constraint set per option | ADOPT L-Site, study `constraints:` |
| Placeholder setbacks until sourced | ADOPT C7 + site pass 1 |
| Walking-time rings, calibrated | ADOPT `dpt.site` |
| Site analysis as a layer series | ADOPT C20 |
| Second site pass after concept | ADOPT C20 (step 4) |
| Site walk protocol, before concept | ADOPT step 2 |
| Scorecard shows full matrix | ADOPT step 2 |
| Principles table above criteria | ADOPT step 2 |
| User-specific hazards | ADOPT Critic technical checklist |
| Site boundary as a logged decision | ADOPT G1 |
| Visual Stage 1 scorecard | DONE (keep) |
| Sort ideas by kind | ADOPT C2 |
| Concept phase | ADOPT C2 |
| Statement maps idea to moves | ADOPT C2 |
| Merge, not winner | ADOPT C2 ("moves kept, from where") |
| Demote idea to element | ADOPT C2 |
| Option fan-out method + compiler | ADOPT C14, `dpt page` |
| Program-first massing | ADOPT C14 |
| Heated / covered / open | ADOPT C14 |
| Soft area cap at concept stage | ADOPT as metric row showing the gap; hardens at G2 (no Studio meter) |
| Hand sketch is the record | ADOPT C14 |
| Eye-level view for "hidden" claims | MERGE C7 |
| Variant page convention | ADOPT `study-conventions.md` |
| Baseline locked state | ADOPT working/locked states (C16) |
| Standing rules section, wired into generators | ADOPT C16 + S7 |
| Generators read brief version | ADOPT data model (study `brief_version`) |
| Argued vs solver | ADOPT C7, S7 |
| Room squares feed massing, one loop | ADOPT C14 |
| Fixed cluster in adjacency | ADOPT `schematic.md` |
| Distributed services check | ADOPT `schematic.md` |
| Walk time as adjacency measure | ADOPT `schematic.md` |
| Kit-of-parts sheet; phase 5 from decided elements | ADOPT, behind S5 |
| Site palette into materiality | ADOPT step 5 |
| `report_diff.py`; prompts record report version | ADOPT C17 (`dpt diff`) |
| Storyboard first in light HTML | ADOPT C6 |
| Concept plan geometry saved to a standard file | ADOPT interchange schema (study `data/`) |
| Site extent as one switch | ADOPT `dpt.site` config |
| AI video "never repaint the building" | ADOPT `story-production.md` |
| Mood references: films + diagrams | ADOPT PW7 |
| Drawing style separate from geometry | ADOPT `dpt.draw` |
| Ask target format first; Bluebeam default | ADOPT Frame |
| `garbage=2` on deck builders | ADOPT `dpt bluebeam` |
| Project HANDOFF in template | ADOPT C11 (with rollover) |
| Phase docs: index or drop | DECIDED: drop templates; generate indexes (C10) |
| `state.json` drifts | DECIDED: killed; Frame block for inputs; derived status deferred (X3) |
| `_drafts/` with naming rule | ADOPT template |
| Dream, then converge as a named method | ADOPT `study-conventions.md` |
| Intake logs, doesn't act | ADOPT C18 |
| Generators in `_scripts/` from the first run | ADOPT S1 |
| Public repo hygiene checklist + scan | ADOPT C21, `dpt check` |
| Roster reads parti status first | ADOPT C12 |
| Per-project persona calibrates the critic; fold §3 | ADOPT C12 (Layers 2-3; §3 seeded now) |
| Review intake template | ADOPT C12, C18 |
| Subagents propose, never edit | ADOPT C12 |
| Crit dates and limits recorded | ADOPT Frame block |
| Hall vault F: precedent image turned into a rule | MERGE C4 (rules-and-forces card) |
| Code claims state the governing number | MERGE C7 |
| Derivative-risk line on cards | ADOPT C4 |
| Hand-edited model gets a new variant name | ADOPT `study-conventions.md` |
| Report exports roof footprint/slope | ADOPT C19 schema |
| Un-park Revit route | ADOPT C19, `revit-route.md` |
| Freeze → JSON → family generator; "not run" marking | ADOPT `revit-route.md`, S6 |
| Forces DXF export | ADOPT `dpt.site` (Tier 2) |
| Photo GPS onto plan | ADOPT `dpt photos` (Tier 2) |
| Bluebeam ink round-trip | ADOPT `dpt.markup` (Tier 2) |
| Studios bypassed: decide | DECIDED: page route is documented; Studios archived (C8) |
| Blender and Rhino routes | ADOPT Rhino pipe pattern (`rhino-route.md`); Blender dormant until a project needs it |
| Image generation not connected | ADOPT note in `story-production.md` (prompts as text) |
| Site analysis draped in 3D | ADOPT `dpt.site` (Tier 2) |
| Decks store their own fonts | ADOPT `dpt page` + network-blocked test |
| Concept-word rename sweep | ADOPT `dpt sweep`, L-Concept |
| Site sheets never show the building | ADOPT site pass 2 rule |
| Multi-site slides use words, not weights | ADOPT studio-mode default |
| Coursework mode flag | MERGE into Frame block mode |

### J.3 "Tool change (after Dec 14)" entries

| Entry | Disposition |
|---|---|
| Storyboard → Bluebeam as the standard last step | ADOPT C6 |
| Jury profile for the critic | MERGE C12 (archetypes) |
| Pre-deck-lock prompts: day in the life, VE "what survives", takeaway consistency | ADOPT C5, C13, step 4 VE pass |
| Colour-blind check | ADOPT Coach + `dpt check` option |
| B/W site base, one colour per layer | ADOPT `dpt.site` style |
| All concepts on one site plan (small building) | ADOPT option in step 2 |
| Phase 5 from sampled palette + board image | ADOPT step 5 (duplicate of the palette entry) |
| Render any .md as HTML | ADOPT `tools/md2html.py` (MVR) |
| Cross-domain precedent mode | MERGE PWx |
| Revision dream mode (comment → move, geometry deltas) | ADOPT `schematic.md`, G3 |
| Report reader lists non-mass content + diff | ADOPT C19, C17 |
| Structure × layout overlay | MERGE C15 |
| Structure footprint auto-check against closed massing | ADOPT S7 |
| Structure studies in 3D over massing by default | ADOPT C15 (where a model exists; HTML is the record) |
| Never quote clear height/area from memory | MERGE C7 |
| Show both directions of a directional element | ADOPT S7 |
| Structure fit reads walls, not only masses | ADOPT C19 contract |
| Receiver "structure" path | ADOPT `dpt.revit` |
| Leg height as a bent-tree parameter | REJECT (project-specific; worked example) |
| Statics check + stated objective in structure generators | ADOPT S7 (objective); statics stays optional, design-side |
| Per-member serviceability check | REJECT as a tool rule (worked example) |
| DirectShapes + Object Styles; fallback chain; fit check + preview | ADOPT `revit-route.md`, S7 |
| Gates where routes cross a kit line; head-height check | ADOPT C15 checklist |
| Kit roll-out: where experienced, simple everywhere, no default mirror, backup package, critic challenges locked kit | ADOPT C3, S5, S7, C12 |
| Compass headings; same checks table; symmetry flag | ADOPT S7 |
| View-zone primitive; user's sketch as an option; purge removed geometry | ADOPT `dpt.geo` (Tier 2) + S7 |
| Report exports rooms, roof slopes, toposolid; native host elements first; tessellate curves | ADOPT C19, `revit-route.md` |
| Light structure pass | ADOPT C15 |
| LiDAR caches as planting mask | REJECT as a rule (worked example) |
| Generated structure checked against doors/routes; expressed vs hidden; family scripts tested; measure conventions | ADOPT C15, S7, S8 |
| Curved plans: frame from curve normals | REJECT as a rule (worked example in `revit-route.md`) |
| Small elements on real levels; vehicle/accessibility check; verify kit precedent claims | ADOPT Critic technical checklist, C4 |
| Plans from exports respect cut plane; diff against the user's print | ADOPT C19 |
| Arrival first-view check; glazing line by default; flows-and-arrival site plan | ADOPT C5, `dpt.draw` default, C20 |
| Locked rules re-tested against the parti; heated/sheltered/exposed scale | ADOPT gate checks, C14 |
| Cross-study synthesis before materiality; survey pages | ADOPT C4 (window synthesis) |
| Roof faces in the report; agents state roof-form assumption; `defer-to-DD` OQ status | ADOPT C19, C11 |
| Height rule per element; `supersedes` on every run | ADOPT C19 |
| Replace/retire zones first-class | ADOPT C19 |
| Storyboard gate (vignette list → pick → batch render); concept emphasis check | ADOPT C6, Coach + drawing checks |
| Night read check; lighting test families in the hand-off | ADOPT step 5, PW6 |
| One-bay render check; host face named; unverified assumptions; matched fixture set; one change per round | ADOPT S6 |
| 12-04: plan before script; quarantine unverified; redirect machine paths; print the real artefact; mutant anchors; plain names | ADOPT S6, S8, `study-conventions.md` |
| 12-04: "extend an existing system" as the default for new site elements | ADOPT **with a guard**: only for systems that passed S5 (bollards tied to the questioned dissolve is the counter-example) |
| 12-04: fixed grid with lux read-out for uniform briefs | ADOPT `revit-route.md` lighting note |
| Elevation from sheet export; overlay-check extracted geometry | ADOPT `dpt.revit.elevations` |
| Final: time budget by section | ADOPT C6, C13 |
| Final: precedent → move trace | ADOPT C4, C6 |
| Final: hold the name loosely | ADOPT C2 |
| Final: "does the concept carry this?" for every system | ADOPT C3 |
| Final: "iterated away from this because…" | ADOPT C6, Critic script |
| Persona lesson: finals predict delivery and narrative | ADOPT C12 (stage quota) |

## K. Build sequence (Rev B)

**Order:** WP0 → WP1 → WP2 (skill) → WP3 (Current Design) → WP4 (tools as they are) → WP5 (replay) → **alpha 2**. The skill comes before the toolkit (RT4). The budget is about 10 sessions (decision B2), and the scripting mirror applies to the rebuild itself.

### K.1 Minimum viable rebuild

| WP | Content | Verification | Est. sessions |
|---|---|---|---|
| **WP0 Risk fixes (not done by this review)** | (a) Re-sync the installed skill from `_skill-source` and add a `version:` line. (b) `git init` the Revit/Dynamo folder as a **private** repo and commit it as-is. (c) Move RAIC400 and Nonimuss to private storage. Commit the 264 pending changes there, not in the public repo. (d) Write `tools/scan.py`; scan tracked files and this folder for the username, the practice's name, reviewer names and IDs. (e) Settle repo history (B3) before any public commit. | Installed SKILL.md matches the source by hash. `git status` is clean in the private repos. The scan returns zero hits on the public tree. | 1-2 |
| WP1 Archive | Move `_UI`, the Studios, dream docs, Concept Spec, Window plan and UI review to `archive/` with a post-mortem; delete `Repo/` | Nothing outside `archive/` references Node; README points at v2 | 1 |
| WP2 Skill rewrite (text) | Router SKILL.md with a version line, plus the references in §F. Roster prompt text (§H). Light templates (C10, C11): Frame block, decision entry, HANDOFF rollover, 4-field study header, `_inbox/`, intake note | Router under 12 KB. Each MVR change in E.1 maps to a named section (checklist). Installed version line = source. | 3-4 |
| WP3 Current Design | `tools/current.py` (promote, retire, regenerate), page template, `_inbox/`, `current.yaml`, `_current/` copies. Backfill RAIC400 once, approved once. | Five tests, listed below the table. | 2 |
| WP4 Tools as they are | md2html, shoot, bluebeam copied into `tools/`, paths from arguments | Each one reproduces a RAIC400 output: a rendered draft, a study PNG, the 12-12 Bluebeam PDF | 1 |
| WP5 Replay, then alpha 2 | Paper replay of the RAIC400 record through the new skill. Then start alpha 2, with a "skipped / not needed" section in its Tool-Learnings | R71-R78, R36 and R40-R43 each hit a step, gate check or Coach item, with the date it would have fired. The alpha-2 Tool-Learnings has the skipped list by G1. | 1 |
| WP6 Project page (added 12-21, Ben) | Read-only `Project.html` from `tools/project.py`: Quick view (Current Design), Phases, Decisions, Open questions, Drivers + brief; copy-ask buttons. Plan: `WP6-Project-Page.md` | Tests 1-6 in that plan, incl. Ben finds newest study / a decision's why / what's open in under 30 s on RAIC400 | 2-3 |

**WP3 tests:**
1. The page opens from `file://` with no network and shows the final state (12-13, corrected from 12-12 on 12-18).
2. The floor-plan arrows step test fit → concept layout → schematic → DD in date order.
3. `retire` keeps the retired version reachable and marked.
4. No OQ, decision-table or metrics markup appears on the page.
5. A phone photo dropped in `_inbox/` is promoted with one sentence in chat, and Ben can say where the design sits within 10 seconds.

### K.2 Deferred packages (only when the E.2 trigger fires)

| DWP | Content | Trigger (E.2) | Verification when built |
|---|---|---|---|
| DWP1 | Record page + derived status. **Pulled forward 12-21 by Ben as WP6** (K.1) | Overview asked for twice, or a colleague | Shows newest studies, open OQs and recent decisions from the files, no hand edits |
| DWP2 | `dpt` package: page templating with local fonts, `doctor`, `skill build`, pytest sample project, CI, pre-commit scan | Second user, or 3 tools copied | Golden HTML; network-blocked font test; CI green on Windows |
| DWP3 | Persona machinery (ledger, weights, scoring, cross-project ledger, context profiles) | 3 scored events, recurring reviewers, or a practice project | Rescore the RAIC400 midterm and final; the generic-baseline comparison runs |
| DWP4 | Interchange schema v1, model-report contract, `dpt.revit` port, `dpt diff` | Revit/Dynamo round-trips in project 2 | Ported suites pass; mutants fail on the old CRLF and supersede bugs; one live round-trip |
| DWP5 | Tier-2 modules (draw, site, markup, elevations, photos, sweep) | Each when used twice | Each reproduces one RAIC400 sheet from config |
| DWP6 | Capture automation into `_inbox/` | Manual export is the bottleneck | One-sentence promote from Revit and Rhino with no manual export |
| DWP7 | RAIC400 log migration; folder renumbering | Alpha 2 needs it | Migrated log parses with zero errors |
| DWP8 | Colleague readiness (SETUP, init, sample project, pilot, history tooling) | After alpha 2 | A colleague installs without admin rights |

## L. Decision list for Ben (Rev B)

**Dropped as already answered:**
- A1 Q2 and Q3; A2 Q7; A3 Q1 and Q10; A1 Q4 (Ben answers 2, 3, 5, 6, 7);
- the precedent-pass questions (answer 8);
- Rev A D23, pilot timing (answer 1: colleagues later);
- Rev A D28, promotion trigger (the go-ahead rule);
- Rev A D26, one page or two (the Record page is deferred, so Current Design is the only page).

### L.1 Decide before the minimum viable rebuild

| # | Decision | Options (ranked) | Recommendation and reason |
|---|---|---|---|
| B1 | **Alpha-2 project and start date** (new) | (a) The next RAIC studio project; (b) a competition or side project; (c) a small practice study | **(a) if it starts first.** It has a review calendar, so every gate gets an external test. (b) tests concept and story fast but few gates. (c) adds confidentiality rules on day one. Set the MVR finish date a week before the start. |
| B2 | **Rebuild budget** (new) | (a) About 10 sessions for WP0-WP5, mirror applied, ship at the budget; (b) open-ended | **(a).** It is RAIC400's lesson applied to the tool: Rev A's L-size packages had no budget (RT13). |
| B3 | **Public repo history** | (a) Fresh public repo from v2, old repo made private; (b) history scrub; (c) fix files only | **(a).** Scrubbing inside OneDrive is fiddly and easy to get wrong. Fixing files leaves user paths and the earlier ID incident in history (A3 §5). |
| B4 | **Skill distribution** | (a) Versioned `.skill` upload + version-line check now; plugin from the repo later; (b) plugin now | **(a).** It fixes the stale-copy risk immediately. Plugin mechanics need confirming first (A3 §4.4). |
| B5 | **Name/metaphor rule** | (a) `from: name` on decisions + one name-test question at G2; client brand labelled "identity"; (b) neutral codename until G2; (c) no rule | **(a)**, with (b) for competitions (name or motto last). It catches R78 without losing the graded client-identity sheet (R34). |
| B6 | **Current Design default slots** | (a) 4: site, parti, floor plans, section; others on request; (b) 8 | **(a).** Ans. 9 says "strip all overkill"; RT11. |
| B7 | **Design freeze** | (a) Final −10 days, warning + a list of stale outputs; (b) −7; (c) −14 | **Decided 12-17: 6 days before final issuance**, warning only. (The 12-08 remodel staled the 12-06 prompts six days before the final, right at this line.) |
| B8 | **Scripting-mirror threshold** | (a) 3 or more sessions not visible in the deck or storyboard, unless `learning`; (b) 5; (c) report only | **(a).** The lighting and dissolve streams would have surfaced about 2 weeks earlier. The `learning` tag protects deliberate skill-building. |

### L.2 Defaults written into the skill unless Ben objects

| Topic | Default | Basis |
|---|---|---|
| Driver lock | At G2; a practice project with a fixed brief may lock at G1 | A2 D4 |
| Concept at G2 | One sentence expected; parti diagram optional; a warning if missing | R5, R24; TL 10-25 |
| Sheet cap | From the brief; the Coach warns when over; extras go to a backup appendix | R31, R75, R77; DL 10-15 |
| Challenge a locked decision | Once per gate, in the gate checklist | R40-R43, R73 |
| Coach scope | Checklist + short rehearsal prompt (say the parti; say the precedent → move per decision slide) | A4 §2.8 |
| Massing default | Program-first; box-first as a study page for tight infill | R15; TL 10-15 |
| Which crits are gates | Only those mapped to G1-G5 in the Frame block; every review still gets intake | RT2 |
| Client voice in studio | The Client seat carries "how will the grader read this client?" | R1, R2 |
| Reviewer weighting | No formula; the Critic leads with concerns that recur across reviewers | A4 §1.2 (recurrence was the reliable signal) |

### L.3 Later (decide when the trigger fires)

| # | Decision | Trigger | Current lean |
|---|---|---|---|
| L1 | Log format for RAIC400 migration | Alpha 2 needs to read RAIC400 logs | Heading-per-entry (same as new projects) |
| L2 | Folder layout / renumbering | After alpha 2 shows how studies are browsed | Undecided; Rev A's Explorer argument was unevidenced (RT9) |
| L3 | Private notes on recurring real reviewers | A known reviewer reviews project 2 | Private notes in `_private/`, role labels in the project |
| L4 | Python environment (`uv` vs Store alias) | Before colleagues or DWP2 | Ask IT |
| L5 | Generic Revit/Dynamo code in the public repo | DWP4 starts | Public after the scan; project graphs private |
| L6 | Practice context: who is the "grader"; structure scope; consultant cards | First practice project | Client decider as grader; AHJ and consultants binding; structure = system + one bay |
| L7 | Sharing pages | First time a page is shared | OneDrive by default; artifacts opt-in after the scan; never for client work without approval |
| L8 | Obsidian mirror of Current Design | After alpha 2 | No |
| L9 | Cross-project ledger shape for colleagues | With DWP8 | One shared sanitized ledger + private per-person notes |

## M. Red-team responses

| RT | Finding (short) | Verdict | Response / evidence |
|---|---|---|---|
| 1 | Large build before real use | **Accepted** | The MVR/deferred split (§E, §K). The rule of three now covers the tool itself (S9). |
| 2 | Per-gate and per-session ceremony will be skipped | **Accepted** | Session end is 2 steps. The gate is one page that Claude fills and Ben reads. The study header has 4 fields. Decisions get one `from:` line. Predictions only before juried/final reviews. |
| 3 | Current Design depends on bookkeeping | **Accepted** | Promote from chat is primary; `_inbox/` takes any source; the study header is optional. Added: images are copied, not pointed to, so re-exports can't rewrite history. Capture automation is deferred (C27). |
| 4 | Skill after toolkit | **Accepted** | WP2 skill → WP3 Current Design → WP4 tools. |
| 5 | Priority inversions | **Accepted** | E.1 now lists only MVR items, none depending on a deferred one. |
| 6 | Wrong dependency IDs (C20 vs C19) | **Accepted** | Corrected. C7's contract and C17's diff now sit with C19 in the deferred list. |
| 7 | "Never blocks" vs rules that block | **Accepted** | Everything warns. Earns-its-place is a declaration with "one review **or** Ben's override". The G2 modelling rule became a warning. |
| 8 | Double backfill | **Accepted** | Backfill once, approve once; `current.yaml` is the record. |
| 9 | Additions not traceable to use | **Mostly accepted** | Persona machinery, context profiles, the Record page, the status file and the interchange are deferred and labelled. The Explorer claim is withdrawn (L2). **Partial disagreement:** the mode-variant table stays in the skill as text, at no build cost, because Ans. 3 names practice and competition work as the next project types. Its practice and competition columns are labelled n=0, and the CHOP/AIA items are marked as coming from published frameworks, not use. |
| 10 | Precedent trace has no cheap carrier | **Accepted** | One `from:` line per decision, written in the decision entry; one question on phase entry; cards optional. |
| 11 | Current Design scope creep | **Accepted** | 4 default slots; header is name/date/step; baseline and post-freeze marks removed; the stale badge stays. |
| 12 | Bookkeeping slips | **Accepted, except one** | Header now says items 1-10; X12/X13 and P12/P13 reordered; the command list matches the MVR (5 tool scripts). **Not a gap:** the Ans. 4 HTML requirement was met in Rev A. `Fold-Back-Plan.html` was rendered with the project's md2html (107 KB); the red team read only the `.md`. |
| 13 | Decision list mixes answered and missing items | **Accepted** | Rev A D23 and D28 dropped (D26 too). Added B1 (alpha-2 project) and B2 (rebuild budget). |
| Req. 10 | `--retire` semantics untested | **Accepted** | WP3 test 3. |

