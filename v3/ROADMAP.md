# Spatial Studio · SS01–14 development preview

1 January 2027 · Base 2fdd75d on v3-studio. [Use the preview and review remaining scope](SPATIAL.md). This partial checkpoint preserves the earlier Release 10 work below. No hosted deployment.

# Design Helper V3

**Release 10 · v3-studio** — [Current handoff](HANDOFF.md) · [Portable Studio](studio.html) · [Verification](checks/README.md). The earlier milestones below remain available.
## A studio that follows the work

23 December 2026 · Development plan 01 · Development branch · v3-studio

**[Resume from the current handoff](HANDOFF.md)** · [Session and push procedure](../AGENTS.md)

The work packages describe building the software. A designer can enter a project at any stage.

## Imagine a Tuesday in the studio

**08:40 · The area needs to come down.** You ask for 15% less dormitory area. The tool finds two different totals, notices one includes circulation and asks which basis governs. On a common basis it returns the target, an editable schedule and highlights the rooms where the change would land. You can stop there.

**09:20 · Something feels wrong.** The plan fits. Every bed now looks across the next bed. You sketch an offset. The tool puts the original and revised layouts beside each other at the same scale, cuts a section through the pillow and frames the forest from a reclining eye point. It leaves room for your first impression. A third study removes the projecting fins altogether. Which version gives someone privacy without making the room feel smaller?

**11:00 · Follow the idea.** You keep the offset but reject the deeper fin. The architect's words, the drawing revision and the area impact travel together. A model import is prepared. Until an export comes back, the board shows which geometry remains proposed. A later window change prompts a fresh look at the bed view.

**16:45 · Issue review.** The window schedule has caught up. One presentation image still shows the abandoned fin. The tool points directly to the image and the revision it depicts. Tomorrow it opens on that mismatch and the drawing you left on screen.

This is the long-term ambition. Each step below earns its place by making a day like this easier.

## Product decisions

- Let the request determine the response. Calculate directly, sketch freely, challenge when useful, produce when asked. The five perspectives are behaviours of one collaborator. No manual mode selection or five separate speeches.
- Always satisfy the requested output. For mixed work, present quantities and assumptions alongside spatial judgement. Never roll them into a single design score.
- Give the architect control over acceptance, issue and retirement. A sketch can precede its explanation. Silence carries no approval.
- Keep working alternatives cheap. Test one instance before generating a family, a campus or a deck.
- Protect concentration. Routine work adds no compulsory reflection, review ceremony or data-entry form. Raise a conflict when it could change the answer or the next deliverable.
- Maintain an independent technical path. Daily Crit is optional. Project work must be possible with no personal vault, external AI service or active coaching session when using local utilities.

## First milestone — one complete design change

Use a fictional small overnight learning centre as a reproducible test project. Keep the actual project replay private. The test project has 32 student places, four eight-place rooms and a comparison of sleeping-room net areas only. These are invented study inputs. Staffing, circulation, accessibility, code and feasibility need separate evidence.

| Study | Per room | Total | Reduction | Reading |
|---|---:|---:|---:|---|
| Existing | 50 m² | 200 m² | — | Baseline |
| A | 42.5 m² | 170 m² | 15% | Meets area target arithmetically |
| B | 44 m² | 176 m² | 12% | 6 m² over target |

The richer question is whether B buys a spatial quality worth the extra 6 m², and whether a third arrangement can keep that quality within 170 m². Compare drawings with the same furniture, orientation, scale and camera. Show missing dimensions as unknown. Arithmetic alone cannot establish fit or occupant experience.

**First release demonstration.** Start from a brief, generate the schedule, compare two drawn options, select one, revise a window, flag the affected view, update a drawing and reopen the project in a fresh conversation. The new session can explain what changed and produce the next work item without rereading the whole project. No demonstration counts as a live practice trial.

## Work packages

Each row is a releasable outcome. Split a row into smaller sessions at the listed checkpoints. Preserve the last usable version throughout.

