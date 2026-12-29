# A1 — Critical process elements to expand, change, add or cut

Reviewer lens: which parts of the design process matter most, based on what happened in the RAIC400 alpha test (Cairn Youth Centre, final grade A-).
Date: 2026-12-17. Read-only review. Reviewers are named by role only.

**Sources** (paths relative to `Projects/RAIC400-Youth-Science-Centre/` unless marked ROOT):
- `Tool-Learnings.md` (TL)
- `Reviewer-Persona.md` (RP), comments R1–R78
- `HANDOFF.md` (HO)
- `0_Spine/02_Decision-Log.md` (DL), `03_Open-Questions.md` (OQ), `state.json`, `05_Close-Out.md`
- ROOT `_skill-source/SKILL.md` and `references/phase-*.md`
- Folder listings and file dates

---

## 0. What the record says, in five lines

1. **The tool's phase order was mostly ignored, but the spine held.** The work ran: client → precedents → site → concept/parti → drivers lock (10-18) → second site pass → program-first massing → structure → materiality → lighting → deck. Concept, structure, lighting, presentation and review intake were the phases with the most activity. The skill has no reference for any of them.
2. **Effort went where the scripts were, not where the grade was.** From 11-13 to 12-06, HO has about 40 session headings. Most cover Rhino, Revit and Dynamo work on structure, the dissolve and lighting. The 11-02 jury had asked for a day in the life (R36; OQ 58 calls it "the main ask for the final"). Vignette work only started 12-02 to 12-06. At the final, reviewers asked for more time on the architecture and the day in the life (R72, R76).
3. **The three substantive final criticisms all trace to process gaps the tool could have caught:**
   - The name drove the design (R78).
   - The dissolve felt tacked on (R73).
   - Precedents weren't linked to moves (R71).
4. **Pace was criticised at every review** (R31, R75, R77). The course limit was about 20 slides (DL 10-15). The midterm grew to 38 sheets (HO 10-31). The final had 42 main sheets (HO 12-12).
5. **The tool's own instruments went unused:**
   - The HTML Studios were never opened. `_UI` was last modified 09-10.
   - `state.json` was last updated 10-18.
   - Five phase templates stayed blank: Massing-Options, Program-Test-Fit, Site-Details, Material-Palette, Close-Out.
   - The real records were HANDOFF, `_drafts/`, dated folders and the decision log.

---

## 1. Ranked list

| # | Element | Action | Size | Confidence |
|---|---|---|---|---|
| 1 | Concept / parti phase, with a name-and-metaphor discipline | ADD (new phase) | L | High |
| 2 | "Earns its place" gate for formal systems and kits of parts | ADD (gate) | S–M | High |
| 3 | Precedent → move trace | CHANGE (precedents + decision log) | M | High |
| 4 | Experience thread (day in the life, arrival, exposures), run from concept onward | ADD (cross-phase strand) | M | High |
| 5 | Presentation phase: story, time budget, distil | ADD (new phase) | L | High |
| 6 | Effort-vs-grade check at every gate | ADD (gate field) | S | Medium-high |
| 7 | Project record: HANDOFF-centred; phase docs as indexes; no manual state | CHANGE | M | High |
| 8 | Massing method: replace the Studio with program-first plus a generator/model route | CHANGE + CUT | M | High |
| 9 | Claims must come from geometry (model-report contract) | ADD (cross-cutting rule + reader) | M | High |
| 10 | Review intake + calibrated critic (grader / jury / delivery) | ADD (protocol); CHANGE roster | M | Medium-high |
| 11 | Drivers: philosophy layer, working drivers, late lock, retire state | CHANGE | S–M | Medium-high |
| 12 | Light structure pass ("look right", expressed vs hidden) | ADD (bounded) | M | Medium |
| 13 | Site: two passes (select; argue the position) as a layer series | CHANGE (formalise) | M | Medium |
| 14 | Precedent search: lighter, just-in-time studies by default | CHANGE (demote heavy gate) | S | Medium |

### 1. Concept / parti phase, with a name-and-metaphor discipline (ADD, L, high)

