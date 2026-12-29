# A4: Personas, a redesign of the critic, client and collaborator voices

Reviewer A4 (persona-system lens) · 2026-12-17 · for the ground-up redesign of the Design Process Tool.
This report uses role labels only. It is based on: `_skill-source/design-collaborator-roster/SKILL.md`,
`_skill-source/references/collaborator-voices.md`, `Projects/RAIC400-Youth-Science-Centre/Reviewer-Persona.md`
(R1-R78), `0_Spine/04_Client-Profile.md`, `0_Spine/_drafts/2026-11-02_Midterm-Jury-Notes.md` and
`Tool-Learnings.md` (review-loop entries, midterm and final intake). I did not open `_private/`.

---

## 0. Summary

- **What worked:** the sourced comment record, with every trait tied to its R-numbers. Keeping reviewer disagreements visible instead of averaging them. Weighting by recurrence: pace was flagged at three reviews in a row and was the only prediction that hit at both the midterm and the final. The study-based "Choreographer" kept as a separate lens.
- **What didn't:**
  - Predictions came from the persona's memory of past comments, not from the current deck. They were written once (11-03) for a review six weeks later and never refreshed.
  - They covered only content questions.
  - Scoring counted hits per prediction but not how many of the real comments were caught. It also counted a question the deck had already answered as a miss, so the tool's biggest success at the final was booked as a failure.
  - Three of the five review events had no prediction written beforehand.
- **Proposed structure:** four layers.
  1. A public **archetype library**, one card per reviewer role.
  2. A **context profile**: academic studio, practice or competition.
  3. A **project calibration** folder: comment ledger, panel, predictions, disagreements.
  4. A **cross-project ledger** that promotes de-projectified questions with evidence counts.
- **Protocol changes:** a tagged intake, a weight formula that never averages a disagreement, and predictions written against the actual artifact with a quota per category, scored for both precision and recall, with "pre-empted" as an outcome.
- **New voice:** add a **Presentation Coach**. Delivery and narrative made up 6 of the 8 comments at the final.

---

## 1. Diagnosis of the current persona system

### 1.1 What exists

| Piece | Where | State |
|---|---|---|
| Standing roster | `design-collaborator-roster/SKILL.md`, `references/collaborator-voices.md` | Four voices (Design Collaborator, Client, Studio Critic, Archive). The brief to me said three; the files say four, and both files carry the same text twice. The Studio Critic is fixed at "~75% RAIC academic / ~25% DP planner / code". |
| Project critic | `Reviewer-Persona.md` | Comment record R1-R78; a profile per role; a disagreement list; predicted openers; the Choreographer background voice; sec. 3 general takeaways; sec. 4 prediction check. |
| Client | `0_Spine/04_Client-Profile.md` | Fictional organization: a 12-row matrix (mission, deciders vs. users, rhythm, culture, journeys, growth, brand, civic, non-negotiables, money, politics, logistics), a portrait, deciders-vs-users gaps and contradictions. Strong and reusable as a structure. |
| Intake | One notes file per review in `0_Spine/_drafts/` | Informal template: comments with R-numbers, Ben's disagreements, OQs raised, and "how this lines up" across same-day reviews (Tool-Learnings: "A review intake protocol", status open). |
| Fold-back | Tool-Learnings "A reviewer persona built from real comments…" | Status still "open (persona built; nothing in the roster yet)". Sec. 3 was never folded into the Studio Critic. |

### 1.2 What worked (keep these)

1. **A sourced brief, not a vibe.** Every trait cites its comments (for example, "Asks for the parti again and again (R5, R24)"). That makes the persona auditable and lets a trait be dropped when its support goes. Keep it as a hard rule: no trait without evidence.
2. **Keeping disagreement visible.**
   - The "Where they disagreed" list kept campus vs. consolidated as a real fork (R8/R20/R21 vs. R26 vs. R27/R35/R38). The jury's own answer (R28: a matrix, not a Frankenstein middle) then became the method.
   - On the lodge-dorm link, the persona showed reviewers converging *against the scheme* (R48, R50, R60: "now three voices"). That convergence is what got Ben's 11-12 rule replaced (Tool-Learnings 11-24).
3. **Weighting by recurrence works.**
   - Pace came up at the midterm (R31), the run-through (R75) and the final (R77). It was the only prediction that hit at both scored reviews.
   - The parti question (R5, R24) and arrival/flows (R46, R47, R51, R53) also recurred.
   - Recurrence across distinct reviewers is the most reliable signal in the record.
