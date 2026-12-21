# A3: Software and UI review (fold-back, 2026-12)

Reviewer lens: software and user experience, covering system architecture, data model, UX, maintainability and packaging.
Scope: the tool as built (skill, spine, `_UI`, `_Export-Receivers`, root docs) against how the RAIC400 alpha actually
ran. Read-only review. I ran the cheap checks (file inventories, the git log, a diff of the packaged and installed skill,
and an import census). I could not run the Node scripts because Node is not installed on this machine (see 1.4).

Note: this folder is not in `.gitignore`, so this file is written to be public-safe. It uses no names, and it calls
the employer "the practice" and the Windows account `<user>`.

---

## 0. The short version

- **The tool's code froze before the alpha started.** The last `_UI` commit is 2026-09-10 and the last skill-source
  commit is 2026-09-28. The project ran from 2026-09-22 to 2026-12-17. Everything RAIC400 needed was built *inside the
  project*: **419 code files (~84k lines excluding backups)**, plus **~30k lines of Revit/Dynamo code and mock tests
  stored outside any git repo**. The real tool is now spread across project folders.
- **The UI went unused because it showed the wrong things and worked the wrong way.** It was a read-write app
  centred on the spine tables and the box-slider Studios. The work happened in dated study folders that produce HTML
  pages, and in Revit. The Project Window cannot see those pages.
- **The UI that did get used was generated, read-only and made for one question.** md2html renders, study pages,
  the storyboard deck, Claude artifact boards and screenshots were all opened from a link in chat.
  **101 HTML pages** were generated in the project, against zero Studio files.
- **Recommendation:** kill the Project Window and the Studios (archive them). Make Claude in the terminal the only
  interface that writes. Replace the Node UI with **one Python toolkit (`dpt`)** that renders read-only HTML: a
  generated **Project Home** page, plus render, page, screenshot, Bluebeam, Revit-mock and interchange commands
  promoted from RAIC400. Give the dated **Study folder** a small metadata header and make it a first-class entity.
  Derive `state.json` instead of writing it by hand. Move project data out of the public tool repo.

---

## 1. Why the UI went unused: diagnosis with evidence

Your own summary was "it never felt friendly enough or easy to use; it mostly just became a record of information."
The code and the project record back that up. Seven causes follow, ranked by weight.

### 1.1 It pointed at the wrong things (the main cause)
- `Project-Window.html` `openPhase()` (around line 801) shows only two kinds of content: the Massing/Test-Fit Studios
  in an iframe, or the phase folder's `.md` files in an editable view. It has no view of the 101 generated HTML pages,
  the `_screenshots/` PNGs, the `NOTES.md` files or the Revit reports. All of the alpha's output lived there.