- **What it is:** a named phase between site and massing. It covers narrative, parti options, a one-line concept, the statement and the diagram. It is allowed to loop.
- **Evidence:**
  - **Concept work ran outside the tool for about four weeks.** It ran from 10-05 to 10-29 in about ten `_drafts/` files (TL "Concept and parti", L-size, rated "fold-back candidate #1").
  - **The instructor asked for the parti twice** (R5 10-05, R24 10-21).
  - **The parti locked only on 10-29** (DL 10-29). The drivers had locked 11 days earlier (DL 10-18).
  - **The name came first, as client branding.** "Cairn Youth Centre" was picked on 09-24 from a naming shortlist (DL 09-24, row 62), before any design work.
  - **Then the name kept climbing back into the design:**
    - concept (mentor R12, 10-15)
    - demoted to micro element (instructor R21, 10-21)
    - courts as "cairns" (DL 10-18)
    - "journey of the cairn" material concept (DL 11-28)
    - cairn walls and the cairn-red parti (HO 12-07)
  - **The final reviewers named it:** the name was "married too early" and drove the design (R78). Ben accepted the post-rationalising point.
  - **Other concept-stage lessons were logged but are not in the tool:**
    - sort ideas by kind (concept / parti / purpose / element) (TL 10-29)
    - the statement tells the building's story (TL 10-18)
    - the concept is a merge of options, not a winner (TL 10-16)
    - ideas can be demoted in scale (TL 10-21)
- **Change:**
  - Add a Concept phase reference covering those steps.
  - Add a **"name quarantine"**: a client or project name is branding until the concept phase has tested it against the drivers.
  - Add a **move-origin tag** in the decision log (site / client / precedent / reviewer / *name-metaphor*). Any move tagged name-metaphor gets a challenge at the next gate: "would this move exist without the name?"
- **Payoff:** this goes straight at R78, the most "architectural" criticism at the final. It also gives the repeated parti requests a home.
- **Honest caveat:** in studio, a strong name also helped. The midterm concept line landed (R34). The aim is to hold the name loosely, not to ban metaphor.

### 2. "Earns its place" gate for formal systems and kits of parts (ADD, S–M, high)

- **What it is:** a short check before any formal system is rolled out to every node, scripted, or tied to other systems. A formal system here means a kit of parts, the dissolve, or a structural language.
- **Evidence:**
  - **The bent-tree / X4 kit was built out before anyone tested it.** It ran from 10-22 through Rhino, statics checks and Revit families for dorms, hall, field station and corridor (HO 11-13 to 11-15, about 15 session entries). The instructor then questioned the parts themselves: unseen geometry on a hidden building, use it at a few places only (R40–R43, TL 11-16).
  - **The dissolve repeated the pattern.** The mentor's idea came in on 11-25 (R55). Within about 10 days it became decisions (DL 11-28), a generator, place-script integration with 200+ tests (HO 11-30), and lighting tied to its stations (DL 12-04: "bollards are the last stage of the dissolve"). A practice reviewer read it as "tacked on and unnecessary" (R73).
  - **TL 12-17 says it outright:** "Effort spent is not evidence it belongs."
  - **The persona never challenged a locked kit** (RP §4, 11-16 row).
- **Change:** a one-sheet gate before scaling any system:
  1. Which driver or concept sentence carries it? Quote the sentence.
  2. Where is it experienced: inside, outside or hidden?
  3. Simple everywhere, special at named places. The user names the places.
  4. One review on the part alone before it goes to every node.
  5. If dropped, it becomes an "explored and set aside" backup package (R45, R74).
- **Payoff:** this is the cheapest fix for the biggest waste. Roughly three weeks of tooling went to two systems that reviewers questioned.

### 3. Precedent → move trace (CHANGE, M, high)

