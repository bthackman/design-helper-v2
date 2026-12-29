# Study conventions, the record, and Current Design

Purpose: where work goes, how the record is kept with the least bookkeeping, how drawings reach the Current Design page, and the scripting and privacy rules.

When to load: at the first session of a project, at every session end, whenever a study, script, decision or open question is created, and before any commit.

## Session start

1. **Skill version check.** Compare the `version:` line of the installed skill with `_skill-source/SKILL.md` in the tool repo. If they differ, tell the user the installed copy is stale before doing anything else.
2. Read `HANDOFF.md`, the Frame block at the top of `0_Spine/00_Brief.md`, and the last 5 decision-log entries.

## Studies

- A study is one dated folder inside its phase folder: `<phase folder>/<Study>-YYYY-MM-DD/`. A new attempt is a new folder, not an overwrite.
- Every study has a `NOTES.md` with this 4-field header (template: `_templates/Study-NOTES.md`). Other fields are optional.

```yaml
phase: <step name, e.g. concept>
date: YYYY-MM-DD
status: working | kept | parked | superseded
promotes: {parti: parti-v2.png}   # optional; pre-fills the session-end prompt
```

- Scripts live in the study's `_scripts/` from the first run. Paths come from arguments or the Frame block, never literals.

## HANDOFF.md

- Holds the current state plus the **last 3 sessions**. At each session end, move the oldest entry to `handoff/YYYY-MM.md` (month of that entry).
- One entry per session: date, what changed, what's next, any gate override, any loop entered.
- Tag scripting work with one word: `[stream: hall-structure]`. Tag deliberate skill-building `[stream: lighting, learning]`. The scripting mirror reads these tags (gates.md).

## Session end (two steps only)

1. Write the HANDOFF entry (with stream tags).
2. List the drawings made or changed this session and ask: **"Promote anything to Current Design?"** Pre-fill from any study `promotes:` line. Promote nothing without a yes. A promote also rebuilds the Project page; if nothing was promoted, run `python tools/project.py --no-open` so the page shows today's decisions and studies (`--check` says whether it is out of date).

## Decision log (`0_Spine/02_Decision-Log.md`)

Newest first, one heading per entry. IDs never reused.

```markdown
### D-14 · 2026-11-30 · Hall moves to the north court
why: arrival from the trail head reads first; R12 asked for it
status: working | locked | superseded by D-n | retired
from: <precedent> — <rule> → <move>   (or: reviewer R-n / site / client / name)
```

- `from:` is optional but expected whenever a precedent, reviewer, site fact, client trait or project name caused the move. A `from: name` entry triggers the name test at G2 (concept.md).
- Earns-its-place declarations are decision entries (gates.md).

## Open questions (`0_Spine/03_Open-Questions.md`)

One heading per question: `### OQ-n · raised YYYY-MM-DD · <question>`, then `status:` and `next:`.

| Status | Meaning |
|---|---|
| open | Needs an answer; listed at each gate |
| answered | Closed by `D-n` (name it) |
| defer-to-DD | Real but not needed before Resolution; reopen at step 5 |
| parked | Not pursued; keep the reason |
| dropped | No longer relevant; keep the reason |

Never delete an OQ.

## `0_Spine/_drafts/`

- Name: `YYYY-MM-DD_<topic>-<Kind>.md`. Kinds: `Notes` (review intake), `Checklist` (gate), `Draft` (text for review), `Plan`, `Predictions`.
- Review drafts are rendered to HTML with `python tools/md2html.py <file>` and opened in the browser. The user cannot read .md in the terminal; always give the HTML link.

## Current Design

`Current-Design.html` at the project root answers one question: where does the design sit right now? It is generated, read-only, and shows only the latest drawing per slot, with arrows back through dated versions. No OQs, decisions, metrics, scores or forms.

**Default slots (4):** `site-plan`, `parti`, `plan-<level>` (one per level, added as levels appear, e.g. `plan-L1`), `section`. Add `massing`, `elevation`, `materials` or `key-view` only when the user asks; offer `massing` when step 4 starts, so the form's history builds as it happens. Single-storey building: an `elevation` can take the section's place when the user says so. Multi-storey: keep the section and let it go stale visibly.