| Package | Deliverable and checkpoints | Acceptance test |
|---|---|---|
| WP00 · Baseline | Existing V3 comparison renderer and sample. Check current test suite and build example. | Seven tests passed and sample built on 23 Dec. Interaction and project integration remain untested. |
| WP01 · Brief to area schedule | Read an editable room list, calculate consistent net areas and targets, export CSV and a printable HTML summary. Add short response examples for direct, creative and mixed requests. | Reproduce the table above. Reject mixed bases, duplicate IDs and missing quantities. A calculation request ends with the numbers. |
| WP02 · Draw the alternatives | Supply two dimensioned plan fixtures, a common-scale comparison and a section or eye-level study. Reuse the existing reveal and image support. | Changing scale or omitting an eye point makes the mismatch visible. The designer can compare A and B without hearing a verdict, or ask for direct advice. |
| WP03 · Select and resume | Link one accepted study to existing drawing history and a short handoff. Compare source revisions and show affected outputs. Add a read-only Project page link. | A change to a window flags the dependent view alone. A declined option never becomes current. A fresh session resumes from the handoff. |
| WP04 · Project setup and continuity | Create a project from scope, dates, units, people, deliverables and available evidence. Add a compact current-work view to the existing dashboard. | Begin with a blank brief or adopt an existing V2 project without rewriting its history. Retrieve an older governing decision ahead of five recent script edits. |
| WP05 · Site to scheme | Bring together site constraints, precedent moves, alternative massing, adjacency and program. Generate a comparable plan, section, massing view and area check per viable option. | One real site constraint changes an option. One observed experiential problem causes a redraw. Preserve rejected alternatives without requiring their defence. |
| WP06 · Model coordination | Pilot one Revit/Dynamo round trip using stable element IDs, units, coordinate reference and revision. Start with one bay. Add other routes only after repeat demand. | Compare returned geometry against intended dimensions and material assignments. A stale or absent return stays unverified. Only expand after checking the bay in the target application. |
| WP07 · Documents and issue | Connect one plan, elevation, detail and schedule to a revision. Create a review set, an issue manifest and an exception list. | A changed opening exposes a conflicting schedule and out-of-date image. An approved issue stays reproducible after later edits. Professional issue remains with the responsible team. |
| WP08 · Presentation and close-out | Assemble a storyboard from current work, budget rehearsal time by section, reconcile final images and preserve consequential lessons. Add a substitution and site feedback example where scope includes construction. | Find a superseded view, demonstrate one precedent-to-built-move link and distinguish unresolved, retired and resolved items. Produce a clean archive without asking the architect to triage every old note. |
| WP09 · Live pilot and release | Use the workflow from kickoff through a real submission. Compare against ordinary practice. Package the tested instructions, utilities, examples, upgrade notes and rollback procedure. | A second project can start independently. Record measured time spent on administration, corrections caught, lost context and design changes. Retain V2 until coverage is demonstrated. |

**Release order.** WP01–03 form the first usable trial. WP04–05 broaden it to a studio project. WP06–08 test delivery. Begin observing a live project as soon as one is available. WP09 assesses that evidence. Sequence later packages around actual deadlines.

## How the collaborator should behave

| Request | Useful first response | Stop condition |
|---|---|---|
| “What is 15% off 200 m²?” | 170 m², saving 30 m². | Done. |
| “How many people can occupy it?” | Distinguish intended users from regulatory occupant load. Establish use, area basis, jurisdiction and applicable source before giving a regulatory conclusion. | State what is verified and which missing inputs affect the answer. |
| “This feels institutional.” | Locate the first moment that feeling appears. Offer two different readings and one fast sketch test. | Leave room for an intuition to develop. |
| “Fit the same beds into less area without losing privacy.” | Calculate the target, draw alternatives and compare what a person can see from bed. | Identify the trade-off and the next drawing that could settle it. |
| “Update the family script.” | Deliver the change, test a representative input and explain any remaining in-app check. | Avoid unrelated design critique. |
| “Send this to issue.” | Check the intended set, revision, outstanding exceptions and approval route. | Keep draft, approved and distributed states distinct. |

## Studio review 01

23 December 2026

WP02 tested a screen within one room arrangement. It demonstrated a useful detail iteration. Broad schematic exploration still needs a trial. These are working preferences to revisit after a live project.

| Design question | What the tool should do |
|---|---|
| How might eight people sleep here? | Explore two to four different organizations, such as bunks around a shared space, beds arranged radially, or individual niches. Identify what each makes possible. |
| Can eight beds fit this irregular room? | Preserve the perimeter and openings. Test furniture and access against the supplied geometry. One good answer may suffice. |
| What happens with ten beds? | Retain the current plan as a reference. Show the changed capacity and where space, access or privacy is lost. |
| Can this entrance offer more privacy? | Hold the layout steady. Vary the screen or threshold and check the consequence. |

**Collaboration.** Follow the architect's sketch, design together, explore independently from a brief, or develop separate proposals for a later critique. Switch within a study. Keep competing work independent until comparison. A precedent or an occupant's perspective can seed an alternative when relevant.

**Attention.** Start with the decision that could change the next drawing. Early on, favour experience, spatial relationships and site. Later, check technical performance and assemblies in greater depth. Bring a concern forward when it could invalidate an early move. For example, separate a noisy common room from sleeping spaces while testing adjacency, then investigate acoustic assemblies during resolution. Treat simulated perspectives as hypotheses.

**Representation.** Quick room plans can be enough. Use sections for vertical questions and contextual axonometrics or perspectives to judge massing on a complex site. Reserve presentation graphics for selected work. Keep standalone HTML studies accessible from the central dashboard. Add overlays, zoom, toggles or markup selectively when the benefit justifies time, tokens and maintenance.

**Modelling.** Default to testing ideas together and letting the architect build the chosen scheme in Revit. Scripts can generate exploratory geometry such as radial massing, or handle repeatable production such as column and light placement. Use Rhino or Blender where useful. Verify the available tools each session and distinguish proposed geometry, a prepared script and a checked model result.

