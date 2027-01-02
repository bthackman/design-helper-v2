# Spatial Studio · SS01–14 development preview

1 January 2027 · Base 2fdd75d on v3-studio. [Use the preview and review remaining scope](SPATIAL.md). This partial checkpoint preserves the earlier Release 10 work below. No hosted deployment.

Each package received sequential independent agent review. The reviewer also reopened a synthetic project in a fresh Chromium context, restored a cut and question, applied and reversed a face edit, and re-exported. Browser regressions passed 29/29 after making the older host fixture return explicit JSON for an empty list. The new Chromium trial passed and four local Python level tests passed. The complete original Python test tree was unavailable in this workspace. No physical phone, print, live Revit transfer or human time study verified.

Next start with the limitations in SPATIAL.md. Verify independent plate geometry against a known two-storey reference and compare a cut through an opening before using this preview for detailed work. Keep private data out of this repository.

# Design Helper V3 · Release 10

29 December 2026 · Pull request into `v3-studio` · Base `1086b83` plus the changes in this checkpoint

[Working agreement](../AGENTS.md) · [Roadmap](ROADMAP.md) · [Run checks](checks/README.md) · [Open issues](https://github.com/bthackman/design-helper-v2/issues)

## Start here

Check the remote tip and local changes. [studio.html](studio.html) holds the current UI and logic. Edit it directly. The earlier Python generators and rooms05 template are separate tools, and running them will not rebuild the Studio.

For the next joint pilot, start a blank project with the designer's new brief. Record the first question and constraints. Study building-type precedents before proposing form. Test site, program and massing options, then revisit precedents as spatial or material questions emerge. Change one variable at a time where possible and record the reason for each choice. Delay final imagery until a scheme is selected.

## After Release 10 (1 January 2027)

- **Client tab** in Brief & precedents: people (name, role, needs) and interview questions grouped by topic, each with answer, status, who and date. Answers can be sent to Brief evidence. Older projects gain empty lists on load. Browser tests: `checks/test_browser.py Client` (3 pass).
- **Studio ↔ Project page.** The Studio shows "Project page ↗" when `<html data-project-page="…">` is set. `tools/project.py` lists `_studio/*-Studio.html` as "Switch to Studio".
- **Project file.** On Chromium, the "Project file" button creates or opens one JSON file, e.g. in a synced project folder. That file is the source of truth. It is written about 0.4 s after each change and read again on open and when the window gets focus, so edits made elsewhere arrive. If the file and the browser both changed, the designer chooses which to keep, and the other version is downloaded as an export first. Browser storage stays as a cache. The browser asks for permission once per session. The button is hidden without the File System Access API. Format: `{format:'design-helper-studio', version:1, saved, studio, rooms, images}`. Private trial logs stay out of the file. Browser tests: `checks/test_browser.py ProjectFile` (4 pass; the pickers return a private test file).
- **Decisions.** Tool changes found during a real project are logged privately with reasons, and mirrored here as generic lines. Proposed next: label the street edge from the lot instead of always north.
- **Checks run.** `python -m unittest discover -s v3`: 53 ran, with 1 failure and 1 error, in `test_continuity` and `test_memory` (Windows encoding and status file). `checks/test_browser.py`: 29 ran, with 2 errors in `Versions.test_older_host_*`. All 4 fail the same way on the unchanged Release 10 file. `tools/tests`: 27 OK, 3 skipped.

## What changed in Release 10

- **Saving.** Local files save in the browser. A red bar and a leave warning appear when saving fails. Each exported copy has its own storage. `DHStore` at the top of the script owns this.
- **Two tabs.** Every save compares the stored text first. Projects changed in another tab are taken in. The open project waits for a choice, and both versions can be kept.
- **Revision.** `w.rev` moves only in `checkpoint()`. `designState()` fingerprints geometry and programme, so the title and the review checks can say the design changed since. Frozen model tasks compare the same fingerprint.
- **Notes.** Only `save(true)` in Trace plans marks a drawing as changed. Notes and names do not.
- **Projects.** Duplicate, delete and open an export. The two built-in pilots cannot be deleted.
- **Images.** Stored once in IndexedDB under a SHA-256 reference. Versions hold references. The host has a matching image table.
- **Dimensions file** ([format](DIMENSIONS.md)) and **Client pages** in Review & delivery.
- V1 and V2 are in [archive/](../archive/README.md).

## Evidence and boundaries

53 Python tests, the 27 drawing-history and project-page tests in tools (9 skipped for lack of a browser or private project), the hosted store test, bay checks, browser regressions and 22 browser tests passed on Chromium. Not tested: Safari, Firefox, a real host, and real Revit exchange. The private live deployment needs the new SQL, store.ts and studio.html before it stores images beside versions.

Projects from Release 9 keep the number they reached, so an old D261 stays D261 and the next checkpoint is D262. Pins made in Release 9 whose notes were edited afterwards still read "Source changed" until they are pinned again.

## Still open

- WP01–04: recheck [issue 2](https://github.com/bthackman/design-helper-v2/issues/2) and the earliest outstanding acceptance criterion before advancing.
- WP06: real Revit execution, return and reversal remain unverified. [Bay example](WP06.md).
- WP07–08: review a physical print before relying on the set.
- WP09: a full independent human trial through a real submission. Track setup, corrections, time saved or lost, one additional design investigation and a decision the designer can explain unaided.
- From the Release 9 review: the Register still starts with eight fixed records, and studio.html is still one large file.

Git tracks code and synthetic examples. The private live deployment, credentials, CAIRN files and browser records stay separate. Git pushes do not deploy the hosted app.