4. **Profiles by role, added after the first failure.** After the midterm miss, the persona added a jury profile (experience, cost, commitment, delivery) next to the instructor's process focus. That was the right correction, but it was made by hand after the fact. The archetype library below makes that profile exist from day 1.
5. **A research-derived lens kept apart from scoring.** The Choreographer is labelled study-based, is never scored, and is called only for route, arrival, exposure or play. This pattern generalizes into "specialist lenses".
6. **Promotion to general was staged.** Sec. 3 rewrote comments as questions the critic asks, grouped by habit. It is about 90% of the way to a reusable question bank (distilled in §3 below).
7. **Role labels plus a private key** kept a public repo clean across 78 comments and about 15 people.

### 1.3 What didn't work (evidence)

**The scoring record as logged (sec. 4):**

| Review | Prediction written beforehand? | Recorded score | Real comments | Concern clusters anticipated (my recount) |
|---|---|---|---|---|
| Midterm 11-02 (6 practitioners) | Yes (8 openers, written for it) | 2 hit + 1 partial of 8 | R25-R38 (14) | ~3 of 11 clusters (commit/matrix, pace, framed views) |
| Class 11-16 (instructor) | No; checked afterwards against the final list | 0 + 1 partial | R39-R45 | 1 of 5 (forest does the work) |
| Practice + class 11-23 | No | 1 + 3 partial | R46-R52 | 3 of 6 |
| Class 11-30 + peer | No | 0 + 1 partial | R65-R70 | 1 of 6 |
| Final 12-14 + run-through | Yes (9 openers, written 11-03) | 1 hit + 1 partial of 9 | R71-R78 (8) | 2 of 6 (pace, day in the life) |

Counting a partial as half, precision was about 31% at the midterm and about 17% at the final. The record therefore says the persona did not improve over the term.

**Diagnosis, in order of impact:**

1. **The predictions extrapolated history; they didn't read the artifact.**
   - The final openers were written on 11-03, six weeks and about 40 design changes before the final. They were never refreshed against the final deck.
   - Four of the nine were explicitly "carried over" midterm items.
   - The persona predicted what had been asked before, not what the deck in front of the reviewers invited. This is the single biggest defect.
2. **The prediction space covered one category.** Every opener was a content or process question. Tagging the "missed altogether" items across all five events by category gives:
   - **experience / user** 5 (R32, R33, R36, R37, R47)
   - **delivery** 5 (R30, R71, R72, R74, R76)
   - **drawing conventions / concept legibility** 4 (R49, R66, R67, R68)
   - **narrative honesty** 3 (R25, R73, R78)
   - **challenge a locked decision** 3 (R40-R42, the kit of parts)
   - **cost** 1 (R29)

   The persona never missed a *process* question, because those were all it predicted. Misses fall in whole categories, so adding more openers to the same list can't fix them.
3. **"Pre-empted" was scored as a miss.** At the final, openers #1 and #3-#8 weren't raised because "the deck had answered them" (sec. 2, final profile). That is the persona working: Ben fixed those gaps before the review. The table recorded it as 7 misses. With no "pre-empted" outcome, the measure punished the tool for being useful and can't separate "wrong prediction" from "prediction acted on".
4. **The persona didn't model the type and stage of the review.** The midterm lesson was "the persona predicted process questions; a practitioner jury asked about experience, cost and commitment". The final lesson was "at a final the content questions are mostly answered; reviewers judge the talk". Both are the same missing variable: *who* reviews and *at which stage*. Desk crit, pin-up, midterm, run-through and final each have a different question mix.
5. **It measured precision but not recall.** "Hits of 8 openers" says nothing about how much of the actual review was foreseen. Recall by category is the number that tells you which category to add.
6. **The protocol was too heavy to run.** Three of five events had no prediction written beforehand; they were checked later against an old list. A loop that depends on Ben remembering to ask before each review will skip. It needs a trigger (review date in the spine) and a 5-minute default output.
7. **It predicted questions but never attacked commitments.** The persona "never questioned the kit itself after R33" (sec. 4, 11-16). Tool-Learnings 11-16 (5): "the persona should be asked to challenge locked kit decisions, not just predict new questions." The same pattern shows in R73 (dissolve) and R78 (name). A calibrated critic tends to inherit the designer's locked decisions as background.
8. **It misread the designer's own status.** The council critic read an option name ("The Bent Tree") as Ben's parti (Tool-Learnings 10-25). The critic needs the spine's stated parti and concept status as input *before* it critiques, and should state Ben's likely defence before rebutting.
9. **The general critic has no basis for its fixed weighting.** In 78 comments, statutory or code items are rare: R62 fire access, plus the due-diligence items R4, R10 and R20. The 75/25 academic/code split isn't supported for studio. For practice projects the AHJ is *binding*, not 25% of an opinion. Weights belong to the context, not the voice.
10. **Fold-back never happened.** Sec. 3 stayed staged for the whole project, so the roster's Studio Critic ran generic all term while a calibrated question bank sat in a project file.
11. **The client persona was the thing being critiqued.** R1 ("the client is trying to do too much") reframed the fictional client. The profile was rebuilt twice (the header notes two superseded profiles). In studio, the client voice is a design artifact the instructor grades, so it needs a "how a reviewer will read this client" check. In practice, the client is several real stakeholders and the voice needs splitting (row 2, deciders vs. users, already points that way).

