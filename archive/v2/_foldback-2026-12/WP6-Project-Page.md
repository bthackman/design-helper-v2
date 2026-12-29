# WP6 Project page: plan for review (2026-12-21)

Status: **approved by Ben 12-21 (section 7 items accepted as proposed). Nothing built yet.**

## 1. Why, and what changed

Ben, 12-21: Current Design was meant to be **one tab inside a larger project page**, not the whole page. The goal is a
project UI that tracks designs, decisions, open questions and drivers. This brings deferred package DWP1 (the Record page)
forward by Ben's decision, and adds it as WP6 after WP5.

Decisions already made (12-21):

| # | Decision | Answer |
|---|---|---|
| W1 | Editing | **Read-only.** Chat stays the only writer. Each item has a "copy ask" button that puts a ready prompt on the clipboard (e.g. `Resolve OQ-14: …`). |
| W2 | First-build tabs | Quick view, Phases, Decisions, Open questions, Drivers + brief |
| W3 | Process | Plan first, build after approval |
| W4 | RAIC400 gate dates | Replay mapping in a `gates:` block in `current.yaml` (G1 10-15, G2 10-21, G3 11-02, G4 12-08, G5 12-14) |
| W5 | Thumbnails | First image in the study folder, else a cached one-off `shoot.py` screenshot in `_project/thumbs/` |
| W6 | Board shortcuts | "Boards" strip in the header linking the project's `.url` boards; page stays in the private project folder |

## 2. What v1 got wrong, and the v2 answer

From `archive/README.md` (post-mortem) and Ben's verdict: "never felt friendly enough or easy to use - mostly just became a
record of information."

| v1 failure | v2 rule |
|---|---|
| Folder picker every session; needed Node | `tools/project.py` (stdlib Python, like `current.py`) writes one static `Project.html`. Double-click, works offline. |
| A second writer competing with chat | Read-only. Copy-ask buttons hand the action back to chat. |
| `state.json` froze on 10-18 | No status file. Everything is derived from the files on each build. Header shows build time and warns if any source file is newer. |
| Could not see the ~100 HTML study pages | The Phases tab is built from the study folders and links every study page. |
| Spine tables of 50-100 KB unreadable in a panel | Search, filters, newest first, resolved items folded. Full text one click away, never dumped. |
| Polished on a pilot, frozen before use | Built and tested on RAIC400's real files from the first session; changes follow Ben's use. |

## 3. Data sources (RAIC400, measured 12-21)

| Source | RAIC400 today | v2 format | Parser must handle |
|---|---|---|---|
| `0_Spine/02_Decision-Log.md` | 110 table rows, 104 KB | `### D-n · date · title` headings | **Both** (v1 table and v2 headings) |
| `0_Spine/03_Open-Questions.md` | 99 table rows, 51 KB, mostly resolved (`~~strike~~ RESOLVED`) | `### OQ-n · raised date · question` + `status:` / `next:` | Both; resolved = struck-through or `status: resolved` |
| `0_Spine/01_Design-Drivers.md` | Driver table | Same file | Table rows → cards |
| `0_Spine/00_Brief.md` | 47 KB | Frame block at top + version header | Frame block and `brief: v0.x` line only |
| Study folders (`1_` … `7_`) | ~136 HTML pages, 15 `NOTES.md` (no front matter yet) | `NOTES.md` front matter: phase, date, status | Front matter if present, else folder-name date (`Name-YYYY-MM-DD`), else newest file date |
| Current Design | `current.yaml`, 4 slots, 21 versions | Same | Reuse `current.py`'s page as the Quick view tab |

Phase of a study: front matter `phase:` if present, else the folder default below.

| Folder | Default phase (v2 step) |
|---|---|
| `0_Spine`, `_drafts` | Frame / Brief |
| `1_Precedents` | By precedent window (PW1-PW6) if tagged, else "Precedents" group shown in every phase it is linked from |
| `2_Site` | Context |
| `3_Massing` | Concept until G2, Schematic after (by study date vs G2 date) |
| `4_Space-Planning` | Schematic |
| `5_Materiality` | Resolution |
| `6_Video`, `7_Presentation` | Story |

## 4. The page

One file, `Project.html`, at the project root. Tabs across the top; the URL hash keeps the open tab (`#decisions`).

1. **Quick view.** The Current Design page as it is now (slots, arrows, stale marks). No change to `current.py`'s output;
   `project.py` embeds it.
2. **Phases.** A rail: Frame → Brief → Context → Concept → Schematic → Resolution → Story → Close-out. Per phase:
   - gate chip (G1-G5): date passed, or "not yet";
   - study cards, newest first: title, date, status, thumbnail, link to the study page, the NOTES question line;
   - the decisions and open questions raised in that phase (counts, click through to the filtered tab).
3. **Decisions.** Newest first; search box; filter by phase and date range; each entry shows decision, rationale,
   rejected alternatives (folded). Copy-ask: "Revisit D-n because …".
4. **Open questions.** Open on top with "blocks" and "next"; resolved folded with the resolution date. Copy-ask:
   "Resolve OQ-n: …".
5. **Drivers + brief.** Driver cards (name, test, origin); brief version and Frame block; link to the full brief.

Style: the Current Design page's look, so the tabs feel like one tool. System fonts, no CDN.

## 5. When it rebuilds

- `current.py` already regenerates Current Design on every promote; it will also call `project.py`.
- The session-end step in `study-conventions.md` gets one line: rebuild the Project page.
- Ben can run `python tools/project.py <project>` any time. A build takes seconds.

## 6. Tests (`tools/tests/test_project.py`, Playwright, network blocked)

1. Opens from `file://` offline with zero console errors.
2. Counts match the files: decisions = entries parsed (RAIC400: 110), open questions open/resolved = rows parsed (99 total).
3. Every study link resolves to an existing file.
4. A v2-format log and OQ file (fixture) parse the same as the v1 tables.
5. The stale warning appears when a source file is touched after the build.
6. Real use: Ben opens RAIC400's page and finds (a) the newest massing study, (b) why a decision was made, (c) what is
   still open, each in under 30 seconds.

## 7. Open items for Ben (all accepted as proposed 12-21: W4-W6)

- **Gate dates for RAIC400.** It has no gate pages. Proposal: take the WP5 replay mapping (G1 10-15, G2 10-21, G3 11-02,
  G4 12-08, G5 12-14) into a small `gates:` block in `current.yaml`. New projects get gate dates from their gate pages.
- **Thumbnails.** Proposal: first image in the study folder; if none, a cached screenshot of the study page (`shoot.py`,
  one-off per study, saved to `_project/thumbs/`).
- **Board shortcuts** (`.url` files at the project root: Client Discovery Board, Precedent Study Board, Site Search
  Scorecard). Proposal: a "Boards" strip in the header linking them. They are private artifact links, so the page stays
  in the private project folder, never the public repo.

## 8. Effort and order

About 2-3 sessions: (1) parsers + Decisions + Open questions + Drivers on RAIC400, tests 1-4; (2) Phases tab, thumbnails,
copy-ask, rebuild hook, tests 5-6; (3) fixes from Ben's use. Fold-Back-Plan K gets a WP6 row and DWP1 is marked "pulled
forward 12-21 (Ben)" once this plan is approved.
