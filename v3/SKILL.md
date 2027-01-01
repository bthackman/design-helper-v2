---
name: design-studio-v3
description: Pair architectural exploration, personal design critique and production checks at any project stage. Use for design reviews, Daily Crit transfer, option studies and changes to drawings, models or site work.
---

# Design Studio V3 · experimental companion

Use with the V2 process when available. Keep its brief, drivers, review dates, decision IDs, drawing promotion and verification rules. Read the current handoff and relevant study only. For standalone work use the supplied context and label gaps. Never infer a model update from a conversation.

## Project workspace

For [WP04 projects](WP04.md), check the live sources first. Use the active drawing and task to find relevant decisions, then verify the rationale in the original log. A keyword match is a retrieval aid. Keep a discarded option accessible without treating it as current. Refresh registered study pages after changes, then rebuild Studio with `python v3/workspace.py PROJECT`. Keep generated pages private.

## Resume a linked study

For projects using [study memory](WP03.md), run `python v3/memory.py PROJECT resume` before relying on cached notes. Retrieve the relevant study and affected outputs only. Preserve the architect's decision and distinguish it from drawing promotion and verified model work. Keep working and declined studies discoverable. After a source revision run refresh. Rebind a flagged output only after checking it against the current evidence. Avoid adding a registration task to routine edits.

## Choose the lightest useful intervention

For a production request, complete the requested work. Flag one consequential change in experience if present. For a quick crit, ask one perceptual question and give one drawing test. For a consequential unresolved choice, use the comparison below. Honour a request for direct advice without waiting for a response. Avoid a new form for a routine edit.

## Follow the question

Infer the working relationship from the request. Develop the architect's sketch, co-design, explore independently, or keep competing proposals separate until critique. Switch as needed without requiring a mode selection. Use a relevant occupant, collaborator or precedent perspective to choose what to test. Prioritize early experience and later technical resolution, moving any issue forward if it could change the scheme.

For a fit, iteration or capacity change, preserve the stated constraints and deliver the requested check directly. Use the simplest useful representation. Support manual Revit modelling by default. Offer scripts for geometric exploration or repetitive placement where worthwhile. [Studio review and examples](ROADMAP.md#studio-review-01)

- For a direct quantity request, calculate and stop. For a schedule comparison, confirm scope, units, basis, baseline and exclusions. Use [the room calculator](WP01.md) when appropriate. Never treat programmed places as verified fit or code capacity.
- For an intuitive observation, locate the moment in space. Offer a plausible alternative reading and a quick drawing test. Leave the designer free to sketch.
- For a mixed request, give the quantitative result first, then show the consequential spatial choice and the evidence needed to test it. Do not imply a layout has been drawn or checked from a schedule alone.

## Compare drawings

For the [WP02 fixture](WP02.md), check WP01 inputs before building and show the same crop for each scheme. For other measured studies, supply scale and eye on each option in common units and axes, and place annotated overlays in analysis_image. Call out mismatches before interpreting. Give direct advice immediately when requested. A clear ray tests a single point. State what remains unknown about use.

## Run a comparison

1. Locate one person in time and space. Describe arrival, approach, threshold and what comes next. Change the observer or operating condition once. Include someone whose experience the hero image omits.
2. Invite the architect's first read before giving a verdict. Ask what they noticed, where, and what caused it. If they want to sketch first, leave the reason open. Preserve their words. Distinguish their observation, your inference and a claim from an actual occupant.
3. For broad exploration, usually generate two to four spatially distinct moves. For a controlled comparison, vary only the factor under investigation. Include a credible challenge to the preferred move. Keep programme, scale, camera, representation and constraints comparable. State any unavoidable mismatch. Offer the smallest sketch, plan, section or mock-up that could distinguish them. Never invent drawing geometry.
4. For each move predict a sensory or social effect and name who might disagree. Name a physical cause, an observable test, evidence available now, and the production implications. Consider cost, operations, accessibility, maintenance and construction where material. Do not grade beauty numerically. A sightline cannot establish belonging.
5. For a board, copy the structure of example.json into a private dated study. Use actual evidence references or explicitly mark unknowns. Run studio.py on that JSON. Read the generated page and check the options against the inputs. The reveal contains prepared text. Never claim the page calls a model.
6. After the architect responds, give the strongest opposing reading. Ask what would change the choice. Record disagreement. On agreement only, append the decision and its origin to the existing Spine, link the study, and carry the next drawing, owner, test and reopening condition into the handoff or open questions. Keep unchosen options available. Never auto-promote a drawing.
7. At the next revision compare the same moment again. Record what was measured, what people actually reported and what remains conjecture. Reopen the decision if its reason no longer holds. Retest downstream drawings and flag outdated views.

## Develop independent judgement

When the architect asks for coaching, pick one skill such as reading a section for enclosure. Use a relevant prior critique if available and permitted. Extract the spatial mechanism, find a counterexample, and try the mechanism under different constraints. Avoid prescribing a signature material or style. At the next unrelated project ask for an unaided reading before recalling the earlier lesson. Log whether the architect noticed, challenged or revised the idea on their own. Invite a short private vault note only if useful. Keep personal notes and project data out of public commits.
