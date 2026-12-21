# Claims come from geometry

Purpose: no area, height, fit, code or visibility claim reaches the user, a page or a sheet unless a computed check or a model view sits next to it.

When to load: before stating any number or spatial claim about the design (any step); when writing a generator, agent brief or review page; when a claim is challenged.

## The rule

Every claim of these kinds carries its evidence beside it, in the same message, page or sheet:

| Claim kind | Evidence required |
|---|---|
| Area (room, heated, covered, roof, GFA, coverage) | Computed from the geometry (shapely, model report, schedule), with the source named |
| Height / clearance (clear height, head height, ridge, leg) | Measured on the built geometry, not the script's intent or a curve remembered |
| Fit (rooms in a mass, structure in a footprint, skirt past a wall) | A fit check against the closed massing **and** the walls, with the overspill stated as a number |
| Code / standard (egress, slope, bird-safe glazing, accessibility) | The governing number quoted ("markers ≤ 50 mm apart") and the design's measured value beside it |
| Visibility ("hidden from", "first view is", "seen from") | An eye-level model view or a computed sightline |
| Form (roof shape, lean, slope direction, symmetry) | Read back from the model file or report, not assumed |

If the evidence does not exist yet, say so plainly: write `[unchecked]` and either compute it now or log an OQ. A placeholder is honest; a confident estimate is not. Site facts without a source stay `[placeholder]` (site.md).

## How to check

1. **Compute, don't recall.** Never quote a clear height, area or fit from memory or from an earlier message. Re-measure on the current geometry.
2. **Read back the built file.** After a script builds geometry (3dm, Revit family, DXF), measure the output, not the input parameters.
3. **Respect the cut plane.** A plan from a model export filters walls by level and cut height. Diff it against the user's own print before sharing.
4. **Read walls, not only masses.** Enclosing walls carry corridors and openings the mass boxes hide.
5. **State assumptions on page 1.** Any agent or generator that must assume something (roof form, slope direction, wall justification) states it first, not in notes.
6. **Check the check.** A check script can be wrong too: tessellate curves before measuring outlines; expect host-app clipping; overlay-check extracted geometry against a raster before trusting it.

## "Argued" vs "solver" labels

Every placement or layout move shown to the user carries one label:

- **argued**: placed by a design reason (driver, rule, site, client, precedent); the reason is written beside it.
- **solver**: placed by a search or optimiser; the objective it ranked by is written beside it.

Never present a solver placement as if it were argued. A solver ranking by one metric can quietly undo the user's design ask: state the objective out loud and check it against the ask before showing results. Report counter-intuitive results as plainly as wins.

## Incident classes this rule prevents

From the first alpha project (eight incidents, each caught by the user, not the tool):

| Class | What went wrong |
|---|---|
| Visibility overstated | "Hidden from the drop-off" claimed without an eye-level view |
| Number from memory | Clear heights and area fits quoted from memory of a curve; wrong twice |
| Intent reported as result | Element leans reported from the calculation while the built geometry was plumb |
| Code claim unchecked | A standard cited as satisfied while the governing spacing was missed by more than an order of magnitude |
| Form assumed | Shed roofs drawn where the user's model had gables (report carried flat outlines only) |
| Cut plane ignored | Upper-level walls drawn through ground-floor rooms in a plan from an export |
| Solver shown as argued | Optimiser placements presented as design reasoning |
| Drift off the closed massing | Kit/structure studies drawn freely, ending up a different shape from the agreed masses |

## Where it applies

- Every step's outputs and every gate checklist (gates.md).
- Generator contract S7 (study-conventions.md, revit-route.md): fit check, preview before hand-over, argued/solver labels.
- Story sheets (story-production.md): every number on a sheet has its check or view.
- Critic honesty pass (roster skill): the Critic may ask for the evidence behind any claim.

A fuller model-report contract (rooms, roof faces and slopes, openings, levels and cut height, site furniture, toposolid) and a report diff are deferred until a project does Revit round-trips again. Until then, read what the current report carries and state its gaps.