**Promote from chat (primary path).** The user says "promote this as the L1 plan; why: arrival moved". Claude runs, from the project root:

```
python tools/current.py promote <file> --slot <slot> [--why "..."] [--decision D-n]
```

It copies the file into `_current/<slot>/YYYY-MM-DD_<name>.<ext>`, marks the previous current version `superseded`, regenerates the page and Claude prints the link. Data lives in `current.yaml`: per slot, ordered versions with `date`, `file`, `why`, `decision`, `source`, `status` (`current`, `superseded` by a later promote, or `retired` by `retire`). Backfill uses `--date YYYY-MM-DD`; a backdated version joins the history without taking over. `--inbox` instead of a file promotes the newest file in `_inbox/`. PDFs get a page-1 PNG preview.

**`_inbox/` for outside sources.** Revit or Rhino exports, phone photos of paper sketches (OneDrive syncs them), Miro exports. "Promote the newest inbox image as the site plan" is a valid request. Record the `source` ("Revit export", "sketch photo", "Miro", study name).

**Retire.** `python tools/current.py retire <slot>` retires the latest version; the one before becomes current. Retired versions stay in the arrow history, marked. Nothing is ever deleted.

**Stale.** When a later decision changes what a slot shows (e.g. a massing reopen), say so in HANDOFF and offer to mark the slot stale (`current.py stale <slot> --reason "..."`, `--clear` to remove) or promote a new version. A promote clears the badge.

### Promotion table

| Step / gate | Promotes to | Retires |
|---|---|---|
| F, 1 | Nothing (header only) | — |
| 2 | Site plan ← shortlist map (optional) | — |
| G1 | Site plan ← chosen site + boundary; Floor plan ← block test fit (caption: brief version) | Shortlist map |
| 3 | Parti ← parti/concept sketch; Floor plan ← concept layout; Site plan ← layout on site | Test fit |
| G2, G3, G4 | No change; promotion continues as normal | — |
| 4 | Floor plan(s) per level ← schematic plans; Section ← key section; Site plan ← position/flows plan; [Massing/3D] | Concept layout (parti stays unless redrawn). Each massing reopen adds a version with its `why` |
| 5 | Floor plans ← DD plans; Section ← DD section; [Elevation], [Materials], [Key view: night read] | Schematic plans |
| 6 | [Key view ← hero vignette] | — |
| 7 | Page kept as the final state; slot histories become the "how it evolved" record | — |

## Scripting policy (S1-S10, condensed)

Scripting is kept, budgeted and channelled; it is never blocked.

| Rule | Do this |
|---|---|
| S1 Home | Scripts in the study's `_scripts/`; paths from arguments or the Frame block; generators have `--check` that writes a PNG |
| S2 Stream tag | One word in the HANDOFF entry; `learning` for deliberate skill-building |
| S3 Mirror | At each gate, count sessions per stream; flag 3+ sessions not visible in deck/storyboard unless `learning` (gates.md). Warning only |
| S4 Depth ladder | Advise: prototype (smoke test + check image) → proven at one place (key tests) → rolled out (full suite). The user decides |
| S5 Earns its place | Declaration before roll-out, tying systems together, or a family set (gates.md). Never blocks |
| S6 Host-app unknowns | One change per round; ask for one in-app screenshot before coding a fix; render one bay before scripting a set; quarantine unverified behaviour; mark "NOT YET RUN" until run (revit-route.md, rhino-route.md) |
| S7 Generator contract | State the objective; compass headings; symmetry flag; fit check against massing and walls; preview before hand-over; label "argued" vs "solver"; read conventions from data |
| S8 Tests | Redirect every machine path; print the real artefact; mutant anchors must be found |
| S9 Promotion | A pattern used in 2 projects or 3 studies is a candidate for `tools/`; promote at close-out or a scheduled tool session (close-out.md) |
| S10 Version control | Each project in its own private repo; no `_backup-*` copies; commit from one machine at a time |

## Privacy

- **Projects never go in the public tool repo.** Each project lives in private storage with its own private repo.
- Real reviewers appear in project files by role label only (mentor, instructor, juror). Per-person notes, if any, live only in `_private/`.
- Run `python tools/scan.py` before any commit to the public repo and before publishing any page. Fix every hit first.
- No user paths, account names, firm names or claude.ai links in anything public.