- **What it is:** each architectural decision names the precedent (or other source) it came from, and the deck shows it at the decision, not on an early precedent sheet.
- **Evidence:**
  - **The final reviewers asked for exactly this** (R71, R72). TL 12-17: precedents and decisions lived in separate records and were never linked on the sheets.
  - **The formal precedent board went stale.** It was locked on 09-23 (DL) and scored against W1–W5, which were retired on 10-09 (TL "second precedent loop").
  - **The precedents that actually shaped the scheme came later, in reviewer-prompted mini-studies:**
    - SANAA / COBE (10-16)
    - Thorncrown / Shim-Sutcliffe (10-22, 10-30)
    - Busch House in the Forest as lead (DL 11-16)
    - Boyd fins for the hall (DL 11-30)
    - Zumthor / Salmela / Capilano rules-and-forces studies (DL 11-28)
  - **The mentor's "rules and forces" method was what turned precedents into decisions** (R59; TL 11-28: precedent studies "settle a material split faster than a palette exercise").
  - **The derivative risk was real.** The bramble lattice read as a Thorncrown copy (DL 10-30).
- **Change:**
  - Make **rules + forces** the standard precedent card: what rule, what force, which move it licenses, and what is the project's own.
  - Add a `source` column to the decision log, linked to the card.
  - Add a deck generator step that prints "after X" on each decision sheet.
  - Add a cross-study synthesis before materiality (TL 11-28).
  - Keep the derivative-risk line (TL 10-30).
- **Payoff:** this fixes R71 and R72 directly. It also makes the logic behind the design explainable, which matters more in practice than in studio.

### 4. Experience thread: day in the life, arrival, exposures (ADD, M, high)

- **What it is:** a walkthrough artefact (stations, what you see, what you feel, time of day or season) started at concept and re-run at every gate. It should not be a set of renders made at the end.
- **Evidence:**
  - **The jury asked for it on 11-02** (R34, R36, R37; OQ 58, "the main ask for the final").
  - **The tool had the material to build it early.** The Choreography study (11-04) built a strong question set (RP "Choreographer" voice).
  - **The arrival flaw was found by reviewers, not by the tool.** The entry faced a wall (R47, R51, R53), three weeks after the jury's request, and neither the tool nor the persona caught it (RP §4, 11-23 row).
  - **The vignettes came late.** They were storyboarded 12-02, prompted 12-06 and re-done after the 12-08 hall remodel (TL 12-08).
  - **The final still asked for more day-in-the-life time** (R76).
- **Change:**
  - Make an "experience script" a spine file next to the drivers.
  - Run three standard checks at each massing and space-planning gate:
    - first view from each door
    - exposures per station
    - legibility before mystery
  - Write vignette shot lists from the script during concept. Rendering stays late; content is fixed early.
  - Fold the Choreographer questions into the general critic.
- **Payoff:** this puts design time behind what practitioner juries actually grade ("experience over diagram", RP §2). It also catches arrival mistakes weeks earlier.

### 5. Presentation phase: story, time budget, distil (ADD, L, high)

- **What it is:** a real phase reference. It covers the target format, a sheet cap, a storyboard gate, a time budget by section, the language for iteration, and delivery practice.
- **Evidence:**
  - **Pace was criticised at the midterm, the run-through and the final** (R31, R75, R77). It is the one constant comment.
  - **The limit was about 20 slides in 8–10 minutes** (DL 10-15). The midterm storyboard reached 38 sheets (HO 10-31). The final had 42 main sheets (HO 12-12).
  - **Twenty-two storyboard rounds ran in two days** (HO 10-27 to 10-29).
  - **The timer scaled every slide evenly** (`TARGET_TOTAL = 600`, HO 12-12). The final reviewers asked for context and process compressed and the architecture given the time (R76).
  - **Other lessons that worked but sit only in TL:**
    - storyboard before rendering (R65)
    - "iterated away from" wording (R74)
    - fonts stored locally (TL 11-01)
    - HTML → Bluebeam export (TL 11-01)
    - ask the format first (TL 10-18)
- **Change:**
  - Add a phase with a **hard sheet cap drawn from the brief**.
  - Add a **section time budget** set before any sheet is made, for example ≥50% architecture plus day in the life. Practice runs are scored against it.
  - Add a **distil pass**: every sheet answers "what one point?"
  - Add a storyboard gate, backup slides for dropped directions, and the export pipeline.
