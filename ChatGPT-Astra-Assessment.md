# ChatGPT Astra Assessment

Design Helper V2 · 23 December 2026 · Architectural workflow review

This review compares the [active skill](./_skill-source/SKILL.md), its references, the Python tools and the [development handoff](./HANDOFF.md). Much of the root README describes the archived V1 interface. This is a source review. Test counts below come from the project record.

## 1. What it is

A personal design environment combining a design methodology, an AI collaborator, a persistent project journal, computational assistance and a studio critic. The architect decides. Its ambition is to keep early discoveries alive through months of changing constraints.

## 2. How it works

The brief, people and site suggest drivers. Drivers inform a parti. Studies expose alternatives, critique tests them and the architect chooses what to develop. New evidence can change the original question. A decision should leave enough of a trail that someone returning later can explain what was at stake and what might justify reopening it.

## 3. Design process

| Step | Central question | Review |
|---|---|---|
| Frame | What will success mean here? | |
| Brief and client | Whose needs count? | |
| Context | What does this place make possible? | G1 Feasibility |
| Concept and parti | What idea organizes the building? | G2 Concept |
| Schematic | How does it become space? | G3 Scheme |
| Resolution | How does it work and how is it built? | G4 Freeze |
| Story and production | How will others understand it? | G5 Final |
| Close-out | What should carry forward? | |

[Gates](./_skill-source/references/gates.md) warn and document outstanding risks. The designer can proceed or loop back.

## 4. Project memory

The Spine holds brief, drivers, decisions, open questions, client profile and close-out. A separate handoff restores the current task. This arrangement can preserve a window's original purpose while its assembly changes months later. Stale records can also give a false sense of continuity.

## 5. Drivers and architectural reasoning

[Drivers](./_skill-source/references/drivers.md) distinguish optional philosophy, three to five testable project forces, definitions and standing rules. Consider an illustrative dormitory. A commitment to contact with nature suggests a forest view from bed. Projecting side walls could frame it. Test the view from a reclining position and ask what is lost at the edges. When cost pressure removes a fin, compare other ways of preserving that experience. A favoured detail is only one possible answer.

## 6. AI participation

Guide, capture, generate and critique are distinct responsibilities. Collaborator, Client, Critic, Archive and Presentation Coach offer different perspectives. One model adopting five roles still shares assumptions. A simulated client response must remain a hypothesis until checked with people.

## 7. Precedent research

Research recurs at the point of need across typology, concept, organization, structure, façade, material, light and representation. Search the personal vault and external sources, verify the example, extract a transferable move, then record where it failed or succeeded. Repeated criticism can develop a body of architectural judgement.

## 8. Computation and verification

[Claims](./_skill-source/references/claims.md) about area, clearance, fit, visibility or compliance require appropriate measurements, model views or governing references. For [Revit](./_skill-source/references/revit-route.md), generators can supply data and checks, the architect runs Dynamo and reports results. A clear sightline establishes visibility. Whether the view feels generous remains open.

## 9. Working interface

Conversation directs the work. Markdown stores reasoning, Python generates outputs and YAML records drawing history. [Current Design](./tools/current.py) presents selected versions. The [project page](./tools/project.py) gathers quick view, phases, decisions, questions and drivers with the brief. Explicit promotion keeps experiments separate from the accepted proposal.

## 10. Implementation maturity

V2 has templates, packaged skills, drawing history, dashboards and production utilities. Critique depends on following instructions. Computational studies often need project-specific code. The handoff reports 27 passing tests, some source changes awaiting repackaging, untested practice and competition modes, and a further full studio trial pending. Dashboard tests cannot establish design quality.

## 11. Strengths and risks

The strongest features are continuity of intent, explicit reasoning, geometric checks, divergent exploration followed by selection, and cumulative learning.

| Risk | Design response worth testing |
|---|---|
| Premature rationalization | Allow a sketch to precede its explanation. |
| Confirmation bias | Make the strongest case against the favourite. |
| False precision | Keep measurements and felt judgements distinct. |
| Administration | Capture only what changes a decision or future test. |
| Scripting distraction | Prove one instance before automating repetition. |
| Early commitment | Identify evidence that would reopen the parti. |

## 12. The next frontier

A room can meet every requirement and still feel ordinary. V3 should cultivate the architect's ability to notice, imagine, judge and revise. Ask the architect to read a space before hearing the AI's opinion. Compare two lived experiences in the same drawing conditions. Let a detail challenge the concept and let the concept change the detail. Return after production to see whether the original quality survived.

The strongest sign of progress would be an architect independently noticing something in a new project that previously took a critic to reveal.
