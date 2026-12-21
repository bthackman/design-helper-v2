# Glossary — Design Process Tool (v2)

Every term the tool uses that isn't plain English. Reference, not status: for what is built, read `HANDOFF.md`.
The v1 terms (Project Window, Massing/Test-Fit/Design Studio, `state.json`, Stage 1/2 massing) are retired;
their glossary is kept in `archive/docs-2026-07-09/GLOSSARY-v1.md`.

**Keep this current.** When the tool coins a term, it lands here in the same session.

Last updated: 2026-12-17.

## The sequence

| Term | What it means here |
|---|---|
| **Step** | One stretch of work: F Frame, 1 Brief + client, 2 Context, 3 Concept + parti, 4 Schematic, 5 Resolution, 6 Story + production, 7 Close-out. Iterate freely inside a step. |
| **Gate** | A checkpoint between steps (G1 Feasibility, G2 Concept, G3 Scheme, G4 Design freeze, G5 Final). A gate shows what is present or missing and warns. **It never blocks**: the user's say-so proceeds and the override is logged in HANDOFF. Only reviews the Frame block maps to a gate are gates. |
| **Gate checklist page** | One page Claude fills from HANDOFF, the decision log and the intake notes: outputs present/missing, scripting mirror, locked rules re-tested, open reviewer asks with age, one locked decision challenged by the Critic. Read in under 2 minutes. |
| **Loop** | A named way back to an earlier step, each with a required sweep: L-Reframe, L-Site, L-Concept, L-Scheme, L-Part, L-Freeze. Going back is normal; going back without the sweep is not. |
| **Sweep** | The clean-up a loop requires (e.g. brief version bump and stale-phrase grep for L-Reframe; list of stale renders for L-Freeze). |
| **Design freeze** | G4. A date in the Frame block, default 6 days before final issuance. A warning, not a lock: later changes are logged with the outputs they make stale. |
| **Frame block** | The block at the top of `00_Brief.md`, written at step F: mode, external sequence, review dates mapped to gates, limits, format, freeze date, model folders, optional codename. Replaces `state.json`. |
| **Mode** | Studio, practice or competition, set in the Frame block. Changes who owns the sequence and who reviews, not the steps. Practice and competition are **n=0**: written from published frameworks, not yet tested. |

## The record

| Term | What it means here |
|---|---|
| **Spine** | `0_Spine/`: brief, drivers, decision log, open questions, client profile, close-out, `_drafts/`. The project's memory. |
| **HANDOFF** | `HANDOFF.md`: current state plus the last 3 sessions; older entries roll over to `handoff/YYYY-MM.md`. |
| **Session end** | Two steps only: one HANDOFF entry, then "promote anything to Current Design?". |
| **Study** | One dated folder (`<Study>-YYYY-MM-DD/`) inside a phase folder, with a 4-field `NOTES.md` header (phase, date, status, optional `promotes`) and its own `_scripts/`. |
| **Decision entry** | One heading per decision in the log: `### D-n · date · title`, then `why:`, `status:` and an optional `from:` line. |
| **`from:` line** | What caused a decision: a precedent (`<precedent> — <rule> → <move>`), a reviewer (R-n), the site, the client, or the project name. The precedent form is the **precedent → move trace**, printed on decision sheets. |
| **Name test** | One question at G2 on every `from: name` decision: "would this move exist without the name?" No driver may exist only because of the name. |
| **Open question (OQ)** | `### OQ-n` entries with a status: open, answered (by D-n), **defer-to-DD** (real, but not needed before Resolution), parked, dropped. Never deleted. |
| **Drivers** | 3-5 testable, project-scale ideas, each `working`, `locked` (at G2) or `retired`. Optional **philosophy** sits above them; **standing rules** follow from them; **words** define coined terms. |
| **Coined word** | A project-specific word ("the seam"). Defined once in the drivers file; a change triggers a rename sweep by grep. |
| **Intake** | The automatic note Claude writes when review comments are pasted: comments with R-numbers, the user's position, tensions with locked decisions, forks (never resolved at intake), OQs. Logs only; never acts. |
| **R-number** | The project-wide ID of a reviewer comment (R-12). Gate checklists list open asks by R-number with their age. |
| **Prediction file** | About 10 lines written before a juried or final review against the current deck, scored afterwards as hit, partial, miss or pre-empted. |
| **Pre-empted** | A predicted comment that never came because the deck already answered it. Scored first, because it is the point of predicting. |
| **Tool-Learnings** | The project's running list of what the tool got right and wrong. Folded back at close-out. |

