# Drivers

Purpose: find, hold, lock and retire the project's design drivers, from an optional philosophy layer down to standing rules.
When to load: drafting drivers (Steps 1-3); the site-argues-back pass and lock before G2; any gate checklist (locked rules re-test); any reframe; whenever the user uses a coined word.

## The layers in `01_Design-Drivers.md`

| Layer | What it is | Required |
|---|---|---|
| Philosophy | 1-3 short statements of stance that sit above the drivers ("the building teaches by letting you see how it works"). Not testable; they steer which drivers are worth having | Optional |
| Drivers | 3-5 project-scale forces the design must answer, each with a test | Yes |
| Words | One-line definitions of every coined word the project uses | When a coined word appears |
| Standing rules | Concrete planning or geometry rules that follow from locked drivers ("every room has daylight on two sides"; "no ramp steeper than 1:20"). Plans and generators obey them | After lock |

Template shape:

```
## Philosophy (optional)
- P1 · <statement>

## Drivers
### W3 · <name> · status: working | locked <date> | retired <date>
test: <the check that says yes or no>
from: <client matrix row / site fact / precedent rule / reviewer / name>
would kill: <an option this driver rejects>

## Words
- <coined word>: <the user's meaning, in their words> (<date>)

## Standing rules
- SR1 · <rule> · from driver W3
```

## Driver states

| State | When | What it allows |
|---|---|---|
| working | Drafted from Step 1 onward | Steers site search, test fits and concept options. Changes freely; no decision entry needed |
| locked | At G2, after the site-argues-back pass on the baseline layout. Practice mode with a fixed brief may lock at G1 | Changes only through L-Concept, with a decision entry |
| retired | When a driver loses its premise, is merged, or is replaced | Kept in the file with date, reason and what replaced it. Never deleted |

Retiring is normal. Do it outright when an idea is superseded; don't keep a weakened version alive alongside the new one.

## Where candidates come from

Work down the evidence tiers. The lower ones give better drivers.

| Tier | Source | Reliability |
|---|---|---|
| Stated | Explicit requests in the brief | Weakest alone. Clients state solutions; ask what force sits behind the request |
| Derived | Patterns across the client matrix: schedule × ritual × role | Strong. Behaviour doesn't lie |
| Structural | Demographics, life stage, organisation trajectory, money | Strong. Clients rarely ask for what their situation dictates |
| Contradiction | Where two client truths collide | Richest. A contradiction is driver fuel |

A candidate that traces only to the stated tier is suspect.

Forces beyond the client, always consulted:
- **Constraint arithmetic.** Find the binding constraint (area cap, budget per m², height, FAR) and compute where it bites. Never lock an efficiency driver without the arithmetic.
- **Climate.** Name the design-case condition (the coldest morning, the hottest afternoon, the driving rain).
- **Regulation.** Read the bylaw envelope as land the rules reserve or deny.
- **Typology gaps.** What this type always needs that the brief omits.
- **Economy of gesture.** Name where the flair budget goes, which licenses restraint elsewhere.
- **Time horizon.** Who is the client in year 25, and does the plan still work?

## Coined words

When the user uses a word they have coined or bent ("the seam", "a soft edge"), ask what they mean before using it. Write their answer in the Words section, in their words, dated. If a concept word changes later, run the rename sweep by grep (L-Concept, concept.md) and update the definition.

## Site-argues-back pass (before lock)

Run on the baseline layout in Step 3, with the site facts from site.md. An unverified site cannot argue back: if facts are still provisional, drivers stay working.

1. Test every working driver against the verified site facts. Record one verdict each:
   - **CONFIRM:** the site strengthens it. Lock.
   - **SPECIFY:** the site adds precision (wind direction, sun angle). Lock with a sharper test.
   - **REFRAME:** the site makes part of it moot. Keep what survives and restate it around what the site offers.
   - **DEMOTE:** right idea, wrong scale. Send it to the step where it belongs as a quality target (a room, a detail) and say where.
2. Reverse the direction: what does the site volunteer that the client phase couldn't see? Usually at least one locked driver starts here. If none do, the site wasn't questioned hard enough.
3. Client-site contradictions have three legitimate outcomes, each logged with the rejected alternatives:
   - renegotiate the request (needs the client's or user's say-so);
   - change the site (the motive is non-negotiable; back through L-Site);
   - absorb it into the design (the contradiction becomes a driver).
   Never drop either side silently.

## Lock criteria

Check the set before locking:
- **Testable:** each driver has a check (a number, a plan audit, a sun-path pass), not an aspiration.
- **Project-scale:** it shapes siting, massing or planning. Room-scale ideas are demoted.
- **3-5 drivers**, 7 at most.
- **Non-redundant:** overlaps need a stated distinction; otherwise merge.
- **Able to say no:** each names an option it would kill.
- **Traceable:** a `from:` origin for each.
- **Not from the name alone:** no driver may exist only because of the project or client name (name test, concept.md).

## Lock disposition

Nothing vanishes silently. At lock:
1. Every candidate gets a fate: locked / reframed into / demoted to / retired because.
2. Log one decision entry for the lock (D-n, `why:`, the rejected framings).
3. Write standing rules that follow from the locked set.
4. List non-locked candidates for `Library/Parked-Ideas.md`. They are promoted at close-out, not now.

If the user wants to lock without the site pass, or with more than 7 drivers, proceed and note it in HANDOFF.

## Re-test at every gate

Item 3 of every gate checklist (gates.md). Claude fills it from the current Floor plan and Parti slots and the decision log:

| Locked driver or standing rule | Against the current parti and plan | Verdict |
|---|---|---|
| W3 · <name> | <one line of evidence> | holds / strained / broken |

- **Strained:** name the place it strains and propose a fix or a demotion.
- **Broken:** propose L-Concept to restate it, or retire it with a decision entry. The user decides.
- The Critic also challenges one locked decision per gate (roster skill). A driver is a fair target.
