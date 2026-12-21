# Precedent method

Purpose: use precedents as a method in several windows across the project, each tied to the design moves it informs, not as one phase.
When to load: entering any step (to open its window); a reviewer names a reference; the user asks for references, a typology sweep, or a deep search.

## Windows

A window opens in two ways:
- On entering a step, Claude asks one question: "Any references for this move?" Ask once; if the user says no, move on.
- A reviewer names a reference. Log it as `unconfirmed` until the user confirms the match (which building, which part).

| Window | Opens in | Typical question |
|---|---|---|
| PW0 Typology sweep | Step 2 | How do buildings of this type organise program, users, site? |
| PW1 Concept/parti | Step 3 | Which moves carry this idea elsewhere, and what is our own? |
| PW2 Organisation/space | Step 4 | Adjacency, route, courts, cluster patterns |
| PW3 Structure/tectonics | Step 4 (choice), 5 (detail) | Systems that look right at this scale; expressed vs hidden |
| PW4 Envelope/facade/elevation | Step 5 | Openings, rhythm, glazing line, roof edge |
| PW5 Materiality | Step 4 (concept sentence), 5 (palette) | What do the studies agree on; split by element |
| PW6 Lighting/night read | Step 5 | What lights the signature material after dark |
| PW7 Presentation/film/mood | Steps 3 (shot list), 6 | Story structure, mood references, film language |
| PWx Cross-domain experience | Any, on request | Theme parks, trails, gardens: how is the experience staged? |

Mode adapters (modes.md): studio uses the academic board template; practice follows client-confidential naming rules; competition runs a PW0 + PW1 deep search and a heavy PW7.

## A window, step by step

1. **One question.** Write the window's question for this project in one line ("how do small branch libraries put the reading room on the route?").
2. **2-6 references.** More is a deep search (below), not a window.
3. **Verify before citing** (rules below).
4. **Write the trace.** Each reference leaves one line in the decision entry it informs:
   `from: <precedent> — <rule> → <move>`
   Example: `from: <building, architect, year> — reading room glazed onto the main stair → reading room wall on the arrival route is glass`.
   This line is the precedent → move trace. Step 6 prints it on the decision sheets (story-production.md).
5. **Optional extras,** only if the user wants them: a rules-and-forces card per reference (the rules it follows, the forces it answers, what to steal, what to avoid, a derivative-risk line: how close our move sits to the original), and a short "where they agree, where they fork" synthesis.

A reference that informs no move leaves no line. Don't keep a scrapbook.

### PW0 typology sweep (Step 2)

Runs in parallel with site pass 1. Output: a PW0 board with 3-6 lessons, each scored against the working drivers (supports / neutral / conflicts). Lessons feed Step 3 and G1. If the shortlist changes between versions, note what changed and why on the board.

### PWx cross-domain claims

Claims about theme parks, trails, rides, games or gardens often rest on fan sites. Tag every claim:
- `VERIFIED`: from an official or primary source you fetched;
- `FAN-SOURCE`: from a fan site, wiki or forum;
- `UNVERIFIED`: from memory or a snippet.
Never present a FAN-SOURCE or UNVERIFIED claim as fact on a board.

## Verification rules (every window)