## Current Design

| Term | What it means here |
|---|---|
| **Current Design** | `Current-Design.html` at the project root: one read-only page showing the latest key drawings, with arrows back through earlier versions. A quick view, not a record or a form. |
| **Slot** | One drawing position on the page. Default four: site plan, parti/concept diagram, floor plan (one per level), section. Massing/3D, elevation, materials or key view only on request. |
| **Promote** | Register a new version of a slot from chat: `tools/current.py promote <file> --slot <slot> [--why ...] [--decision D-n]`. The file is copied into `_current/<slot>/`, the previous version becomes `superseded` (still in the arrow history), the page regenerates. |
| **Retire** | Take a version out of the default view. Retired versions stay in the arrow history, marked; nothing is deleted. `current.py retire <slot>` undoes the latest promote. |
| **`_inbox/`** | Drop folder for outside sources: Revit or Rhino exports, phone photos of paper sketches, Miro exports. |
| **Stale badge** | A mark on a slot when a later decision changed what it shows. |

## Precedents

| Term | What it means here |
|---|---|
| **Window** | A precedent window: a short, targeted search (2-6 references) opened by one question on entering a step, or by a reviewer naming a reference. PW0 typology sweep, PW1 concept/parti, PW2 organisation, PW3 structure, PW4 envelope, PW5 materiality, PW6 lighting, PW7 presentation, PWx cross-domain. |
| **Typology sweep** | PW0, at step 2: how buildings of this type organise program, users and site. |
| **Rules and forces card** | Optional card dissecting a precedent into what it does consistently (rules) and what pushed it there (forces), ending in a rule → move line. |
| **VERIFIED / FAN-SOURCE / UNVERIFIED** | Source tags for cross-domain claims (theme parks, trails, gardens). |
| **Unconfirmed** | A reviewer-named reference until the user confirms the match. |

## Scripting

| Term | What it means here |
|---|---|
| **Stream** | A line of scripting work, tagged with one word in the HANDOFF entry: `[stream: hall-structure]`. `[stream: x, learning]` marks deliberate skill-building. |
| **Scripting mirror** | Table in each gate checklist: sessions per stream vs whether the stream shows in the deck or storyboard. A stream with 3+ sessions that doesn't show is flagged, unless tagged `learning`. Warning only. |
| **Earns its place** | A declaration (a decision entry) before rolling out a system, tying systems together, or building a family set: concept sentence that carries it, where it is experienced, special places, proven at one place yes/no, one review or the user's override. Never blocks. |
| **Prove at one place** | Build and review a system at one location before scaling it. |
| **Depth ladder** | Advice on test depth: prototype → proven at one place → rolled out. Claude suggests; the user decides. |
| **Argued / solver** | Labels on any placement: argued = placed by a stated design reason; solver = placed by a search, with its objective written beside it. |
| **Rule of three** | A pattern used in 2 projects or 3 studies is a candidate for promotion into `tools/`. Applies to the tool's own deferred features too. |

## Voices (roster skill)

| Term | What it means here |
|---|---|
| **Collaborator** | The generative voice. States the parti status and the user's likely defence before proposing. |
| **Client** | The client voice; in studio it also asks "how will the grader read this client?". |
| **Critic** | Reads the spine first, proposes only, challenges one locked decision per gate. |
| **Archive** | Retrieves the user's own prior decisions; says "nothing on record" rather than inventing. |
| **Presentation Coach** | A checklist run at deck lock and before each run-through: time by section, one image one point, `from:` trace, colour-blind check, backup slides, the parti in minute one. |

## Other

| Term | What it means here |
|---|---|
| **Parti** | The organising layout idea of a scheme. At G2: a diagram, or an explicit "emerging from the plan" note. |
| **Concept sentence** | The one sentence the building carries. Required at G2. |
| **Claims from geometry** | No area, height, fit, code or visibility claim without a computed check or a model view beside it. |
| **Close-out / fold-back** | Step 7: Tool-Learnings disposition, de-projectified questions into the roster, script promotion candidates, project to private storage, scan clean, Current Design kept as "how it evolved". |
| **De-projectify** | Strip a question of project, site, client and person so it works on other projects. |
| **Scan** | `tools/scan.py`, the privacy check run before any public commit or publish. |
| **Library** | Cross-project store (site moves, materials, `Parked-Ideas.md`). Promotion only at close-out. |
| **Vault** | The user's personal precedent collection; path in the Frame block or local config. |
| **Parked** | An idea set aside but kept, with what would revive it. |