- **Payoff:** this addresses the most repeated comment in the whole record. It is also reusable for competitions and client presentations.

### 6. Effort-vs-grade check at every gate (ADD, S, medium-high)

- **What it is:** a few lines at each gate covering:
  - what the last N sessions were spent on
  - what the next review will judge
  - the open high-priority reviewer asks and how many days they have been open
- **Evidence:**
  - The 11-02 to 12-06 effort pattern described in §0 point 2.
  - Day-in-the-life open about 30 days while lighting families went through revs A–F (DL 12-04, 12-06).
  - TL 12-04: "No lights in BOH or offices (never rendered)". This was the right instinct, applied late and locally.
- **Change:**
  - At each gate, list open reviewer asks with their age.
  - Flag any stream (scripts, families, tests) that has used more than X sessions without appearing in the deck or the experience script.
- **Payoff:** this guards against the tool's real strength: it can automate anything, so it will. It is cheap to add.
- **Caveat:** Ben enjoyed and learned from the automation (TL 12-04 lighting lessons). The check is a mirror, not a ban.

### 7. Project record: HANDOFF-centred, phase docs as indexes, no manual state (CHANGE, M, high)

- **Evidence:**
  - **HO (2,030 lines) was the real session record**, and it is not in the tool's structure (TL "HANDOFF is the real session record").
  - **`state.json` was frozen on 10-18** while work ran to 12-17. It still shows massing "in-progress" and space planning "not-started".
  - **Five templates stayed blank.** The work went to more than 50 dated folders.
  - **`_drafts/` held 27 files**: reviews, dreams, statements.
  - **The decision log lost its ordering.** Rows from 11-26 to 11-30 were appended at the bottom of a newest-first table (DL rows 104–114).
  - **Generators first lived in the scratchpad** (TL 10-09).
  - **The Revit/Dynamo scripts and model reports live outside the project folder** (`RAIC 400/Revit/...`).
- **Change:**
  - Make HANDOFF, `_drafts/` (with naming rule) and `_scripts/` first-class.
  - Generate phase "index" pages from dated folders, or drop the phase docs.
  - Derive state from HANDOFF/DL instead of hand-editing it.
  - Add a decision-log linter for order and required fields.
  - Declare an external model folder in project config.
  - Replace `05_Close-Out.md` with this fold-back format, which is what actually happened.
- **Payoff:** less ceremony, and the record matches reality. This is a precondition for colleagues using the tool.

### 8. Massing method: program-first plus a generator/model route; cut the Studio as default (CHANGE + CUT, M, high)

- **Evidence:**
  - **The Studios were never used.** The phase-3 reference and SKILL.md centre on Massing Studio (sliders, Stage 1→2 promotion, room-massing mode, trade-space plot). None of it ran (TL "Massing Studio … bypassed"; `_UI` untouched since 09-10).
  - **What worked was program-first.** Room squares on a journey came first (mentor R15, TL 10-15), then:
    - variant pages with fixed metrics (TL 10-16)
    - Ben's hand sketch as the plan of record (DL 10-20)
    - option fan-out agents (TL 11-20)
    - Revit model reports driving every later study (TL 11-12, 11-21)
  - **Phase 4 ran inside massing.** Program-Test-Fit stayed blank.
  - **Heated, covered and open areas** became the key metric split (TL 10-21; DL 11-24 "heated / sheltered / exposed").
- **Change:**
  - Rewrite phase 3 and phase 4 as one loop: program squares → route or courts → walk times → heated/covered/open metrics → user's sketch or model as the record → model report → generators.
  - Document the Revit/Dynamo and Rhino routes as live. SKILL.md still says "parked".
  - Retire the Studio spec to an optional appendix.
- **Payoff:** the method matches how Ben actually designs. It also removes about 60% of phase-3 reference text that guided nothing.

### 9. Claims must come from geometry: model-report contract (ADD, M, high)