- The phase docs it does show stayed empty templates for the whole project (Tool-Learnings, "Phase template docs
  stayed empty"). These are `Massing-Options.md`, `Program-Test-Fit.md`, `Site-Details.md`, `Material-Palette.md` and
  `05_Close-Out.md`. Opening a phase showed you blank forms while the real work sat one folder deeper.
- The Studios assume boxes on sliders. Cairn was program-first, with curved roofs and pulled-apart plans, and the
  generators plus Revit replaced the Studios (Tool-Learnings §"Massing Studio, Test-Fit Studio and Project Window were
  bypassed", reason marked `?`). The project has no Studio file.

### 1.2 It competed with Claude for the job of writing
The Window has a decision form, inline markdown editing and conflict dialogs (`createWritable`, `alert/confirm`). But
the place you think and decide is the chat, and Claude writes the spine (with reframe checklists and dream-then-converge
approval). A second writer is extra work, and its edits can drift from Claude's. Your stated rule, "nothing starts
without the go-ahead", fits a conversation. A form does not.

### 1.3 The data it read was stale or unreadable
- `0_Spine/state.json` was last updated on **2026-10-18**. It still says space planning is `not-started` and massing
  is `in-progress`, although three DD-plan rounds, lighting, elevations and a final deck exist. Any phase rail built
  on it was wrong after mid-October. That loses trust fast.
- The spine grew into large markdown tables: Decision Log **104 KB**, Open Questions **51 KB**, Brief **47 KB**.
  You can't read them in the terminal (you said so), and they don't fit as cards either. The Window truncated
  decisions to 8 rows of 140 characters (UI-Review-2026-09-07).
- The "conscience panel" flags untested drivers by keyword overlap. Against 100 KB of prose that heuristic is either
  silent or noisy. It never met real data: `_UI/README.md` says "none of it has met a real one yet".

### 1.4 Friction at every open
- It uses the File System Access API, so it runs in Chromium only and shows a folder-picker and permission prompt
  each session. There is a reconnect box, but the picker is the "form, not terminal" tell the 09-07 UI review
  already flagged.
- `file://` limits forced workarounds. `build-design-studio.js` exists only because Chrome blocks cross-frame
  scripting between `file://` pages, so the two Studios are merged into one generated 171 KB file.
- **Node is not installed on this machine** (not on PATH or in AppData). `inspect-project.js`, `runtest.js`,
  `audittest.js` and `build-design-studio.js` cannot run here. The test suites also expect a `testproj/` fixture that
  is not in the repo (`_UI/README.md`). Every real script in the project is Python (see the census in 4.1), so the UI
  ran on a second stack nobody kept up.
- You open it through a `.lnk` shortcut that holds an absolute user path (hence `*.lnk` in `.gitignore`).

### 1.5 It was polished before anyone used it
The 09-07 UI review covered polish: palette, glyphs, dialogs, the weight of the gate. It was a code-level critique
done "since no browser was available", with invented sample content. Nobody ran a usage test such as "open it on
Monday and find yesterday's study". The Window was built in August, ahead of any project, from
`Project-Window-Plan.md`.

### 1.6 Nothing pulled you back to it
It didn't send anything to the place you work. You never received a link from it, and it had no "what changed since
you last looked" in chat. The chat could link to a study page directly, so that won.

### 1.7 The skill that ran may not have been the skill in the repo
- The installed `design-process` skill (account upload, `~/.claude/plugins/synced/.../design-process`) is an **older
  version**. Its `SKILL.md` is 18 KB against 35 KB in `_skill-source`. `phase-4-space-planning.md` is 1.5 KB against
  17 KB, and `phase-3-massing.md` is 5.7 KB against 21 KB. It never mentions `state.json`, and its latest date stamp
  is 2026-07-11.
- `design-process.skill` in the repo matches the source byte for byte, so the gap is in distribution, not
  packaging. Sessions that read `_skill-source` directly got the new rules. Triggered-skill sessions may not have.
  **Confirm this** (see the open questions).

**What worked as UI** (keep it): per-study HTML pages with `section.slide` blocks, a `shoot.py` per page for PNGs, a
`NOTES.md` beside each, `md2html.py` for anything in `.md` (drafts have `.html` twins, and there is `HANDOFF.html`),
private Claude artifacts for boards (four `.url` links to claude.ai), and `Storyboard.html` → `build_bluebeam.py` →
an editable 11×17 PDF. These pages are **generated, read-only, made for one question, disposable, and opened from a
link in chat.** That is the target pattern.

---

## 2. Current architecture map and pain points

```
                 ┌───────────────────────────────────────────────────────────┐
 Claude Code ──► │ design-process skill (SKILL.md 35 KB + 7 refs ~75 KB)      │  source: _skill-source/
 (terminal)      │ design-collaborator-roster skill                           │  packaged: *.skill (zip)
                 └──────────────┬────────────────────────────────────────────┘  installed: account upload (STALE)
                                │ writes
        ┌───────────────────────▼──────────────────────────┐
        │ Project/0_Spine/*.md (tables) + state.json        │◄── _UI/Project-Window.html (FS Access API, JS)
        │ Project/HANDOFF.md (224 KB, real session record)  │      spine-parse.js · audit.js (Node tests)
        │ Project/Tool-Learnings.md, Reviewer-Persona.md    │      Studios (Three.js/Chart.js CDN, 77–91 KB)
        │ Project/<phase>/<Study-YYYY-MM-DD>/               │      build-design-studio.js (Node merge)
        │    _scripts/*.py → *.html, _screenshots, NOTES    │
        │    _backup-YYYY-MM-DD/ copies                     │
        │ Project/_rhino-sandbox/NN_*.py (RhinoCode)        │
        └───────────┬────────────────────────┬──────────────┘
                    │ JSON (Massing-JSON)    │ model.json reports (Revit → Python)
        ┌───────────▼────────────────────────▼──────────────┐
        │ OUTSIDE repo: <Education>/RAIC 400/Revit/          │   _Export-Receivers/ (tool): Revit massing_to_revit,
        │   Dynamo/*.py (28) + *.dyn (33) + _tests (38 py)   │   Blender template/import — built for Studio
        │   README.md (1,105 lines), 18 backup dirs, no git  │   massing.json, unused by RAIC400 scripts
        └────────────────────────────────────────────────────┘
 ROOT docs: 21 .md files, ~516 KB (HANDOFF 998 lines; nine 2026-09-09/10 design docs; spec 34 KB)
```

### Pain points

| # | Pain point | Evidence | Severity |
|---|---|---|---|
| P1 | **The tool lives in project folders.** Reusable code was copied per study, never promoted. | 419 code files. Same-name modules: `build.py` ×22, `render.py` ×10, `geom.py` ×9, `build_page.py` ×8, `render_check.py` ×6, `shoot.py`/`shot.py` ×7, `svgkit`-family ×5 variants. Final deck imports the midterm exporter through `sys.path.insert` across folders. | High |
| P2 | **The best-engineered code isn't version-controlled.** | Revit/Dynamo has 28 scripts, 33 graphs, a mock-Revit API, mutant tests and `.dyn` generators (~30k lines) under `00_Education/.../RAIC 400/Revit`. `git rev-parse` finds no repo. Safety is 18 `_backup-*` folders. | High |
| P3 | **Copy-folder backups stand in for version control.** | 54 backup code files in the project (`_backup-2026-12-0x/`, `.pre-*.py`, `build_prompts.revD…revH6.py`, `plan-CA-<machine>.py` OneDrive conflict copies). 264 uncommitted changes since the 12-02 commit. | Medium |
| P4 | **The skill source drifts from what is installed.** | Installed account upload is the July version (1.7). There is no version string and no check. | High |
| P5 | **Hand-maintained state drifts.** | `state.json` frozen on 10-18 although `SKILL.md` says to update it every session. | Medium |
| P6 | **The spine format can't scale.** | Decision log 104 KB and OQs 51 KB as markdown tables. Parsers needed escaped-pipe and glyph handling (`spine-parse.js` splitRow). Nothing links a decision to the study that produced it. Tool-Learnings 12-17 says precedents and decisions were "separate records… never linked". | Medium |
| P7 | **Two language stacks.** | UI and tests are JS/Node. Every working script is Python (imports: shapely 357, json 155, PIL 109, numpy 80, playwright 50, rasterio 32, pymupdf 24, ezdxf 17, Rhino 16). Node isn't installed. | Medium |
| P8 | **The root is cluttered with design history.** | 21 root `.md` files (~516 KB): nine dated 2026-09-09/10 dream, fork and merge docs, plus `SKILL-patches.md`, `SESSION-HANDOFF-2026-08-27.md`, two strategy maps. Root `HANDOFF.md` is 998 lines and the project `HANDOFF.md` is 2,030 lines (224 KB). Neither fits in one read. | Medium |
| P9 | **Machine paths are hard-coded, and the repo is public.** | 35 tracked files contain the Windows account name. Scripts hard-code `C:\Users\<user>\OneDrive - <practice>\...\00_Education\...` and `C:/Windows/Fonts/bahnschrift.ttf`. An earlier student-ID leak was caught only by review (Tool-Learnings "Public repo hygiene"). | High (for colleagues) |
| P10 | **Receivers were built for a data flow that never happened.** | `_Export-Receivers` reads the Studio's `massing.json`. No RAIC400 script references it. The real interchange was ad-hoc Massing-JSON plus Revit `model.json` reports (66 scripts read `model.json`/Massing-JSON). | Medium |
| P11 | **The skill is centred on the Studio.** | `SKILL.md` "ALWAYS build in… Massing-Studio.html". `phase-3-massing.md` is 21 KB and mostly Studio. Revit route "parked" although it was the main route (Tool-Learnings fold-back #3). | Medium |

---

## 3. Target architecture: ranked options

### Principle
**Claude writes, Python builds, the browser shows, and the CAD apps model.** Every view is a generated, read-only HTML
file you reach by a link Claude prints at the end of each turn. Nothing in the browser writes back. To change
something, you say it in chat.

### Option A (recommended): skill-first, plus a Python toolkit and a generated Project Home
- **Kill** `Project-Window.html`, Massing/Test-Fit/Design Studio, `spine-parse.js`, `audit.js` and
  `build-design-studio.js`. Move them to `archive/ui-2026-09/` with a one-paragraph post-mortem. Drop Node.
- **Add `dpt`**, one pip-installable Python package with a CLI that Claude calls and you can call:
  - `dpt home`: writes `Project-Home.html` at the project root. It holds the current state (derived), the newest
    studies as thumbnail cards linking to their pages, blocking OQs, the last ~10 decisions, "changed since last
    session", and a link to every rendered spine doc. Claude regenerates it at session end and prints the link.
    It is the one page you bookmark.
  - `dpt render <file.md>`: md2html promoted. It covers any spine file, draft, HANDOFF, PLAN or NOTES, uses one house
    CSS and local fonts, and links back to Home.
  - `dpt page`, `dpt shoot`, `dpt bluebeam` and `dpt check` (see section 4).
- **Pros:** matches what worked. Python only. No server, no permissions, no install beyond Python. Read-only means no
  sync conflicts. Each piece is a small, testable function. Colleagues get value even if they never open Claude
  (they can open Home).
- **Cons:** no in-browser editing, though that is the point. Home is only as fresh as the last regeneration (a
  session-end rule, and `dpt home` is cheap).

### Option B: A, plus publishing Home and boards as private Claude artifacts
Keep A as the local truth. Add `dpt publish <page>` for pages meant for other people (boards, review packs, a
colleague's read-only Home). You already used artifacts for four boards.
- **Pros:** a shareable link without OneDrive sharing.
- **Cons:** content leaves the machine, so it needs the `dpt check` scan first (photos, names, IDs), and it depends
  on claude.ai. **Make it opt-in per page.**

### Option C: an Obsidian vault as the viewer
The spine in Markdown renders natively, and Dataview could build Home. `config.local.example.json` already has a
`vaultPath`.
- **Pros:** zero build for markdown, and you already live in Obsidian.
- **Cons:** colleagues don't have it, it can't show the generated HTML pages well, and it adds a third tool. Worth
  it for you personally as a **mirror**, not as the design.

### Option D: a local app (Streamlit, a Python localhost server, or Tauri/Electron)
- **Pros:** live editing and richer interaction.
- **Cons:** it repeats every failure in section 1 (a second writer, a launcher, ports under managed IT, an install).
  **Not recommended** until A has run through a whole project and a specific interaction need has been named.

### Option E: fix the Project Window
Lowest rank. Fixing polish doesn't fix 1.1 to 1.3.

### Data-model changes (apply to any option; ranked)
1. **Make the Study a first-class entity.** Every dated folder gets a `NOTES.md` with a short YAML frontmatter:
   ```yaml
   study: Lodge-Corridor-Roofs
   phase: massing            # or concept / site / presentation ...
   date: 2026-11-20
   status: exploring | picked | superseded | parked
   supersedes: [Lodge-Corridor-Options-2026-11-20]
   decisions: [D-142]        # back-links into the log
   drivers: [Blur, Waypost]
   precedents: [Steilneset]  # the precedent → move trace jurors asked for (R71/R72)
   page: Lodge-Corridor-Roofs.html
   hero: _screenshots/01.png
   ```
   Standard layout: `NOTES.md`, `_scripts/`, `<Page>.html`, `_screenshots/`, `data/`. No `_backup-*` folders. Home,
   the phase index and the precedent → move trace are all derived from these headers. This also settles
   "phase docs as indexes" (Tool-Learnings): the phase doc becomes generated.
2. **Change the decision log and OQs from giant tables to one heading per entry.** For example,
   `### D-142 · 2026-11-30 · Hall F replaces rev E zones`, followed by `why:`, `study:`, `supersedes:` and
   `status:` lines. The format diffs cleanly, reads well when rendered, parses with no pipe-escaping, and gives
   entries IDs. Use a one-off migration script for RAIC400 as the test case. Add `defer-to-DD` as an OQ status
   (Tool-Learnings 11-28).
3. **Derive `state.json`; never hand-write it.** `dpt status` computes it from studies, the drivers lock and the log.
   If a field can't be derived, it doesn't belong.
4. **Give the interchange a schema.** Version the massing/zone JSON that goes into Revit and the `model.json` that
   comes out of Revit (`schema: 1`). Include an explicit per-element height rule and file-level `supersedes`, both
   already learned on 11-30, and roof faces rather than bounding boxes (11-28). Retire `massing.json`, or redefine
   it as this schema.
5. **Roll the HANDOFF files over.** `HANDOFF.md` holds the current state and the last 3 sessions (under about 150
   lines). Older entries move to `handoff/YYYY-MM.md`. The same rule applies to the tool's root HANDOFF.

### Target repo layout (public tool repo; projects elsewhere)
```
design-helper/
  README.md  SETUP.md  CHANGELOG.md  GLOSSARY.md  HANDOFF.md (short)
  skill/design-process/ SKILL.md (router, <12 KB) + references/ (phase files + concept, presentation,
                        study-conventions, revit-route, review-intake)
  skill/design-collaborator-roster/
  dpt/                  python package: render, home, page (templates + woff2 fonts), shoot, bluebeam,
                        draw (svg kit), geo (shapely helpers), site/, revit/ (mock API, dyn builder,
                        interchange schema, elevations), rhino/, markup/, check/
  dynamo/               generic wrapper graphs produced by dpt.revit.build_dyn
  receivers/blender/    (keep; re-point at the interchange schema)
  templates/project/    spine (new formats), Study template, Project-Home shell, config.local.example.json
  examples/sample-project/  small, synthetic, sanitized (replaces Nonimuss/RAIC400 in the repo)
  tests/                pytest; fixtures from the sample project
  archive/              2026-09 UI, Studios, dream docs
```
Projects live in their own folders, for example `OneDrive/.../Projects/<name>/`. Each can have an optional
**private** git repo or none, but never the public one. This removes the per-project `.gitignore` exceptions and
most of the leak surface in P9.

---

## 4. RAIC400 scripts to promote, and the testing and packaging approach

### 4.1 Inventory (counted 2026-12-17)
- In the project: **419** code files (`.py/.js/.ps1/.dyn`). By folder: 3_Massing 169, 7_Presentation 74, 2_Site 73,
  4_Space-Planning 62, _rhino-sandbox 32, 1_Precedents 5, 0_Spine 2, 5_Materiality 2. **54** are backup copies.
  About 84k lines excluding backups.
- Outside the repo (`<Education>/RAIC 400/Revit`): 28 Dynamo `.py` (~16.9k lines), 33 `.dyn`, 38 test and mock
  files (~13.6k lines), a 1,105-line README, and 18 backup dirs.
- Generated pages: 101 `.html`, 15 `NOTES.md`.

### 4.2 Promotion list (ranked by proven reuse × colleague value)

**Tier 1: promote first.** Each has shown reuse, each is small, and each is independent of the design.

| # | Module | From | Evidence of reuse |
|---|---|---|---|
| 1 | `dpt render` (md → HTML) | `0_Spine/_scripts/md2html.py` (97 lines, stdlib) | Drafts and HANDOFF have `.html` twins. Tool-Learnings 11-03 asks for exactly this. |
| 2 | `dpt shoot` (page → PNG per `section.slide`) | `shoot.py`/`shot.py`/`render_check.py`, 13 copies of 9–22 lines | Used for every study page and the deck. |
| 3 | `dpt bluebeam` (HTML deck → editable 11×17 PDF) | `Midterm…/build_bluebeam.py` (246) + `Final…/build_bluebeam.py` (134, imports the former) | Used twice. Tool-Learnings: "make it a standard last step". Gotchas are already documented. |
| 4 | `dpt page` (study page template + house CSS + local woff2) | `build_page.py` ×8, `template.html` ×4, `Narrative/fonts` | Every study. Font-CDN failure 11-01. |
| 5 | `dpt.revit` mock API + `.dyn` builder + test runner | `_tests/mockrevit.py`, `mock_*.py`, `build_*_dyn.py`, `run_*_tests.py` | Caught real bugs (supersede gap, CRLF IES, rule drift). **Highest loss risk: no git.** |
| 6 | `dpt.interchange` (schema + model-report reader) | `export_revit*.py` ×4, `*_json.py`, readers of `model.json` (66 scripts) | Every Revit round. |
| 7 | `dpt check` (public-safety scan) | new; the rules come from `.gitignore` notes | Student ID, photos, claude.ai links, user paths. |

**Tier 2: promote after a refactor.** These need parameterising.

| # | Module | From | Note |
|---|---|---|---|
| 8 | `dpt.draw` (SVG plan/section/axo kit, line-weight house style) | `svgkit/svgbase/svglib/svgu/svgk`, `geom.py` ×9 | Merge 5 variants. Add snapshot tests. |
| 9 | `dpt.site` (layer-series analysis on one base, DTM, sun, walk rings, 3D drape) | `analysis-2026-10-21/` (sheet_01–14, base, rast_util, sun), `greater-site/gs_*`, `site-3d/s3_*`, `make_slide_maps`, `site_dxf` | The most valuable to colleagues, but it is Calgary/EPSG:3776 specific. Make the frame, sources and bbox config. Keep data caches out of git. |
| 10 | `dpt.markup` (Bluebeam ink → site metres) | `extract.py` ×6 | Fold-back candidate. Register through sheet viewports. |
| 11 | `dpt.revit.elevations` (DXF + Realistic/Consistent-Colors PDF → presentation elevation) | `Elevations-2026-12-08/_scripts` | Documented gotchas (glass saturation, overlay check). |
| 12 | `dpt photos` (EXIF/GPS onto plan, contact sheets) | `site-walk-2026-10-17/_scripts`, `contact.py` ×2 | Strip GPS before anything public. |
| 13 | `dpt sweep` (concept-word rename across layers with keep-rules) | Tool-Learnings 10-29 | Small. Grep plus a report. |

**Tier 3: leave as project code**, cited as worked examples in `references/`. This covers the design-specific
generators (Lodge corridor A–D, roofs 1–4, structure revD/E, dissolve, DD-plan `rooms/seeds/strokes`, porte-cochère),
the vignette prompt builder (ChatGPT-specific; memory says to drop the other tools), and the numbered
`_rhino-sandbox` scripts. Promote only the RhinoCode pipe *pattern*.

### 4.3 Testing
- **pytest** under `tests/`, with a small synthetic `examples/sample-project` as the fixture. It replaces the missing
  `testproj/`.
  - Golden-file tests for `render`/`page`/`home`, comparing HTML after normalisation.
  - Snapshot tests for `draw`.
  - Ported mock-Revit suites, keeping the **mutant-anchor** rule (12-04) and the "redirect every machine path" rule
    (12-04).
  - A **network-blocked render** test so fonts can't fall back silently.
- **Script contract** for anything Claude writes into a study (encoded in `references/study-conventions.md`):
  - `_scripts/` from the first run, never the scratchpad.
  - Paths come from `config.local.json` or the arguments, never literals.
  - A `--check` mode that writes a PNG.
  - One change per round when the unknown is the host app's behaviour.
- **CI:** GitHub Actions `windows-latest` on the public repo runs pytest and `dpt check` on every push. A pre-commit
  hook runs `dpt check` locally.
- **"Print the real artefact" rule:** tests check outputs, not only verdicts (the CRLF IES lesson).

### 4.4 Packaging and distribution
- `pyproject.toml`. The core has few dependencies (`render`/`home` need only the stdlib). Optional extras:
  `[pages]` (playwright, pymupdf, Pillow), `[site]` (shapely, numpy, rasterio, pyproj, contourpy), `[cad]` (ezdxf).
  Install per user with `pip install -e .[pages]` or with `uv` (no admin rights). On this machine `python` resolves
  to the **Microsoft Store alias (3.14)**. Check with IT before standardising on it.
- **Playwright:** launch with `channel="msedge"` to use the installed Edge, not a downloaded Chromium. That avoids
  the browser download that managed IT may block. Verify on a colleague's machine.
- **Skill:** a `dpt skill build` command zips `skill/` into `.skill` and stamps a `version:` line in `SKILL.md`.
  `dpt doctor` compares the installed copy with the source and warns on mismatch, which fixes P4. Consider shipping the
  skill as a **Claude Code plugin from the repo** so updates are one command instead of re-uploading. Confirm the
  current plugin and marketplace mechanics before committing to it.
- **Version control for projects:** replace `_backup-*` with commits. `dpt snapshot "msg"` commits to the project's
  *private* repo. Git inside OneDrive works but can sync-conflict, as the `plan-CA-<machine>.py` copies show. Commit
  from one machine at a time, or keep `.git` outside OneDrive with `--separate-git-dir`.

### 4.5 Skill restructure (software view only; others cover content)
- Cut `SKILL.md` down to a router of about 10–12 KB: run order, spine rules, and when to load each reference.
- Move the Studio material to `archive/`.
- Un-park the Revit route as `references/revit-route.md`.
- Add `study-conventions.md` (folder contract, page and shoot, NOTES header, session-end routine: update NOTES,
  log, `dpt home`, print links, offer a commit).

---

## 5. Colleague readiness

**Setup (target: under 30 minutes, no admin rights)**
1. A local project folder under OneDrive. **Never a network drive or a drive root.** `dpt init` refuses those paths
   with the practice's wording.
2. Per-user Python and `pip install design-helper[pages]` (or `uv tool install`).
3. Claude Code with the skill installed. `dpt doctor` checks the Python version, Edge, the skill version and that the
   project is not on a network or OneDrive-root path.
4. `dpt init "<Project>"` copies the template, writes `config.local.json` (Revit/Rhino folders, CRS, units) and opens
   an empty `Project-Home.html`.

**Onboarding**
- A one-page `SETUP.md` and a "first hour" walkthrough on the sample project. Explain what Claude will ask you, where
  outputs appear (Home), and how to say "log only" versus "go".
- Name things by what the designer sees, not internal run names (Tool-Learnings 12-04 jargon note).
- Defaults that colleagues need to know exist:
  - intake logs, it doesn't act;
  - dream, then converge, with an approval checklist;
  - coursework mode versus practice mode.

**Privacy and the public repo**
- **Projects never go in the public repo.** That includes academic ones: replace them with the synthetic sample.
  This one rule removes the `.gitignore` exceptions for both projects and most leak paths.
- `dpt check`, run in pre-commit, CI and before `dpt publish`, scans for:
  - absolute user paths (35 tracked files today);
  - the practice's name and any entry from the local reviewer-name key (read from `_private/` *by the script only*,
    never committed);
  - student and staff IDs;
  - image EXIF GPS;
  - `claude.ai` artifact links;
  - images without a credit or licence line.
- Make reviewer labels a convention in the templates (`Reviewer #n`, role words).
- Real client work at the practice: confidentiality rules apply on top of this (generic role terms), and should be
  enforced by the same scanner's name list.
- **Before the repo is used by colleagues, run a one-time history scrub or a fresh public repo.** Earlier commits
  hold paths and had a student-ID incident. Fixing the files alone doesn't clean history.

**Support burden**
Colleagues won't debug Dynamo CPython3 or Playwright. Ship every Revit step as a pre-wired `.dyn` with string inputs,
a Run toggle and a Watch output (the pattern that worked). Ship every page with a "Regenerate" instruction Claude can
run.

---

## 6. Open questions for Ben

1. **Kill the UI outright?** Is there anything in the Project Window or the Studios you'd miss? For example the
   live cap meter for an early box-massing project, or the drivers-lock visual. If yes, should it come back as a
   *generated* Home widget or a study page, rather than an app?
2. **Which skill version was actually running?** Did RAIC400 sessions load the account-uploaded skill (July-era) or
   read `_skill-source` directly? This decides whether some "skill rules didn't hold" lessons were rules Claude never
   saw.
3. **Home page contents.** What would you look at first on Monday morning? My proposal: newest studies, blocking
   OQs, last decisions, "changed since last session", deliverables due. Would you open it from a link in chat, or
   pin it in the browser?
4. **Where does the Revit/Dynamo work live from now on?** OK to move the generic parts (mock API, dyn builder,
   interchange, runner) into the public tool repo and keep project graphs with the project?
5. **Projects out of the public repo.** OK to remove Nonimuss and RAIC400 from `design-helper` (and scrub history),
   keeping them in private repos or none?
6. **Spine format migration.** OK to move the decision log and OQs to heading-per-entry with IDs, with a one-off
   migration of RAIC400's 104 KB log as the test case?
7. **Obsidian mirror.** Do you want the spine and Home mirrored into your vault for your own use, or keep the vault
   separate?
8. **Colleague pilot.** Who is the first colleague, and on what? Real practice work changes the privacy and
   tooling bar (Revit version, IT-approved Python, whether Playwright and Edge are allowed).
9. **Artifacts for sharing (Option B).** Are private Claude artifacts acceptable at the practice for sharing review
   pages, or should sharing stay on OneDrive?
10. **Second-stack appetite.** Agree to drop Node/JS tooling entirely (Python only), keeping only the
    vanilla JS inside generated pages?
