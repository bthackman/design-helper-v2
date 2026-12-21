# Intake and predictions

## 1. Intake note

**When:** automatically, whenever the user pastes review notes, comments or a transcript.
**File:** `_drafts/<YYYY-MM-DD>_<event>-Notes.md` (event in short kebab form, for example `midterm`, `final`, `mentor-crit`, `run-through`).
**Rules:**
- Log only. Don't change the design, drivers, decision log or open questions file; don't propose fixes in the note. After writing, offer next steps in chat.
- Number comments R1, R2… continuing from the project's last R-number.
- Role labels only (instructor, mentor, juror J1, peer A, external reviewer). Never real names.
- Record the user's position verbatim if given; otherwise "none given".
- List forks; never resolve them here.
- Tag each comment with one category from `critic-questions.md` (CON, EXP, DRW, DEL, HON, TEC, CST, PRC, LCK).

```markdown
# <Event> notes (<YYYY-MM-DD>)
Tags: #review-intake #<event-type>
Panel present: <role labels → archetype>; grader present: y/n
Delivery facts: run time, timer, how it felt (the user's words)

## Comments
**<role> (Rn) · <category> · <stance: supports / questions / opposes>.** <condensed comment>
- User's position: <verbatim or "none given">

## Tensions with locked decisions
- Rn vs <driver or decision ID>: <one line>

## Agreements and forks across reviewers
- Agree: Rn, Rm on <concern> (recurring: y/n)
- Fork: Rn (<role>) vs Rm (<role>) on <topic>. Unresolved.

## Open questions raised
- <question> (from Rn)

## Prediction score
<only if a prediction file exists for this event; see section 3>

## General-candidate questions
- <reviewer habit phrased as a question, de-projectified> [category · stage · role]
```

## 2. Prediction file

**When:** only before a juried review or a final, at most two per project by default. Offer when a review is three days away or less, or when the deck locks; write after the user confirms.
**File:** `_drafts/<YYYY-MM-DD>_<event>-Predictions.md`
**Input:** the current deck, sheets or plans, plus the panel's archetype notes and the project's intake notes. Never personas alone. If the deck changes before the review, note the new version and update the affected lines.

**Spread (about 10 lines)**, adjusted for the stage:

| Category | Studio final | Midterm / jury |
|---|---|---|
| Content | 2 | 3 |
| Experience | 1 | 2 |
| Delivery | 2 | 1 |
| Drawing conventions | 1 | 2 |
| Narrative honesty | 2 | 1 |
| Technical / cost | 1 | 0-1 |
| Challenge a locked decision | **1 (always)** | **1 (always)** |

```markdown
# Predictions: <event> · written <YYYY-MM-DD> against deck v<n>
Panel: <role labels>

| # | Category | Predicted comment | Who (role) | Conf H/M/L | Deck page | Pre-empt (fix made before review?) | Outcome |
|---|---|---|---|---|---|---|---|
| 1 | delivery | "Too fast; let slides sit" | external | H | all | timer by section | |
| 2 | honesty | "Did the name design this?" (Q27) | external | M | concept | no | |
| 3 | locked | "<the locked move most likely attacked>" | grader | M | p.<n> | no | |

## Afterwards
- Outcomes: <counts of hit / partial / miss / pre-empted>
- Real comments not predicted: <R-numbers + category>
- Next time: <which category gets more lines, and why>
```

## 3. Scoring (after intake of the same event)

Mark each line with one outcome:

| Outcome | Meaning |
|---|---|
| **hit** | The same concern was raised. |
| **partial** | Same area, different framing. |
| **miss** | Not raised, and no fix was made. |
| **pre-empted** | A fix was made before the review and the concern was not raised. |

- Report counts per outcome and list real comments nobody predicted, by category.
- Report pre-empted separately, as usefulness. Never count it as a miss.
- No formula, no precision or recall numbers (deferred until three scored events exist).
- One line on what to change next time: which category gets more lines.
