# Design Helper V3 · first working study

**Release 9 · v3-studio** — [Current handoff](HANDOFF.md) · [Portable Studio](studio.html) · [Verification](checks/README.md). The earlier milestones below remain available.

**Development** · [Resume here](HANDOFF.md) · [Roadmap and package tests](ROADMAP.md) · [Session workflow](../AGENTS.md)

[Assessment](../ChatGPT-Astra-Assessment.md) · [Companion instructions](SKILL.md) · [Example](example.json)

The design question and the production task share a study. A change to a detail can trigger a fresh look at the room. A discovery about the room can change the detail.

## Room study

[WP05 · Eight beds](WP05.md) · Sketch first, compare three organizations and test a fixed shell.

## Studio dashboard

[WP04 setup and adoption](WP04.md) · Run `python v3/workspace_demo.py ../Studio-trial` with the drawing dependencies installed and a new destination. Open Studio.html to compare revisions, find studies and recover the next task.

## Study memory

[WP03 · Resume a study and compare affected drawing revisions](WP03.md). With the drawing dependencies installed, run `python v3/memory_demo.py ../Room-study` in a new destination. Open Project.html and choose Study review.

## Room comparison

[WP02 instructions and assumptions](WP02.md) · Install `python -m pip install -r v3/requirements-wp02.txt` for the full test suite and drawing generator. Run `python v3/dorms.py private-study` to create the two-sheet PDF and self-contained board. Keep generated files outside Git.

## Area programming

[WP01 instructions, example results and response trials](WP01.md)

Run `python v3/schedule.py v3/rooms.csv v3/brief.json` from the repository root for an offline CSV and printable HTML comparison.

## Try the design board

From the repository root with Python 3.10 or later, run `python v3/studio.py v3/example.json`. Open `v3/example.studio.html` locally. Record a first impression, reveal the prepared critique, choose a test and download the working notes. The library brief is fictional and has no drawings. To compare real views, add an optional `"image": "view-a.png"` to each option in a private copy of the JSON. Images are embedded in the page. Keep the page and exports private.

For a real study, give the AI [SKILL.md](SKILL.md) and the relevant brief or drawing. Try “Compare two ways to give someone entering alone a place to pause. Let me read the plan first. Show what each would change in the wall section.” Save the resulting JSON beside the private study drawings and run the same command with that file path. Rebuilding overwrites the generated page. Download notes before closing or refreshing. Return them to the project conversation to reconcile any agreed changes.

This companion runs alongside V2. It is not installed into the packaged skills. The local renderer uses only the standard library. It presents saved material, without inference, model writes or automatic changes to project records.

## Use across a project

| Moment | Creative question | Production check |
|---|---|---|
| Client discovery | Whose daily routine is absent from the brief? | Validate a scenario with the client and update the programme. |
| Site | Where does the approach first feel like arrival? | Trace a winter route on surveyed grades. |
| Concept | Could the same welcome come from an opposite parti? | Compare equal-area sketches with matching views. |
| Schematic | Where can someone hesitate without being in the way? | Overlay pauses, door swings and movement in plan. |
| Resolution | Does the deeper reveal shelter or isolate? | Compare seated sections and coordinate the wall build-up. |
| Documentation | What quality could a default detail erase? | Trace the intention through plans, details and schedules. |
| Tender and construction | What does a proposed substitution change in use? | Compare samples or mock-ups and record the responsible reviewer's decision. |
| Presentation | What experience does the key image conceal? | Pair it with an ordinary route and a measured section. |
| Occupancy | What did people do that surprised us? | Compare consented feedback with the original prediction and capture a transferable lesson. |

## Next experiments

1. Link approved study notes to the V2 project page and open questions. Test that a superseded section visibly reopens its dependent study.
2. Pilot a private Daily Crit exchange. Revisit one spatial principle on a different typology before showing the old critique. Look for independent observation and justified disagreement.
3. Carry one decision through a model revision, drawing issue, substitution and occupant review. Test whether both the original intention and contrary evidence remain discoverable.
4. Compare against a normal studio session. Ask what changed in the design, what the architect learned and how much time the process consumed. Remove steps that merely create records.

Run `python -m unittest discover -s v3` for the renderer checks. These tests cover software behaviour. The coaching method still needs live trials.