---

## 2. Proposed persona architecture

### 2.1 Four layers

```
LAYER 0  Archetype library       public, generic      _skill-source/personas/archetypes/*.md
LAYER 1  Context profiles        public, generic      _skill-source/personas/contexts/{studio,practice,competition}.md
LAYER 2  Project calibration     per project          <Project>/Reviewers/ (ledger, panel, predictions, disagreements)
LAYER 3  Cross-project ledger    public, sanitized    Library/personas/general-ledger.md  (+ private per-person notes in _private/, never in the repo)
```

- **Layer 0: what kind of reviewer.** Each card holds the role's motive, what it rewards, a question bank tagged by category, stage sensitivity, blind spots and default weight. It works with zero comments.
- **Layer 1: which panel, weighted how.** A context profile lists which archetypes sit at which review events and how much each one decides. Studio: instructor = grader. Practice: client decider plus the AHJ as a constraint. Competition: a jury reading boards cold.
- **Layer 2: these reviewers on this project.** Real comments update the panel's deviations from the archetype card ("this instructor reads plan graphics literally", "this mentor works from precedent rules and forces").
- **Layer 3: what carries forward.** Questions and habits promoted from Layer 2 when they pass a de-projectification test. Each carries evidence counts (reviews, roles, projects), never R-numbers or names.

The **roster** (Design Collaborator, Client, Studio Critic, Archive) stays as the *runtime*. The Studio Critic seat is filled by Layer 1 + 2: the project panel, or the context's default panel when no comments exist yet. The Client seat reads the client profile or stakeholder set. A new **Presentation Coach** seat joins at the presentation phase.

### 2.2 Archetype card format (Layer 0)

```markdown
---
id: juror-practitioner
label: Practitioner juror
contexts: [studio, competition]
binding: false            # true only for AHJ-type roles: comments become constraints, not opinions
default_weight: {studio: 2, practice: n/a, competition: 3}
stage_profile:            # share of comments by category, expected at each stage (priors; updated by Layer 3)
  midterm: {content: .35, experience: .25, cost: .10, delivery: .15, drawing: .05, honesty: .10}
  final:   {content: .15, experience: .15, delivery: .35, honesty: .20, drawing: .10, cost: .05}
evidence: "1 project, 2 reviews, 6+3 reviewers"   # filled from Layer 3; empty = pure prior
---
## Motive
## Rewards
## Question bank (each tagged: category · stage · prior hit-rate if known)
## Blind spots / what they won't ask
## Typical disagreements with other archetypes
## How to sound like them (length, register, opener habits)
```

### 2.3 Context profile (Layer 1)

```markdown
# Context: academic studio
Review events: desk crit · class discussion · pin-up · midterm jury · practice run-through · final review
Panel by event:
- desk crit / class: instructor (grader, w=3), peers (w=1)
- midterm: practitioner jurors (w=2 each), instructor (w=3)
- run-through: practice peers (w=1.5), presentation coach (auto)
- final: external reviewers (w=2), instructor (w=3)
Weights in the general Studio Critic: replaces the fixed 75/25. Code/AHJ is a checklist pass, not a voice share.
Grader rule: the grader's recurring asks are treated as requirements, not opinions.
```

The practice profile replaces jurors with client decider(s), end users/operators, AHJ, cost consultant, contractor and consultants. Its events are client meetings, user groups, DP/BP review, cost checks at each phase and constructability review. The competition profile has one event, reviewers who read boards cold with no talk, and a weight on legibility at a glance.

### 2.4 Project calibration folder (Layer 2)

```
<Project>/Reviewers/
  panel.md                 # who reviews this project: role label, archetype id, grader?, binding?, weight, observed deviations (cited)
  ledger.md                # one row per comment (schema below); replaces Reviewer-Persona sec. 1
  disagreements.md         # open forks, each with both sides cited and Ben's position; never averaged
  predictions/2026-11-02_midterm.md   # written before, scored after (template 2.7)
  scorecard.md             # recall by category across events; the persona's learning curve
  lenses/choreographer.md  # specialist lenses (research-derived, never scored)
```

**Ledger row schema** (a markdown table or CSV, whichever the Project Window renders):

