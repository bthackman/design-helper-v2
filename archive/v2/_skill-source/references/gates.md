# Gates, loops and the scripting mirror

Purpose: how to run a gate (G1-G5), fill its one-page checklist, take an earns-its-place declaration, compute the scripting mirror, and send work back through a named loop.

When to load: when a review mapped to a gate is near (check the Frame block), when the user asks "are we ready for G-n?", before rolling out any system, or when later work breaks an earlier step.

## Rules that apply at every gate

- **Nothing blocks.** A gate shows what is present and what is missing, then warns. The user's say-so always proceeds.
- **Log every override.** When the user proceeds past a warning, write one line in the HANDOFF entry: `G-n passed with warnings: <what was missing>; user's call`.
- **Only mapped reviews are gates.** The Frame block maps review dates to G1-G5. Every other review (class, mentor, practice, run-through) still gets an intake (see the roster skill) but no checklist page.
- **Between gates, every intake ends with two short tables:** the scripting mirror (checklist section 2) and the open reviewer asks with their age (section 4). No new page; they go at the bottom of the intake note. (Alpha test: 36 days passed between the midterm and the freeze with no gate, and that is where effort drifted. The same project ended with 61 of 97 open questions never closed.)
- **Iterate freely inside a step.** Move forward through a gate; move back only through a named loop, and run its sweep.
- Claude fills the checklist from the record. Never ask the user to fill it in.

## The gate checklist page

One page, written to `0_Spine/_drafts/YYYY-MM-DD_G<n>-Checklist.md`, rendered with `tools/md2html.py` and opened in the browser. The user reads it in under 2 minutes. Fill it only from:
- `HANDOFF.md` (and `handoff/YYYY-MM.md` if the gate looks back further than 3 sessions);
- `0_Spine/02_Decision-Log.md`;
- `0_Spine/01_Design-Drivers.md` (locked rules);
- the intake notes in `0_Spine/_drafts/*-Notes.md`.

If a section has nothing in it, write "none". Do not pad.

```markdown
# G<n> <name> checklist (<date>)
Review: <event and date from the Frame block> · Step now: <step> · Brief v<x.y>

## 1. Outputs
| Output (from the gate criteria) | Status | Where |
|---|---|---|
| <criterion> | present / missing / partial | <file or D-n> |

## 2. Scripting mirror
| Stream | Sessions | Visible in deck/storyboard? | Flag |
|---|---|---|---|
| <stream> | <n> | yes: <sheet> / no | — / FLAG / learning |

## 3. Locked rules re-tested
| Rule (drivers file) | Still true of the current parti? | Note |
|---|---|---|
| <rule> | yes / strained / broken | <one line> |

## 4. Open reviewer asks
| R-n | Ask (short) | From (role) | Raised | Age (days) | Answered by |
|---|---|---|---|---|---|

Open questions in `03_Open-Questions.md` raised before the last gate: <n>. Each one: resolved (D-n), parked (reason) or carried (why).

## 5. Critic's challenge
Locked decision challenged: D-<n> <title>
Challenge: <2-3 lines, from the Critic seat, roster skill>
The user's answer: <leave blank; fill after the user responds>

## Warnings
- <each missing output or flag, one line>
```

Section 5 is mandatory at every gate: the Critic picks one locked decision and attacks it. Rotate. Prefer decisions that carry the most downstream work or that have a `from: name` line.

## Gate criteria summary

Detail lives in the step references; this table is the index.

| Gate | Typical review | Criteria (short) | Detail in |
|---|---|---|---|
| G1 Feasibility | First crit; client feasibility | Brief version frozen for test fits; program-first block test fits on the top 1-2 sites, labelled with the brief version; site chosen and logged; boundary logged (what's in and out); constraint set dated | site.md, frame-and-brief.md |
| G2 Concept | Concept crit; client SD presentation | One-sentence concept; parti status (diagram or "emerging from the plan"); baseline layout; drivers locked; name test run on every `from: name` decision; experience notes v1 in the storyboard; review intake; prediction file if a jury is coming | concept.md, drivers.md |
| G3 Scheme | Midterm; SD sign-off | Comment → move table; matrix of modes if critics pull opposite ways (never average); parked options packaged "explored and set aside"; an earns-its-place declaration for every system to roll out; scripting mirror reviewed; experience notes updated | schematic.md |
| G4 Design freeze | None (date-driven) | Freeze date from the Frame block (default: 6 days before final issuance); model version noted; list of renders, prompts and sheets that depend on it | resolution.md |
| G5 Final / delivery | Final review; issue | Intake logged; predictions scored, pre-empted lines first | story-production.md, claims.md |

Warning before G2: DD-level modelling, families or roll-out scripts trigger an earns-its-place declaration prompt. The user may proceed; note it in HANDOFF.

## Earns-its-place declaration (S5)

Take one **before** rolling a system out, tying systems together, or building a family set. It is a decision-log entry. It never blocks: the user can override, and the override is the record.

```markdown
### D-<n> · <date> · Earns its place: <system>
why: <one line>
status: declared
- Concept sentence that carries it: "<quote the G2 sentence>" — how: <one line>
- Where it is experienced: <stations / views / rooms from the storyboard>
- Special places named: <the 1-3 places where it does the most work>
- Proven at one place: yes (<study, date>) / no
- Reviewed on the part: <R-n or review> / override: "<the user's words>"
- Scripting depth now: prototype / proven at one place / rolled out
```

If a line is blank, say which one, and ask whether to prove it at one place first (loop L-Part). Claude suggests depth (prototype → proven at one place → rolled out); the user decides.

## Scripting mirror (S3)

Purpose: show where scripting time went versus what the audience will see. It is a mirror, not a budget cop.

How to compute, at each gate:
1. Read every HANDOFF entry since the project start (current file plus `handoff/*.md`). Collect stream tags: `[stream: x]` and `[stream: x, learning]`.
2. Count sessions per stream. One session counts once per stream even if tagged twice.
3. For each stream, check the storyboard and deck: does an output of this stream appear on a sheet, slide or storyboard frame? Name it if yes.
4. **Flag** a stream with **3 or more sessions** that is **not visible** in the deck or storyboard, unless tagged `learning`.
5. Put the table in section 2 of the checklist. Flags also go under Warnings.

A flag asks one question: "show it, park it, or keep going?" The user picks. Log the answer in HANDOFF.

## Named loops

Going back is normal. Name the loop in the HANDOFF entry and run its sweep before resuming.

| Loop | Trigger | Returns to | Required sweep |
|---|---|---|---|
| L-Reframe | A reviewer or client changes who the client is | Step 1 | Bump brief version; grep for stale phrases from the old framing; re-label test fits with the new brief version |
| L-Site | Layout crosses the boundary, or can't be argued from the site | Step 2 / G1 | Write a new dated constraint set; old options keep their old set |
| L-Concept | Concept doesn't read; a new big move appears after G2 | Step 3 | Re-run the name test on `from: name` decisions; rename sweep by grep if a concept word changes |
| L-Scheme | Space planning breaks the massing | Step 4 | Area reconciliation against the brief version; re-check standing rules |
| L-Part | A part fails "where is it experienced?" or a review | Step 4 (prove at one place) | Package the old part as backup: "explored and set aside" |
| L-Freeze | Any change after G4 | Step 5 | List the renders, prompts and sheets the change makes stale (by hand) |

After a loop, add a Current Design version for any slot the loop changed, with its `why` (see study-conventions.md).