- **Evidence:** a recurring failure, which Ben caught each time:
  - "Hidden from drop-off" was overstated (TL 10-16).
  - Clear heights and fits were quoted from memory, wrong twice (TL 11-12, 11-13).
  - Aspen "leans" were reported while the built geometry was plumb (TL 11-14).
  - A CSA A460 compliance claim was false (TL 10-30).
  - Sheds were assumed where Ben's model had gables (TL 11-21, 11-28).
  - Plans drew upper walls through rooms because the cut plane was ignored (TL 11-23).
  - Solver placements were presented as if argued (TL 10-25).
  - Kit studies drifted off the closed massing (TL 11-12).
- **Change:**
  - Adopt one rule: no area, height, fit, compliance or visibility claim without a computed check or a view from the model, stated next to the claim.
  - Define a model-report contract: rooms, roof faces and slopes, openings, levels and cut height, site furniture, toposolid.
  - Add a report diff (TL 12-08).
  - Tag every layout placement "argued" or "solver".
- **Payoff:** trust. In practice, a wrong number quoted to a client or consultant costs far more than in studio.

### 10. Review intake + calibrated critic (ADD protocol; CHANGE roster; M, medium-high)

- **Evidence:**
  - **78 comments came from at least six reviewer types.** Each review got its own intake note (TL "review intake protocol").
  - **The persona predicted poorly:** 2 hits + 1 partial of 8 at the midterm, and 1 + 1 of 9 at the final (RP §4). It forecast process questions. Juries asked about experience, cost and commitment. The final asked about the talk itself.
  - **The roster misread the parti** from an option's name (TL 10-25).
  - **Review subagents undid Ben's own rules** (TL 10-12).
  - **The valuable output was RP §3:** general questions a reviewer asks (defend it, show it, earn it, name vs design, arrival view, glazing line).
- **Change:**
  - Add an intake template: notes, items disregarded, OQs raised, tensions with the spine, alignment across reviewers.
  - Roster critics load RP §3-style questions in three profiles:
    - grader (process)
    - practitioner jury (experience, cost, commitment)
    - delivery (time, distillation, honesty)
  - Critics read the spine's stated parti and rules before critiquing.
  - Critics return proposals only, never edits.
- **Honest caveat:** the prediction score showed the persona does not predict well. Keep the score as a calibration log, not a goal.

### 11. Drivers: philosophy layer, working drivers, late lock, retire state (CHANGE, S–M, medium-high)

- **Evidence:**
  - Beliefs P1–P4 sat above the drivers and steered site and concept (TL 10-09).
  - W1–W5 were retired outright (DL 10-09).
  - The drivers locked after the concept layout, not before precedents (TL 10-18).
  - The external course order differed from the tool's (DL 09-22).
  - A coined word ("tame") was misread before Ben defined it (TL 10-18).
  - A rule adopted to answer a jury outlived its reason (TL 11-24).
- **Change:**
  - Add an optional philosophy section.
  - Make "working drivers" a named state.
  - Let the lock follow concept.
  - Add RETIRED with a "survives as" note.
  - Ask for the user's definition of any coined word.
  - At every gate, re-test locked rules against the parti.
- **Payoff:** the gate keeps its purpose without forcing a sequence that real courses and projects don't follow.

### 12. Light structure pass (ADD, bounded, M, medium)

- **Evidence:**
  - Structure became a de facto phase from 11-13 to 11-30 (Rhino statics, Revit placement, hall fins).
  - Ben's standard was "doesn't have to be engineering realistic, but it needs to look right" (TL 11-21).
  - Hidden vs expressed structure and doors/paths clashes were caught by eye, not by the tool.
  - TL 11-21 asks for "a light structure pass between massing and materiality".
- **Change:**
  - Add a one-page structure pass: module, zone systems, bracing, expressed-vs-hidden, door and route clearance check.
  - Cap it with the item 2 gate.
- **Caution:** this was the biggest effort sink. Expand only as a bounded pass. Do not turn it into a structural engineering module.

### 13. Site: two passes as a layer series (CHANGE, M, medium)

- **Evidence:**
  - **Pass 1, selection, worked.** The visual scorecard and criteria argued from client principles were already partly folded in (TL Phase 2).
  - **A second pass came after the concept** to "argue the position": 14 layer sheets on one base, a composite, and a 3D drape (TL 10-21, 11-01). The coworkers asked for this (R17).
  - **The final raised no site comments.** Site was the phase that worked best.