| field | values |
|---|---|
| id | R1… |
| date, event | the review event id from the context profile |
| role, archetype | role label (no names) · archetype id |
| grader / binding | y/n · y/n |
| category | content-concept · content-site · content-program · experience/user · technical/code · cost · drawing-convention · delivery · narrative-honesty · process/method · precedent · challenge-locked-decision |
| stance | question · suggestion · directive · praise · warning |
| scope | project-specific / general-candidate |
| echoes / contradicts | R-ids |
| disposition | adopted · OQ n · declined (reason) · parked · pre-empted |
| designer position | Ben's view, verbatim if he gave one (for example R33 "Ben disagrees") |
| source | the intake note |

### 2.5 Intake protocol (run on every set of review notes)

1. **Capture.** Ben pastes or dictates the notes, or uploads a markup image. Claude writes `_drafts/<date>_<event>-Notes.md`, transcribed and clarified as now. **Ask, don't guess**, for any unclear role.
2. **Atomize and tag.** Split the notes into one ledger row per comment, with category, stance, scope, echoes and contradicts. Show the tagged table to Ben for a quick yes before it is filed.
3. **Reconcile.**
   - Check each comment against the spine (drivers, locked rules, decision log).
   - Flag **tensions with locked decisions** separately. These are the R48/R50 vs. 11-12-rule cases, and the most valuable output.
4. **Recurrence and disagreement.**
   - For each row, count distinct reviewers and events with the same concern.
   - When a comment contradicts an earlier one, open or extend a fork in `disagreements.md`. **Never resolve a fork in intake**; it becomes an OQ.
5. **Score.** If a prediction file exists for this event, score it now (2.7).
6. **Update the panel.**
   - Update a role's deviation from its archetype only when it has ≥2 supporting comments, or 1 from the grader.
   - Remove a trait when later comments contradict it.
7. **Promotion queue.** Rows marked `general-candidate` go to a queue. They are not promoted until the close-out pass (2.9).
8. **OQs.** Every directive or suggestion that isn't declined becomes an OQ. Nothing is adopted until Ben decides. Keep this rule; it worked.

Intake is the one step that should **run automatically** whenever review notes are pasted. It is cheap and file-based, and it was done by hand every time this term.

### 2.6 Weighting

**Concern weight** (for ranking what the critic leads with):

`W = role_weight × (1 + 0.5 × (distinct_reviewers − 1) + 0.5 × (distinct_events − 1)) × recency`

- `role_weight` comes from the context profile (studio: grader 3, external final reviewer 2, juror 2, mentor 1.5, practice peer 1.5, peer 1).
- `recency` = 1.0 for this phase and 0.6 for earlier phases. A concern that recurs resets it to 1.0.
- **Binding roles are not weighted.** AHJ or code findings, and the grader's explicit requirements (time limit, sheet count), go into the spine as constraints.

**Two rules the formula must not break:**
1. **Forks are not summed.** When two comments contradict each other, the critic presents the fork with both weights and asks for a justified choice (the R28 matrix method). It never presents a weighted average as "the reviewers' view".
2. **Ben's position is recorded, not overridden.** A declined comment (R33, R52) keeps its weight for *prediction*, since the reviewer may raise it again, but drops out of *advice*.

### 2.7 Prediction protocol v2

**When:** automatically prompted when the spine's calendar shows a review ≤3 days away, and again after the deck locks. **Input:** the current deck, sheets or plans (the actual artifact), plus the panel, ledger and archetype cards for the event. Never the persona alone.

**Quota by category.** About 10 predictions spread over the categories expected at this event's stage (from the archetype `stage_profile`). Default for a studio final:

- 2 content
- 1 experience
- 2 delivery
- 1 drawing convention
- 2 narrative honesty
- 1 technical/cost
- **1 "challenge a locked decision"**: the critic must name the locked move most likely to be attacked (it would have caught the kit of parts and the dissolve)

**Per prediction:** the archetype expected to raise it, confidence (H/M/L), the deck page it targets, and a suggested pre-emptive fix.

**File template:**

```markdown
# Prediction: <event> · written <date> against deck v<n>
| # | Category | Predicted comment | Who | Conf | Deck page | Pre-empt? (fix made before review) | Outcome |
|---|---|---|---|---|---|---|---|
| 1 | delivery | "Too fast; let slides sit" | external | H | all | timer by section | hit |
| 2 | honesty | "Did the name design this?" | external | M | concept | no | hit |
| 3 | content | "Show the matrix" | juror | M | p.14 | yes (added matrix) | pre-empted |
## Afterwards
Outcomes: hit (same concern) · partial (same area, different framing) · miss (not raised, no fix made) · pre-empted (fix made, not raised)
Recall by category: real comments by category, and how many were anticipated (hit or partial) in each
Missed altogether: ledger ids + category
Adjustment: which category quota changes next time, and why
```