- **Fetch before cite.** Every link shown to the user is fetched first. It resolves; facts come from the page, not the search snippet; images are viewable. Broken or paywalled: find a substitute before presenting.
- **Open every drawing.** Before saying a precedent's plan or section "shows" something, open the image and look. A subagent's "drawings verified" is a lead, not a result; Claude opens the images before ranking or citing. (Alpha test: a reference ranked on an agent's word did not show the claimed move.)
- **Credits at intake.** When an image is saved, record its credit and source URL in the same step (a `credits` line or file beside the image). An uncredited image doesn't go on a board.
- **Copyright.** Keep copyrighted images local unless licensed; project folders are private. Boards for others get credited images only.
- **Memory is a candidate list, not a search.** Items recalled from memory are tagged `unverified` and never shown raw.
- **Kit and structure claims** ("this is how X is built") need a source like any other claim (claims.md).

## Precedent library

The user's own precedent collection lives in their notes vault (an Obsidian vault in the original setup), not in the tool's `Library/`.
- Path: `vaultPath` in `config.local.json` at the tool root (per machine); a project can override it with the `vault` field of its Frame block. If neither is set, ask once and offer to save it to `config.local.json`. Never guess a path by searching the filesystem. If the path doesn't resolve, say so plainly and continue with web search.
- Cheap read: open the vault's top precedent index note first, then the one typology sub-list it points to. Open a building note only when its title looks like a real candidate.
- Vault notes are unverified leads. They go through the same verification as web finds.
- Run the vault check alongside fresh search, never instead of it. A vault reflects what its owner already noticed; every window that goes beyond 2 references includes at least one find from outside the vault.
- Promotion back to the vault (verified references, lessons as their own note, tagged per the user's convention for Claude-made notes) happens at close-out, on the user's go-ahead.

## Optional deep search

Use for an unknown typology, a competition, or when the user asks. Kept from v1; not part of a normal window.

1. **Kickoff questions:** current inspirations and lineage, material ambitions, anti-precedents, existing collections, driver weighting. Each becomes a campaign or a scorecard column.
2. **Search plan first.** Draft `Search-Plan.md` in the study folder and get the user's sign-off before any query runs. Set a time box.
3. **Two layers.**
   - FIND: campaigns, one per rare, searchable term (feature, driver vocabulary, lineage, material) plus a typology awards sweep. Common words ("winter house") go in the score layer, not the query.
   - SCORE: a visible scorecard over the pooled long-list (all drivers, user vectors, anti-precedents). Assign each keeper a role: Anchor (3+ drivers, whole building), Lesson (1-2 drivers, one move), Evidence (technical proof only, never shown as a design precedent). Mark cells scored from assumption.
4. **Region rings.** 0 city → 1 region → 2 country → 3 same climate anywhere → 4 anywhere. Exhaust inner rings first. Ask who commissions, awards, publishes and regulates this type in this region; regional press, regional awards and heritage registers come before international aggregator sites.
5. **Awards ladder.** Regional design awards → national medals → a same-climate national prize → global prizes. Sweep by typology, never wholesale. These are search targets to fetch, never lists to recall. **Default ladder for Canadian projects:**
   | Rung | Sources |
   |---|---|
   | Regional | Prairie Design Awards; provincial association awards (AAA, AIBC, OAA Design Excellence, OAQ, MAA, SAA); city urban design awards |
   | National | RAIC Governor General's Medals in Architecture; Canadian Architect Awards of Excellence; Canadian Wood Council Wood Design Awards; RAIC awards |
   | Same-climate | Finlandia Prize for Architecture; Kasper Salin Prize (Sweden); Statens byggeskikkpris (Norway) |
   | Global | RIBA Stirling and International Prize, EU Mies Award, Aga Khan Award |

   Start the regional rung in the regional press (e.g. *Canadian Architect*). International flagships (Dezeen, Divisare, Archello, ArchDaily) are later-ring sources, not the starting point. For projects elsewhere, swap the first three rungs for the local equivalents.
6. **Open slot.** One reserved campaign that searches for the problem with all place words stripped out. Its keepers can only be Lessons (the move travels; the climate logic may not).
7. **Three passes.** Pass 0: memory dump, all `unverified`. Pass 1: web verification. Pass 2: discovery where memory is thin (inner rings, small firms, recent work). Campaigns can run as parallel subagents; they propose, Claude writes.
8. **"Drawings required" gate** (deep search only): a keeper without plans or sections caps at Evidence.
9. **Before presenting:** diversity audit (era, budget, climate spread; drivers with no support; vault vs fresh ratio), and **human leads** (people who hold unpublished knowledge, with what to ask them).
10. **Audit trail.** Log queries with ring and source type; keep `Library/Sources.md` current (live, dead, paywalled).

Deep search output still ends in `from:` lines in decision entries. The board is not the output; the moves are.
