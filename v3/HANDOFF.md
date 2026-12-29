# Design Helper V3 · Release 9

28 December 2026 · `v3-studio` · Base `c18c3eb` plus the changes in this checkpoint

[Working agreement](../AGENTS.md) · [Roadmap](ROADMAP.md) · [Run checks](checks/README.md) · [Open issues](https://github.com/bthackman/design-helper-v2/issues)

## Start here

Check the remote tip and local changes. Open [studio.html](studio.html) in a JavaScript-enabled browser from the checkout. This file contains the current portable UI and logic. Edit it directly. The earlier Python generators and rooms05 template are separate tools. Running them will not rebuild Studio.

For the next joint pilot, start a blank project with the designer's new brief. Record the first question and constraints. Study building-type precedents before proposing form. Test site, program and massing options, then revisit precedents as spatial or material questions emerge. Change one variable at a time where possible and record the reason for each choice. Delay final imagery until a scheme is selected.

## Implementation and acceptance

- WP01–04 retain the earlier program, drawing, revision and comparison tools. For development, recheck [issue 2](https://github.com/bthackman/design-helper-v2/issues/2) and the earliest outstanding acceptance criterion before advancing.
- WP05 includes the study wall, project switching, level-specific tracing, options and recovery. Eight Beds is a test. Use Weather Court or Cedar Rise to rehearse the house workflow. Keep real records separate.
- WP06 is optional within a design task. Agree the phase, object type, coordinates and desired change before selecting an automation. [Bay example](WP06.md) covers one comparison workflow. Real Revit execution, return and reversal remain unverified.
- WP07–08 include revision checks, review output, storyboarding and rehearsal. Recheck stale references after changing a drawing. Review a physical print before relying on the set.
- WP09 has synthetic pilot coverage. A full independent human trial through a real submission is still open. Track setup, corrections, time saved or lost, one additional design investigation and a decision the designer can explain unaided.

## Evidence and boundaries

47 Python tests, sample generation, bay checks, SQLite archive checks and browser regressions passed. Both house pilots matched their print comparisons. Capture, recovery, offline use and simulated version requests were exercised at 390 and 1280 px. Real cross-device restoration remains unverified.

Git tracks code and synthetic examples. The private live deployment, credentials, CAIRN files and browser records stay separate. Export working data privately before changing browser or origin. Git pushes do not deploy the hosted app.