- **Change:**
  - Formalise both passes.
  - Make the layer-series format the deliverable.
  - Require sourced setbacks.
  - Add calibrated walk rings and a flows/arrival plan (R46).
  - Show no building on the analysis sheets.
- **Payoff:** moderate. Mostly writes down what worked, so it is lower priority.

### 14. Precedent search: just-in-time by default (CHANGE, S, medium)

- **Evidence:**
  - The full method (Search-Plan sign-off, 4-ring campaigns, awards ladder, 72-row board) ran once (09-22 to 09-23) and produced a shortlist that went stale within two weeks (item 3).
  - Later reviewer-prompted studies skipped the gate and were more useful (TL 11-04: "the Search-Plan gate was skipped … a single-topic study doesn't need the full gate").
- **Change:**
  - Default to short, targeted studies tied to a move. Use rules + forces cards. Verify claims by opening drawings (TL 09-23).
  - Keep the full campaign as an optional "deep search" for typology-unknown or competition work.

---

## 2. Kill list (effort without payoff in RAIC400)

| Kill / demote | Evidence |
|---|---|
| **Massing Studio, Test-Fit Studio, Project Window and the merged runtime as the default instrument.** This includes the Stage 1→2 promotion, room-massing mode and trade-space spec in phase 3. | Never opened during the project; `_UI` last touched 09-10; TL "bypassed". Keep the code archived. Don't spend maintenance on it unless a future project actually needs it. |
| **Blank phase templates:** Massing-Options.md, Program-Test-Fit.md, Site-Details.md, Material-Palette.md | All untouched (TL "Phase template docs stayed empty"; HO 11-30 "Material-Palette.md is still the blank template"). |
| **Hand-maintained `state.json`** | Stale from 10-18 to 12-17 with no harm noticed. Derive it, or drop it. |
| **`05_Close-Out.md` as a template** | Unfilled. The fold-back (TL + this review) is the real close-out. |
| **The mandatory precedent Search-Plan gate for every precedent pass** | Used once; the board went stale; later studies skipped it to good effect. Demote it to an option. |
| **Persona prediction score as a success metric** | 2–3 of 8–9 hits. The general question list was the useful part. |
| **Library / vault promotion rituals at each gate** | Little sign in the project record that they ran. The cost is invisible but real for colleagues. Keep them as a close-out step only. *Medium confidence: check with Ben.* |
| **Mock-test depth on every Revit script.** Note the tension: the mocks did catch real bugs. | 200+ tests per run on the dissolve placement, for a system reviewers questioned (R73). Gate the depth behind item 2, not by default. |

---

## 3. Open questions for Ben

1. **Concept naming:** do you want a hard "name quarantine" (no design moves from the name until the concept gate)? Or only the move-origin tag and a challenge at gates?
2. **Phase list:** do you accept this phase list?
   client → site select → concept/parti (with late driver lock) → program-first massing + space planning → light structure → materiality → presentation
   Experience and review intake would run across all phases. Or should structure, lighting and video stay as "methods" rather than phases?
3. **Automation appetite:** the item 6 check would have flagged the dissolve and lighting streams. Do you want that mirror, or was the scripting time itself a learning goal for you (IAP / Design Tech) that the tool should protect?
4. **Studios:** delete, archive, or keep for colleagues who don't script? Who is the colleague user, and do they use Revit, Rhino or neither?
5. **Practice projects:** institutional and transit projects have real clients, consultants and code. Should the concept phase's metaphor discipline apply the same way, or is there a "client-name/brand given" case?
6. **Sheet cap:** should the presentation phase enforce the brief's limit (for example 20 sheets) as a hard stop with a backup appendix? Or is it a warning only?
7. **Persona:** keep a per-project reviewer persona, or fold only the general questions into the roster and stop per-project predictions?
8. **Where should the decision-log `source` and move-origin columns live:** in the table, or as tags in a linked precedent card?