### Implications for upcoming packages

- WP03 · A study can be found and resumed without promoting its geometry. Verify that approval of a study never implies a Revit change.
- WP04 · Link independent studies from one project index. A designer should find both a discarded experiment and the accepted drawing without confusing them.
- WP05 · Trial a broad eight-bed brief and a fixed-room fit back to back. Check that the first yields distinct spatial ideas and the second respects the supplied boundary.
- WP06 · Test an exploratory geometry script separately from a repeated placement script. Keep manual modelling available and verify the first instance before scaling up.

## Technical direction

[Current V3 branch](https://github.com/bthackman/design-helper-v2/tree/v3-studio/v3) · [V2 project generator](https://github.com/bthackman/design-helper-v2/blob/v3-studio/tools/project.py) · [V2 drawing history](https://github.com/bthackman/design-helper-v2/blob/v3-studio/tools/current.py)

- Keep Markdown, current.yaml, dated studies and native design files authoritative in their respective roles. Continue generating portable HTML with Python. Never require an AI call to open a saved study.
- Store a study beside its inputs. Reference the source drawing, revision, units, assumptions, evidence, output and affected views. Start with relative paths and small JSON files. Add a rebuildable SQLite index only if measured retrieval problems warrant it.
- Keep observations, calculated results, professional judgements and accepted decisions distinguishable. Never infer that a model changed because an option won a discussion.
- Expand the existing dashboard incrementally. Show the active drawing, current task, consequential discrepancies and next deliverable first. Preserve search and history behind them.
- Keep public code and fictional fixtures separate from private project data, generated boards, paths, personal critiques and reviewer records. Test on copies. Review diffs before integration. Preserve an unmodified V2 route.
- Defer a hosted database, full interface replacement, persona orchestration and broad CAD automation until a specific recurring failure justifies them.

## Private project replay

Treat the record as evidence of discussion. Verify against dated drawings, selected versions and presentation material before drawing conclusions. A backfilled history cannot prove what was available during design.

1. **Site.** Hide the later choice. Inspect the site criteria and ask which condition would reverse the ranking. Compare with the eventual rationale.
2. **Massing.** Put the four alternatives on one base. Compare arrival, circulation and program before revealing which direction advanced.
3. **Breezeway.** Start with the heated link. Draw a sheltered alternative and test a winter arrival with bags, a meal trip and a gathering at dusk. Check the roof, wind exposure, doors, supervision and conditioned area. Determine what information could actually have prompted an earlier change.
4. **Dissolve.** Compare full, restrained and absent transitions under identical viewing conditions. Check what the frames and lighting contribute before assigning value to the work invested.
5. **Final review.** Compare the rehearsal, actual presentation and feedback. Check whether the audience could follow an architectural move without relying on the project name.

The reviewer already knows several outcomes. Use dated source cutoffs and a fresh session for each replay. Record hindsight as a limitation. Validate the method prospectively on the next project.

## WP01 build brief

**Goal.** Deliver the smallest useful production tool and test the collaborator's restraint in the same package.

1. Inspect the current branch, V2 program utilities and fixtures for reusable calculations. Reuse an existing calculation where it meets the test. Preserve the V3 renderer.
2. Prepare a fictional room schedule with scenario, room ID, room count, places per room, area per room in m² and area basis. Keep baseline, target reduction and comparison scope explicit. Calculate with decimal arithmetic. Never interpolate absent data.
3. Generate an editable CSV and printable HTML comparison with totals, places, target, delta, basis and exclusions. Preserve the source. Run from a temporary directory with no network.
4. Test the three scenarios, missing values, duplicate IDs within a scenario, negative areas, mismatched bases, changed capacity, rounding boundaries and escaped labels. Run the original suite too.
5. Trial the same input with the direct, exploratory and mixed prompts above. Check actual outputs manually. Passing Python tests cannot establish good design judgement.
6. Save one representative result and the tested revision. Stop before introducing a database, a new dashboard or a mandatory critique.

## Continuity across conversations

**Resume instruction**

> Continue Design Helper V3 from the latest verified handoff. Check the actual branch and working tree first. Read only the current package, relevant inputs and tests. Complete the next independently testable step, verify it, and refresh the handoff. Preserve existing project data and keep private examples out of public code.

**Handoff format** · Keep it short enough to read in under a minute.

- Package and last verified revision
- What works and where the output lives
- Test command and observed result
- Open risk or decision that changes the next step
- Next exact action and necessary files

Update at a working checkpoint or before an interruption. If interrupted mid-change, label it unverified and list the changed files. Keep one current handoff per development branch and separate private project handoffs. Code history holds implementation detail.

Follow the [development instructions](../AGENTS.md) at the end of every work-package session. The [current handoff](HANDOFF.md) supersedes earlier status notes. Git history preserves prior checkpoints.
