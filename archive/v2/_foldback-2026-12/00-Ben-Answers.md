# Ben's answers during the fold-back review (2026-12-17)

These are binding inputs for the synthesis (agent 5). They override any agent recommendation that conflicts.

1. **Audience:** Ben first, colleagues at the practice later.
2. **Where the work really happened:** terminal chat with Claude, rendered HTML pages in the browser, Revit / Rhino / Blender, paper / sketching / Miro. (The `_UI` website was almost never used: "never felt friendly enough or easy to use - mostly just became a record of information.")
3. **Next project types:** RAIC studio projects, real practice projects, competitions / side projects, any architecture project.
4. **Plan output:** an HTML plan + a decision list for Ben (ranked changes, phase-by-phase redesign, keep/kill/add table, open decisions).
5. **Scripting time (answer to A1's open question):** keep it. "Some scripting time is definitely worth keeping, because on every new design there will be something new to be scripted." So the tool should budget and channel scripting, not suppress it. One approach is a gate that the concept carries the system before it is scaled (A1/A2 "earns its place"). Another is to promote reusable scripts into tool modules (A3).
7. **Checkpoints:** Ben agrees with A2's gated order (feasibility, concept, scheme, design freeze).
8. **Precedent research in several windows, not one phase.** First comes a typology sweep at the start (e.g. youth centres generally). As the project moves through phases, there are further targeted precedent windows: concept/parti, space planning, elevations/façade, materiality, structure, lighting, presentation, and so on. On RAIC400 these happened anyway, without a home in the tool. Each window should tie its findings to the design moves they inform (see the precedent → move trace, R71).
9. **What the UI was missing: a "Current Design" view.** Ben needs one easily reached page that shows where the design sits now. It holds only the latest site plan, floor plan(s), parti/concept diagram, and similar key current drawings, so he can glance at the latest state. It must be stripped of all extra and overkill information: a quick view, not a record or a form. This is a core requirement for whatever replaces `_UI` (compare A3's generated read-only "Project Home"). Each phase should name which artefact it promotes to this view when superseded work is replaced.
10. **History flip on the Current Design view.** Each drawing slot (site plan, floor plan, parti, etc.) shows the latest version by default. An arrow or similar control flips back through earlier versions, in order, so Ben can see how that drawing changed over time. Superseded versions are therefore kept, dated and ordered per slot (retired from the default view, not deleted). The default view stays clean.
## Decisions on Fold-Back-Plan Rev B (2026-12-17)
- **D1 Alpha 2:** a **library** studio project, starting March or September 2027 (not yet fixed). Ben may also use the tool on some real practice projects (undecided). The rebuild should be ready well before March 2027 and should not assume studio-only use.
- **D2 Rebuild budget:** about 10 sessions; stop at the budget. Agreed.
- **D3 Public repo:** start a fresh repo rather than scrub the history. Agreed.
- **D4 Installed skill:** versioned upload with a version-line check. Agreed.
- **D5 Name rule:** a `from: name` line on decisions, plus one test question at G2. Agreed.
- **D6 Current Design:** 4 default slots. Agreed.
- **D7 Design freeze:** **6 days before final issuance** (not 10), warning only.
- **D8 Script streams:** flag after 3 sessions that don't show in the deck, unless tagged as learning. Agreed.

6. **Redesign appetite:** ground-up if necessary; "not afraid to throw anything away or add anything new."