**Scoring:**
- **Precision** = (hits + 0.5 × partials) / (predictions − pre-empted).
- **Recall** = anticipated comments / real comments, **reported by category**. This is the learning signal: a category with low recall gets more quota next time.
- **Usefulness** = pre-empted count. Report it beside accuracy and never fold it into misses.
- **Calibration:** after about 3 events, compare the H/M/L hit rates. If H isn't beating L, the confidences are noise; say so.
- **Baseline:** every few events, also predict with the generic archetype cards alone. If the calibrated panel doesn't beat the generic cards on recall, the calibration isn't adding anything. That is the honest test the current table can't run.

Rescoring the final under v2 (my estimate): of 9 predictions, about 6 were pre-empted, 1 hit, 1 partial and 1 miss (#8, the rest of the site). That is very different from "1 of 9". Recall was still low (2 of 6 clusters), and it was low in exactly the delivery and honesty categories the quota would have forced.

### 2.8 New and revised voices

**Add a Presentation Coach (yes).** Evidence:
- delivery comments recur at every jury event (R30, R31, R71, R72, R74-R77);
- delivery was the only category hit at both scored reviews;
- the midterm timer "measures time, not density" (Tool-Learnings 11-02);
- at the final, 6 of 8 comments were delivery or narrative.

What the coach does:
- runs on the deck, the script and timer logs;
- **runs automatically at deck lock and before each run-through**;
- mostly deterministic checks plus a short critique (card in §3.3).

**Split the Studio Critic's code share into a technical checklist.** Code, egress, fire access (R62), accessibility and hazards become a checklist pass on every plan. In practice projects they become the AHJ and consultant archetypes, which have binding authority.

**Specialist lenses (generalized from the Choreographer).** These are research-derived and never scored. Each one records its source study and when to call it. Examples: choreography and wayfinding, teen play, universal design, winter city, transit operations. A reviewer can trigger one (R37 led to the Disney study). They are **on request only**.

**Narrative-honesty pass inside the Studio Critic.** This is a standing set of questions: claim vs. move, takeaway vs. plan, name vs. design, systems that haven't earned their place. It addresses the largest miss category at the final (R25, R73, R78, and R19 earlier).

**Client voice becomes a stakeholder set.**
- In **studio**, there is one fictional client plus a "reviewer's read of the client" check: is the client trying to do too much (R1)? Is every site criterion argued from a client need (R2)?
- In **practice**, there are separate cards for decider, payer, operator, end user and neighbour, built from the existing matrix row 2 (deciders vs. users). Disagreements between them are kept, the same as reviewer forks.

**The critic reads the spine first.** Before any critique it loads the parti and concept status, locked rules and recent decisions, and states Ben's likely defence (Tool-Learnings 10-25).

### 2.9 Cross-project learning without leaks

**Promotion test.** All of these must hold before a ledger row's concern goes to `Library/personas/general-ledger.md`:
1. It is about how reviewers think, not about this design. Rewrite it as a question.
2. It is supported by ≥2 events **or** ≥2 roles, or 1 grader comment marked as a standing habit.
3. It passes de-projectification:
   - no project name, client name, site or street;
   - no project-specific device (cairn, bent tree, dissolve);
   - no named reviewer;
   - a public precedent may be named only if the question is about precedent use in general.
4. It is stored with an evidence string ("3 events · 2 roles · 1 project") and an archetype tag, never with R-ids.

**Update the archetype priors.** At each project close, add the project's recall-by-category and question hit rates to the archetype cards' `evidence` and `stage_profile` fields. One project is a weak prior and should be labelled so ("n=1").

**Real people who recur across projects** (the same mentor, the same practice peers) go in `_private/` with role-label mapping, the same mechanism as today's Reviewer-Key. A new project can instantiate its panel from "Mentor (same as RAIC400)" without the public repo ever holding a name. Run the existing sanitizer as a pre-commit gate on `Library/personas/` and `_skill-source/personas/`.

**When fold-back happens.** At the close-out phase, as a checklist item that blocks project close. It must not stay staged for a whole term again.

### 2.10 Automatic vs. on request

| Step | Mode | Why |
|---|---|---|
| Intake when review notes are pasted | Automatic | Cheap, file-based, done by hand every time anyway |
| Prediction reminder ≤3 days before a review (from the spine calendar) | Automatic prompt; Ben confirms | 3 of 5 events had no prediction written; the prompt fixes the skip |
| Prediction file against the current deck | On confirmation, short default (~10 rows) | Needs the artifact; costs tokens |
| Scoring after intake | Automatic | Mechanical once tagged |
| Presentation Coach checks (time budget by section, dwell, one image one point, colour-blind, precedent → move trace, dropped-idea language) | Automatic at deck lock and before run-throughs | Mostly deterministic; the most recurrent comment family |
| Drawing-convention checks (glazing line, concept emphasis, legends, scale of drawing vs. concept) | Automatic on generated plans and sheets | Deterministic; 4 misses |
| Full roster debate (rounds, Collaborator moves) | On request | Token-heavy (current rule; keep) |
| "Challenge a locked decision" | On request, plus forced once per phase gate | The critic doesn't do this unprompted |
| Specialist lenses | On request | Research-derived and costly |
| Promotion to the general ledger | At project close (blocking checklist) | Leak risk needs a human look |

---

## 3. Concrete content

### 3.1 General Studio Critic question set (de-projectified from Reviewer-Persona sec. 3)

Tags: **[cat · stage · source]**. Categories: CON content, EXP experience, DRW drawing, DEL delivery, HON narrative honesty, TEC technical, CST cost, PRC process, LCK challenge a locked decision. Stage: E early (brief/site/concept), M mid (massing/plan), F final. Source shows the evidence pattern, not R-ids.

**Defend it**
1. "Say the parti in one sentence." Reviewers ask until they get it, and again when the scheme changes. [CON · E-M · grader, recurring]
2. "Why here and nowhere else?" Layer reasons until the choice feels inevitable. [CON · E-M · peers]
3. "Which user need does that criterion come from?" Argue site and program from the user, never from a generic virtue. [CON · E · grader]
4. "Is your client trying to do too much?" A focused client gives a simpler building. [CON · E · grader]
5. "What is it: a school or a camp, a building or a campus?" Name the category; if it's in-between, design the in-between. [CON · E-M · peers]
6. "What is this plan discovering?" Use this instead of "which one is the idea?" when no parti exists yet. Read the designer's stated status first. [PRC · E-M · tool learning]

**Did you think about it?**
7. "Have you checked the hard facts?" Flood, ecology, utilities and wells, rights-of-way, noise, transit, hazards. [TEC · E · grader + peers]
8. "Who could get hurt, at this user's age or ability?" Site features are hazards as well as amenities. [TEC · E · grader]
9. "How does a fire truck reach every building?" Separated parts multiply access and egress problems. [TEC · M · external]
10. "What happens on the rest of the site?" Destinations, desire lines, the concept reaching into the landscape. [CON · E-M · grader + peers]
11. "Have you read it from other perspectives?" Users, neighbours, seasons, other readings. [PRC · M · grader]
12. "Who is the user as a person?" Life stage, not headcount. [EXP · M · juror]

**Show it**
13. "I can't see it, so it isn't there." The key move has to read in the views and drawings. [DRW · M · grader]
14. "Show the parts, not the total." Per-criterion grades, legends, keys. [DRW · E-M · grader]
15. "Measure the claim." Walking times, distances, sightlines turn a spatial claim into evidence. [PRC · M · grader]
16. "Which lines are glass?" Glazing must read differently from solid wall in plan. [DRW · M-F · grader]
17. "Does the concept pop in every drawing?" The concept element gets the strongest weight, colour or material in plans, sections, elevations and renders; everything else steps back. [DRW · M-F · reviewer, 2 comments]
18. "Does the drawing's scale match the concept's?" A modest, landscape-led building drawn grand gets caught. [DRW · M · jury on peers]
19. "Can everyone read it?" No red on green; one image, one point; fewer words. [DRW · M-F · jury on peers]
20. "Show me the flows and the arrival." A site plan explains movement, not just placement. [DRW · M · practice]

**Show how it's lived**
21. "What do you face when you walk in?" The first view inside should be the reward, not a wall or a desk. [EXP · M · practice + grader + mentor, 3 voices]
22. "Walk me through a day in the life." The same space at different moments turns a concept line into architecture. [EXP · M-F · jury, final]
23. "Show me the moments the concept promises": views captured, the essence of each place. [EXP · M · jury]
24. "Who choreographs this journey?" Expect references from experience design outside architecture when a scheme claims a journey. [EXP · M · jury]

**Consistency and honesty**
25. "Does the architecture do what the words say?" Catch rhetoric vs. construction (for example "wild" vs. nature behind glass). [HON · M · peers]
26. "Does your design deliver your own takeaway?" A lesson stated on a precedent sheet is a promise: drop it or design it. [HON · M · jury]
27. "Did the name design the building?" A name or metaphor adopted early can drive form; reviewers spot post-rationalisation. [HON · F · external]
28. "Does this system earn its place?" A secondary formal system the concept doesn't carry reads as tacked on, however much work went into it. [HON · F · practice]
29. "Is this device at the right scale?" Strong as a detail, weak as the concept. [CON · M · grader]

**Is the complexity earned?**
30. "Will anyone experience that geometry?" Keep most of it simple; spend special moves at a few chosen places. [LCK · M · grader]
31. "Are these the right parts?" A good kit-of-parts idea can have the wrong parts. [LCK · M · grader]
32. "Where did the symmetry come from?" If it fell out of a generator and not the site or program, it reads as wrong. [LCK · M · self-crit]
33. "Is that link really a building?" A conditioned connector merges parts; a covered outdoor walk separates them and costs less. Use heated / sheltered / exposed as a scale, not yes/no. [CST · M · practice + grader + mentor]
34. "What would VE cut first, and what must survive?" Imagined cost pressure distils the scheme even with no budget. [CST · M · jury]
35. "Pick a mode and justify it." When critics pull opposite ways, compare clear options in a matrix; don't average them into a hybrid. [PRC · M · jury]

**Process and taste**
36. "Program first, envelope later." Critics notice when the shape came before the program and concept. [PRC · E-M · mentor]
37. "Show the road not taken." A dropped exploration is evidence of rigour; keep it in backup slides. [PRC · F · grader]
38. "Dissect what you like into rules and forces." Taste is built by explaining your attraction, not by collecting images. [PRC · any · mentor]
39. "Sketch every scene before you render any." Even effort across the set beats one hero image. [DEL · F · reviewer]

**Calibration notes (carry into the card, not the question list)**
- Graders own process and clarity. Practitioners push inevitability, experience, cost and honesty. External final reviewers judge the talk and the honesty of the story.
- At a final, content questions are mostly answered: predict delivery and narrative.
- Reviewers revise each other over time. Weight recurrence, not the latest comment.

### 3.2 Seed archetype cards (compact)

> These are priors. "Evidence" marks n=1 project wherever the RAIC400 record supports a line; everything else is a reasoned default, to be confirmed.

**Instructor / grader** (studio · w=3 · not binding, but explicit requirements become constraints)
- **Motive:** learning outcomes demonstrated; the process followed in sequence.
- **Rewards:** a clear parti, an argument from the client, literal legibility, measured claims.
- **Asks:** Q1, Q3, Q4, Q13-Q16, Q29-Q31, Q37. Sets the next step at the end of a crit.
- **Habits:** hands over tools, not answers (test fits, walking circles); moves devices down to their right scale; spends complexity sparingly.
- **Blind spots:** cost, delivery polish (n=1).
- **Evidence:** 1 project, ~30 comments.

**Practitioner juror** (studio midterm, competition · w=2)
- **Motive:** would this work and move people; is the designer committed?
- **Rewards:** experience shown, decisiveness, economy, a moment of levity.
- **Asks:** Q12, Q21-Q24, Q26, Q34, Q35; pace.
- **Habits:** reaches for precedents outside architecture; jurors disagree with each other openly (commit vs. pull back), so expect forks.
- **Blind spots:** the course's process requirements.
- **Evidence:** 1 jury of 6.

**Mentor** (any · w=1.5)
- **Motive:** grow the designer's judgment.
- **Rewards:** concept and narrative first; landscape as architecture; method.
- **Asks:** "lead with the concept", Q36, Q38; supplies precedents and mood references.
- **Habits:** offers a "force" rather than a plan change (for example "the path is the spine"); may put a device at a different scale than the grader would, so expect a fork with the instructor.
- **Evidence:** 2 sessions.

**Practice peer / coworker** (studio run-through, practice internal review · w=1.5)
- **Motive:** would I believe this in a client meeting?
- **Asks:** Q2, Q5, Q7, Q20, Q21, Q25, Q28.
- **At run-throughs:** delivery (Q37 language, precedent → move, slow down).
- **Habits:** walks the arrival in their head.
- **Evidence:** 4 events.

**External final reviewer** (studio final, competition · w=2)
- **Motive:** judge the finished argument as told.
- **Asks:** time allocation, slide dwell, Q27, Q28, the precedent trace. They mostly won't re-open content the deck answers.
- **Evidence:** 1 final.

**Client: decider** (practice · w=3; studio: fictional, built from the client matrix)
- **Motive:** mission, risk, reputation, budget, schedule.
- **Asks:**
  - "What does this cost to run?"
  - "What could embarrass us?"
  - "Will it work on day one with a new cohort of users?"
  - "Who signs off?"
- **Watch:** the deciders-vs-users gap; never let the decider speak for the users.

**End user / operator** (practice · w=2)
- **Motive:** daily use.
- **Asks:**
  - "Where do I put the wet gear / the cart / the stroller?"
  - "Can one staff member supervise this at 2 a.m.?"
  - "Where do I wait when it's −25 °C?"
  - "How do I clean it?"
- **Transit variant:** platform waiting, wayfinding under stress, maintenance access windows.

**AHJ / code reviewer** (practice · **binding** · not weighted)
- **Motive:** compliance and life safety.
- **Asks:** occupancy classification, separations, exits and travel distance, fire department access (Q9), barrier-free routes, spatial separation, height and area, DP items (setbacks, FAR definitions, parking, landscaping), variances needed.
- **Output:** constraints in the spine, not opinions. In studio it runs as the technical checklist.

**Cost consultant / VE** (practice · w=2; studio: thought exercise Q34)
- **Motive:** the estimate at each phase.
- **Asks:**
  - "What's the gross-to-net?"
  - "Envelope-to-floor ratio?"
  - "How many unique conditions?"
  - "What's the first VE target, and what is the design's irreducible core?"
- **Watch:** repeated bespoke elements, corridors and links, curved geometry.

**Contractor / constructability** (practice · w=1.5)
- **Motive:** buildable, sequenceable, procurable.
- **Asks:**
  - "How many trades touch this junction?"
  - "Can this be prefabricated?"
  - "What's the long-lead item?"
  - "Can a crane reach it?"
  - "What happens in winter construction?"
  - "Tolerance between the timber and the concrete?"

**Presentation Coach** (all contexts · automatic at deck lock · not a reviewer, never scored as one)
- **Motive:** the audience leaves understanding the architecture.
- **Checks:**
  - a time budget by section (context and process short; architecture and lived experience the majority), tested against the timer by section, not in total;
  - dwell on key slides;
  - density per slide (one image, one point);
  - the precedent → move trace on every decision slide;
  - language for dropped ideas ("iterated away from this because…");
  - breadth shown in one sheet instead of narrated;
  - one planned light moment;
  - a colour-blind check;
  - backup slides for the road not taken;
  - a spoken one-sentence parti in the first minute.
- **Evidence:** delivery comments at every jury event (n=1 project).

**Competition juror** (competition · w=3)
- **Motive:** pick a winner from many boards, read cold in minutes.
- **Asks (implicitly):** "What is the idea from 3 m away?", "Is the brief answered?", "Is it buildable for the budget?" There is no talk, so DEL becomes board hierarchy and DRW weight doubles.

**Specialist lens (template)**
- **Fields:** source study (path) · when to call · 6-10 questions · "never scored" · retire when the project closes unless it is promoted to a general lens.

### 3.3 Intake note template (replaces the ad-hoc drafts format)

```markdown
# <Event> notes (<date>)
Tags: #review-intake #<event-type>
Panel present: <role labels → archetype ids>; grader present: y/n
Delivery facts: run time, timer, what Ben felt
## Comments (one block per comment → ledger row)
**<role> (Rn) · <category> · <stance>.** <condensed>
- Ben's position: <verbatim or "none given">
## Tensions with locked decisions
## Agreements / forks across reviewers ("how this lines up")
## OQs raised
## Prediction score (if a prediction file exists)
## General-candidate questions (for the promotion queue)
```

---

## 4. Open questions for Ben

1. **Real recurring people.** Your mentor and practice peers will review future projects. May the tool keep per-person calibration in `_private/` (role label → private profile), or should every project start from archetypes only?
2. **Ledger format.** Markdown table (readable through md2html) or CSV (sortable, scoreable by script, shown in the Project Window)? I lean towards CSV plus a rendered HTML view.
3. **Prediction trigger.** Will you record review dates in the spine so the ≤3-day prompt can fire? Is a ~10-row prediction worth five minutes of your time before each review?
4. **Presentation Coach scope.** Checks only (timer by section, density, trace), or should it also rehearse with you, for example by asking you to say the parti and the precedent → move for each slide?
5. **"Challenge a locked decision" once per phase gate.** Forced, or only on request? It is the critic behaviour that would have caught the kit of parts and the dissolve earliest, and also the one most likely to annoy you.
6. **Practice projects.** For a real institutional or transit project, which roles should the first practice context profile seat? Who is the "grader" there: the client decider, the AHJ, the PIC? Should consultant voices (structural, mechanical) exist as cards?
7. **Roster cleanup.** The two roster files duplicate each other, and the brief described three voices while the files have four. Keep the Archive seat? Retire the fixed 75/25 weighting in favour of context profiles?
8. **Weights.** Are the default role weights (grader 3, juror and external 2, mentor and practice peer 1.5, peer 1) right in your experience, or did one role matter more to the outcome (the A-)?
9. **Client voice in studio.** Should it include a "how will the instructor read this client?" check (R1, R2), or is that the Critic's job?
10. **Colleagues later.** When colleagues use the tool, does each person get their own Layer 3 ledger (their reviewers differ), or is there one shared, sanitized ledger for the practice?
