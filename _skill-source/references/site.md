# Site (two passes)

Purpose: choose the site and prove the program fits (pass 1, Step 2 → G1), then make the site argue the building's position (pass 2, Step 4).
When to load: Step 2; Gate G1; site pass 2 inside Step 4 (schematic.md); L-Site.

## Pass 1: selection (Step 2)

Inputs: brief version, client motives, philosophy and working drivers. Runs in parallel with the PW0 typology sweep (precedent-method.md).
Voices: Critic with the technical checklist (flood, utilities, hazards, access); Archive (roster skill).
Skip the search if the site is given (practice, competition: modes.md). Still run the facts battery.

### 1. Principles table above the criteria

Before any scoring, write a short table of what the site must do, in plain words, each traced to a motive or working driver. The criteria sit under it.

| Principle | From | Criterion that tests it |
|---|---|---|
| Kids arrive without a car | client motive M2 | transit and walk reach from the communities served |

Ask the user which motives need weight. A motive that doesn't separate the candidates doesn't earn a column.

### 2. Scorecard with the full matrix

- Show every candidate against every criterion. No narrated shortlist; cuts must be visible.
- Score 1-5 per criterion, equal weight unless the user says otherwise, plus a total and a tie-break on the brief's high-weight criteria. One-line reason per score on the site sheet. Note any double counting (reach and transit often overlap).
- Mark cells resting on impression, not fact: `[proxy, unverified]`.
- Use route values, not straight lines, for travel: drive or walk time to the program's key destinations. (Alpha test: straight-line distance hid a 30-minute gap.) Label free-flow router times "off-peak".
- Look at the imagery before finalising scores. It changes scores (a large parcel that is a thin strip; a dull lot that borders forest).
- Stage 2 (parcels): add envelope utilisation = brief area ÷ buildable area after setbacks, height and FAR. A parcel that can't fit the program loses here.
- Log every cut with its reason. Cut sites are listed for `Library/Parked-Ideas.md` at close-out.
- Studio default for multi-site slides: words and rounded values, not weights. Exact numbers only for the single chosen site.

Map clips: each candidate is a dot plus a 400 m (five-minute walk) ring until the user picks an actual lot. Never outline an existing school, mall or club parcel as "the site"; projects are new builds on open ground, parking or a cleared lot unless the brief says otherwise. Use imagery sources whose terms allow it, with the credit on the sheet; link out to an online map rather than screenshotting one that forbids it.

### 3. Site facts battery

Every fact has a source and a design implication. A fact without an implication hasn't been read; an implication without a fact is speculation. "No data available" is an acceptable answer; a skipped row is not.

| Row | Content |
|---|---|
| Zoning and setbacks | Use, setbacks, height, FAR, parking. **Each number sourced** (bylaw section, map, survey) or written `[placeholder]` until it is. Placeholders are listed at G1 |
| Envelope | Max footprint after setbacks, max height, max GFA. Compare with the brief area at once; a misfit goes straight to open questions |
| Topography | Spot elevations, slope direction and grade. Public elevation data is concept-grade only |
| Views | Each direction, from grade and a plausible upper level; earned (there now) vs speculative (needs height or clearing) |
| Landscape | Vegetation, landform, water, ecological edges; what the site can borrow |
| Sun | Computed sun path at both solstices and equinox; shadows from neighbours and landform. Check the latitude regime: temperate (low winter sun is the case) vs near-equatorial (low east-west sun morning and evening is the case). One sun-section through the critical obstruction |
| Wind | Prevailing directions by season from the nearest climate station; local channelling; winter wind against outdoor rooms |
| Noise | Every source within earshot: roads, rail, flight paths, industry, fields, mechanical; distance, direction, wind carry |
| Access and servicing | Vehicle, service, emergency, transit stops and frequency, utilities, easements |
| Flood and ground | Flood maps, drainage, known ground issues |
| Context rings | Adjacent ring (what every edge touches, verified close up, never from a distant satellite view) and a 1-2 km ring of amenities and nuisances |
| User-specific hazards | Hazards for *these* users, which a generic list misses (for children: open water, fast roads, unsupervised edges; for older users: slope, ice, long walks). Some items sign both ways (a wetland is habitat and mosquitoes); resolve the sign against the client |

### 4. Walk the site before concept

Before Step 3 starts, the user walks the site if at all possible. Claude prepares a walk sheet (what to look for, where to stand, photos to take), then turns the user's notes and photos into a site walk board: what the walk changed, with a photo per learning. Concept starts from the walk, not from the map. If no walk is possible, note it in HANDOFF.

Current Design: optional shortlist map into the Site plan slot.

## Gate G1: Feasibility

Claude fills the checklist (gates.md). Criteria:
- **Brief version frozen** for the test fits.
- **Program-first block test fits** on the top 1-2 sites: room squares at true area (from the frozen brief) arranged on the site within the envelope. Label each with the brief version. Program first, envelope second; don't start from a box.
- **Site chosen and logged** as a decision entry, with the runner-up and why it lost.
- **Boundary logged** as a decision entry: what is in and what is out (a road, a slope, a neighbour's trees), with a boundary sketch.
- **Constraint set dated:** the facts, setbacks and placeholders the test fits used, with a date. Every later option keeps the constraint set it was drawn against.

Reviewer: instructor crit, or the client (practice: G1 adds zoning envelope and a cost check).
Current Design: Site plan ← chosen site + boundary (retires the shortlist map). Floor plan ← block test fit, captioned with the brief version.

## Pass 2: the site argues the position (inside Step 4)

Inputs: G2 concept, baseline layout, pass 1 facts. Runs inside the schematic loop (schematic.md).

- **Layer series.** A short series of site layers, each arguing one part of the position (sun, wind, noise, views, approach, landscape edge). Style: black-and-white base, one colour per layer. Each layer ends in one sentence: "so the building sits / opens / turns …".
- **No building on analysis sheets.** Layer sheets show the site only. The building first appears on the position plan, where the reader can see it answer the layers.
- **Flows and arrival plan.** One site plan with the building's position, every flow (pedestrian, cycle, vehicle, service, emergency) and the arrival sequence: the approach, the first view of the building, the door. It pairs with the arrival check in schematic.md.
- **Moves table.** Each site move → the fact or driver it answers → one line of reasoning. Offer 2-3 positions before settling if the layout allows more than one.
- **Small building option:** show all concept options on one site plan so they can be compared at the same scale.

Current Design: Site plan ← position and flows plan.

## L-Site loop

| Trigger | Returns to | Required sweep |
|---|---|---|
| The layout crosses the boundary, or it can't be argued from the site | Step 2 / G1 | New dated constraint set; old options keep theirs |

Sweep:
1. Log a decision entry: what crossed or failed, and why (`from: site` or `from: reviewer`).
2. Write a new dated constraint set (moved boundary, new facts, resolved placeholders).
3. Old options keep the constraint set they were drawn against; don't silently redraw them.
4. Re-run the block test fit if the envelope or brief area moved. Re-log the boundary.
5. Set the stale badge on any Current Design slot that no longer matches.

If the user moves on without the sweep, proceed and note it in HANDOFF.
