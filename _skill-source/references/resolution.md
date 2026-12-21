# Step 5: Resolution (DD), and Gate G4: Design freeze

Purpose: roll out only what earned its place, and make the scheme buildable-looking and lived-in, up to the design freeze.

When to load: on entering Step 5 (after G3), when the user asks about palette, finishes, lighting, elevations or rolling out a system, and on any change after the freeze date (L-Freeze).

Inputs: G3 outputs (comment → move table, earns-its-place declarations, parked backup package), the frozen-for-now baseline, the model report, the material concept sentence.

## Rules for this step

- Iterate freely. Nothing blocks: skipped outputs are logged in HANDOFF; the user's say-so proceeds.
- **Roll out only what earned its place.** A system without an earns-its-place declaration (gates.md) gets a warning before roll-out, not a refusal. If the user overrides, log the override as a decision entry.
- Effort is not evidence. A system with many sessions behind it still answers "does the concept carry this?".
- Claims come from geometry (claims.md). Plans from a model export respect the cut plane and are diffed against the user's own print before sharing.
- Scripting depth follows S4: prototype → proven at one place (key tests) → rolled out (full suite, mutants). Claude suggests; the user decides.

## Precedent windows

| Window | Question |
|---|---|
| PW3 Structure (detail) | How do these systems meet walls, roofs and openings? |
| PW4 Envelope/facade/elevation | Openings, rhythm, glazing line, roof edge |
| PW5 Materiality (palette) | Palette split by element, from the material concept sentence |
| PW6 Lighting/night read | What lights the signature material after dark, at what offset and angle |

Each reference leaves `from: <precedent> — <rule> → <move>` in the decision it informs (precedent-method.md).

## Outputs

### 1. Proven parts rolled out
- Start from the one proven bay (Step 4). Extend to the named special places first; keep everything else simple.
- "Extend an existing system" is the default for a new site element only if that system passed its earns-its-place declaration.
- Generators keep the S7 contract: stated objective, compass headings, symmetry flag, fit check against the closed massing and walls, preview before hand-over. Directional elements shown both ways.

### 2. Structure on the real plans
- Place structure on the live walls and roofs (model report or model), then run an architect's check: columns inside walls and rotated to them, nothing in door openings, walking bands clear, head height on routes, expressed vs hidden tagged.
- Measure geometry conventions (wall centres, justification, roof slope direction) from the model; never assume them.
- Framing rules (the user's standing rules from the first alpha project):
  - Frame the superstructure only. No door or window headers and no posts beside doors; headers are concealed in the wall.
  - A column rises to the roof underside and beams frame into its side. Never a beam half bearing on a column top.
  - Fewer posts: share columns between members and cantilever a little before adding a post. Only members that carry a beam show; no faux columns or fins. Extra edge support goes in hidden members (e.g. upstand edge beams).
  - On glazed or gable roofs, put a frame on each solid-to-glazed seam, then space frames evenly within each segment (fewer under glazing).
  - Show structural options (two beams, a tie, a truss) as pictures: a section plus a small axo of each, not only a written comparison.
- On plans, glazing reads differently from wall (thin or dashed line, with a legend), the same as on elevations.
- Practice mode: the structural consultant is binding; this pass is design-side only.

### 3. Palette and finishes
- Start from the material concept sentence (Step 4) and the sampled site palette, not a swatch board.
- Organise by system (envelope, structure, interior), each material with its driver or `from:` line, cost tier, and performance/carbon notes. Mark taste choices as taste.
- Test it: if VE cuts 10%, what goes first, and does the concept sentence survive? A palette that collapses under its cheapest material was a shopping list.
- Coherence: does the material logic reinforce the parti (e.g. heavy where it meets the ground) or fight it? A loop back to Step 4 on paper is normal.
- Kit-of-parts sheet only after an earns-its-place declaration for the kit.
- Promote chosen materials to the Library only at close-out.

### 4. Night read, with a lighting test bay first
- Question: what lights the signature material after dark, from where, at what angle?
- Build and **render one test bay** before scripting or placing the set. A passing mock test is not a render check.
- Fixture set: a small matched family (around 5 types), not per room. For a uniform brief, a fixed grid with a lux read-out beats lumen-method counts.
- Light families: geometry may flex, the light may not. Put flexing distances outside the light (offset from host, a cable parameter) or split families. Name the host face in placement instructions.
- Write a placement plan (fixture set, grid rule, build order) and render it as HTML for review before any script.
- Host-app unknowns follow S6 (revit-route.md): one change per round, ask for one in-app screenshot before coding a fix, quarantine unverified behaviour in its own family, mark "NOT YET RUN".

### 5. Elevations from sheet export
Do not redraw elevations by hand from the model, and do not edit the model for them.
1. The user exports the elevation sheet three ways: DXF (crisp lines), Realistic raster (look), and Consistent Colors raster (exact material map).
2. Align all three through the sheet viewports.
3. Take materials from the Consistent Colors export (flat colour per material). Do not classify materials from the Realistic render: glass shows what is behind it. Separate same-colour materials (e.g. paving vs concrete) by shape.
4. Overlay-check any extracted geometry (block bounding boxes, fills) against the raster before trusting it.
5. Draw glazing so it reads differently from wall (thin or dashed line, with a legend).

### 6. Day-in-the-life walkthrough
- Stations through a day (and a season if relevant): what you see, what you feel, time of day. Built from the storyboard's experience notes, not invented at the end.
- Re-run the arrival check (first view from each door) on the DD plans.
- Each station names the model view that shows it; that list becomes the vignette list in Step 6.

### 7. "Does the concept carry this?"
For every system added since G2 (structure, screens, site elements, lighting tied to a system): write the concept sentence or driver that carries it, where it is experienced, and its origin (`from:` site, client, precedent, reviewer, name). A system that only exists because of the name, or reads as tacked on, goes to L-Part or the "explored and set aside" backup.

Voices: Critic (technical checklist: egress, fire access, accessibility, hazards, vehicle clearance; honesty pass), Client, Collaborator on request. Small elements (canopies, gates, ramps) are designed on the real levels and grades with a clear-height, turning and ramp-slope check.

## Gate G4: Design freeze

- **Freeze date** comes from the Frame block. Default: **6 days before final issuance**. It is a warning, never a lock.
- At the freeze, Claude writes in HANDOFF:
  - the model version (file name + date, or model report date);
  - the downstream outputs that depend on it: renders, vignette prompts, film clips, sheets, elevations.
- Claude fills the gate checklist page (gates.md): outputs present or missing, scripting mirror, locked rules re-tested, open reviewer asks with age, one locked decision challenged.

**After G4 (loop L-Freeze).** Changes are allowed. For each change Claude:
1. logs it in HANDOFF (what changed, why, decision ID);
2. lists by hand which renders, prompts and sheets it makes stale;
3. adds those items to the Step 6 re-render list.

The freeze exception lives in HANDOFF, not on the Current Design page.

## Current Design promotions

Promote only on the user's yes at session end (study-conventions.md).

| Slot | Promote | Retires |
|---|---|---|
| Floor plan(s) | DD plans | Schematic plans |
| Section | DD section | Schematic section |
| Elevation (only if added) | Elevation from sheet export | — |
| Materials (only if added) | Palette / board image | — |
| Key view (only if added) | Night read | — |

Promotion continues as normal after G4; set the stale badge when a logged change alters what a slot shows.
