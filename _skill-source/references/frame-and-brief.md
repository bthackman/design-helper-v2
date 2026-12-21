# Frame and brief (Steps F and 1)

Purpose: set the rules of the game, then write an argued brief and a client worth designing for.
When to load: a new project starts; the Frame block is written or changed; the brief or client profile is written or revised; a reviewer or client changes who the client is (L-Reframe).

## Step F: Frame

Frame must exist before Step 1 writes anything. No gate, no voices.

1. Copy the template folder into the project. (The router has already checked the skill version line.)
2. Ask for the inputs in one message: course outline or contract, review calendar, deliverable spec, mode. Ask the target format before anything else about output.
3. Write the Frame block at the top of `00_Brief.md` on the user's go-ahead.
4. Create the Current Design page with the header only (no slots yet). See study-conventions.md.

### Frame block fields

| Field | Content | Default if not given |
|---|---|---|
| `mode` | studio / practice / competition. Sets the adapters in modes.md | ask |
| `external_sequence` | The order a grader or contract imposes, mapped onto Steps F-7. Use working drivers for whatever the grader asks for first | none (tool order) |
| `reviews` | Each review date → the gate it counts as (G1-G5), `intake only`, or `coach` for a run-through (the Presentation Coach runs before it). At G4, ask: "is there a run-through before the final? When?" | ask |
| `limits` | Sheet cap, presentation minutes, board count, any page or file limits | from the deliverable spec |
| `format` | Target output format | Bluebeam 11x17 template |
| `freeze` | Design freeze date (G4). Warning only | 6 days before final issuance |
| `models` | Folders for the Revit, Rhino or other model files. Scripts take these as arguments, never as literals | ask when first needed |
| `vault` | Optional override of the precedent library path (default: `vaultPath` in `config.local.json`; see precedent-method.md) | blank |
| `codename` | Optional working name. Competition: the name or motto is fixed last | none |
| `final` | The deliverable that is the project's end state: `<path> · <date> · <label>` (date and label optional; date defaults to G5). The Project page shows it as the final state. Add it at close-out | blank |

Example:

```
## Frame
mode: studio
external_sequence: site → concept → midterm scheme → final (mapped: 2, 3, 4, 6)
reviews: 2027-01-20 G1 · 2027-02-10 G2 · 2027-03-10 G3 (midterm) · 2027-03-24 intake only (mentor) · 2027-04-12 coach (run-through) · 2027-04-14 G5 (final)
limits: 12 sheets, 20 min talk
format: Bluebeam 11x17 template
freeze: 2027-04-08
models: <project>/models/revit, <project>/models/rhino
codename: —
```

Rules:
- Only reviews mapped to a gate are gates. Every review still gets an intake (roster skill).
- If the user changes the Frame later, edit the block and note it in HANDOFF. No other bookkeeping.
- Missing fields are fine. Write `ask` and move on; nothing blocks.

## Step 1: Brief + client

Inputs: typology, client source (invented, interviewed, or given).
Outputs: brief v0.x with a version header; client profile matrix and stakeholder split; motives; open questions; realism review. Feeds G1.
Precedent window: none here (PW0 runs in Step 2).
Current Design: nothing promoted. The header shows the brief version.

### Brief versions

- Put a version header on the brief: `brief: v0.3 · <date> · <what changed>`.
- Bump the version on any change to program, areas, client or operating model.
- Every test fit, study and generator records the brief version it used. G1 freezes one version for the test fits (see site.md).
- Competition mode: the brief is given. Interrogate it, don't rewrite it (modes.md).

### Client profile and stakeholder split

- Keep the 12-row client matrix: evidence → reading → position → implication. Drivers come from it (see drivers.md for the evidence tiers).
- Add a stakeholder split. One row per party: who decides, who pays, who operates, who uses, who approves. Give each their motive and what they would veto.
- Motives become the site search criteria in Step 2. Write them as forces, not solutions ("needs to be reachable without a car", not "near the train").
- Add the "reviewer's read of this client" check: how will the grader (studio) or the client decider (practice) read this client? The Client seat carries this question.
- **Brand is identity, not concept.** The client's name, logo and brand story stay on the client sheet, labelled "identity, not concept". Any design move that comes from the name gets `from: name` in its decision entry and faces the G2 name test (concept.md).
- New questions go to `03_Open-Questions.md` with IDs. Use status `defer-to-DD` for anything that can wait for Step 5.

### Voices

Run through the roster skill on request or at the end of the step:
- Client: the stakeholder set, one voice per party that matters.
- Critic (archetype panel): "Is the client trying to do too much?" "Which user need does this room come from?"
- Collaborator: on request.

### Realism review (fresh context)

An invented client drifts as decisions pile up. Run a review in a fresh context:
- **When:** once client discovery settles; again before drivers lock (G2); after any L-Reframe.
- **How:** a subagent that reads only the spine files and the course brief or contract. Read-only. It proposes; Claude in chat writes.
- **Ask it:**
  - Would a real board or funder sign off? Who is awake at night, who teaches, who cooks? Does the staff roster cover the operating calendar? Does funding cover year-round operation, not just the build?
  - Does any program element quietly trigger licensing (overnight beds, childcare, residential units)? Mark regulations unverified unless cited.
  - Program vs operating model: rooms missing for what the calendar says happens; rooms nothing uses.
  - Contradictions across files, quoted file by file.
  - Brief alignment in spirit: hierarchy, circulation, long-span vs short-span, systems, stated minimums.
- **Fix the story before growing the building.** Prefer changing the operating model over adding area. (Alpha test: a licensing problem was solved by recasting one room and rewriting the funding model, with no area added.)
- Log the findings and the fixes as decision entries with `why:`. If the user skips the review, note it in HANDOFF.

### Stale-phrase grep

After any restated decision (a renamed room, a changed cadence, a retired program element):
1. Grep the spine, `_drafts/`, every board and the storyboard for the old phrases.
2. List the hits in chat with file and line. Edit on the user's go-ahead.
3. Check whether any driver has lost its premise. If so, flag it for restating or retiring (drivers.md).

One change ripples into drivers, open questions and board copy. (Alpha test: a driver died with the room it depended on and had to be restated.)

## L-Reframe loop

| Trigger | Returns to | Required sweep |
|---|---|---|
| A reviewer or client changes who the client is | Step 1 | Brief version bump; stale-phrase grep; test fits re-labelled |

Sweep in order:
1. Log the reframe as a decision entry with `why:` and the source (`from: reviewer` or `from: client`).
2. Bump the brief version and write what changed in the header.
3. Run the stale-phrase grep.
4. Re-label existing test fits with the brief version they used. Old ones keep their old label; they are not silently updated. If a test fit on Current Design no longer matches, set its stale badge.
5. Re-run the realism review.
6. Check working drivers against the new client. Retire what lost its premise (drivers.md).

Use "dream, then converge" for the new framing (concept.md): open several readings of the new client before settling on one.

## Done when (feeds G1)

Claude fills this from the spine and HANDOFF at G1 (gates.md):
- Frame block present.
- Brief version ready to freeze for test fits.
- Client matrix and stakeholder split written; motives listed.
- Realism review logged, or its skip noted.
- Open questions listed with IDs.
