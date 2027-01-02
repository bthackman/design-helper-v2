# Spatial Studio · development preview

Open studio.html locally, select a project and go to **Spatial Studio → New study**. To try it without entering dimensions, use Weather Court. A blank project needs blocks under Site & massing.

1. Write a question. Rotate a model or use the arrow buttons. The comparison uses a shared projection. On a narrow screen use the option names to switch views.
2. Give a first impression before revealing the dimensions, or select **Production** to skip the interview. Check warnings separately. **Adopt** changes the selected scheme. Looking at an alternative does not.
3. Save the camera. In **Section & trace**, set the direction and offset. Select two edges to measure parallel to the section. Save ink before changing the cut. Historical sections with changed geometry open as frozen views.
4. Under **Move a face**, choose a block and the face to move. A positive distance in mm moves inward. Compare the proposed change, check contacts, then apply or fork. Undo is available while the recorded design still matches.
5. Record a next test. Save the handoff and then **Export all projects**. The HTML copy holds the work. The Markdown file is a summary. To resume, select the project and choose **Process → Resume**.

Workspace copies include study notes, sources and Spatial Studio trial fields. Use a separate reviewed client export for external delivery.

## Scope by work package

| Package | Available in this preview | Remaining verification or work |
| --- | --- | --- |
| SS01 | Project-specific studies, notes, saved alternatives and resume | Larger project trials and study management |
| SS02 | Linked SVG massing, mobile switch, zoom, orbit, site toggle, saved views | Approximate depth sorting. No mesh import, perspective orbit or device benchmark |
| SS03 | Horizontal rectangular plates at block bases. Exclude a plate without removing its mass. Projected footprint and included areas are distinct | Split rectangles for a void. Independent polygon plates, roof slopes, construction thickness and jurisdictional definitions are outside this preview |
| SS04 | Per-field sources, status, lock reason, stale evidence and required plan contact | No automated evidence verification. Contact is a common edge at the same level and cannot prove a usable route |
| SS05 | Face preview, option branch, guarded undo and import protection | Legacy direct fields still edit in place. No free-form language interpreter or general edit history |
| SS06 | Orthogonal cuts, draggable offset, cut plane, edge measurements, vector ink and frozen snapshots | No arbitrary cutting plane, associative dimension chains or automatic trace reprojection |
| SS07 | First look, independent repeat answers, production shortcut, decision Markdown | No built-in audio capture or external critic service |
| SS08 | Reversible observer, field of view, indicative perspective and segment-box intersections | Opaque masses only. No openings, route simulation or daylight assessment |
| SS09 | Two scale anchors, source conflict check and fork-only recess proposal | The 5% discrepancy threshold is a study heuristic. No automatic reconstruction from imagery |
| SS10 | Per-face colours, sample notes, clay override and directional shading | No physical textures, geolocated sun or external render verification |
| SS11 | Downloadable preliminary diagrams with floor plans, current section, observer, figures and dependency flags | Reissue as a set. No scaled print certification, automatic pinning or selective rebuild |
| SS12 | Fixed paired south fins at 0, 300 and 600 mm, with parent checks | Single built-in study. Further tools and another project trial needed |
| SS13 | One-block intent file and returned JSON checks for identifiers, origin, dimensions, level and revision | File comparison only. Verify live creation, idempotence and reversal on a disposable Revit copy |
| SS14 | Markdown handoff, manual trial fields and reopen test | Independent agent trial only. Measure learning and time with a human designer |

## Data and verification

Projects keep their original scheme IDs. Dimensions schema 1 remains readable. Schema 2 adds block base elevation z in the file length units, optional use, basis (omit excludes the plate) and an optional fin anchor. Internally coordinates are metres east and south from the NW origin. Old files default to zero base. Coplanar rectangles count once. The projected envelope includes excluded masses. Stacked-room containment stays unresolved without level assignments. Always retain the complete project export alongside dimension files.

The one-block exchange uses a model copy with the chosen reference level at Studio Z = 0. The insertion is at the NW corner. East is positive, south becomes negative north, and lengths are integer millimetres. Return the header and baseDigest, with a model uniqueId and measured values for the requested block. A matching file alone cannot demonstrate that the model was changed or restored.

From the repository root run the following checks with Python, Playwright and Chromium. Set CHROMIUM_PATH to a local Chromium executable if needed.

~~~sh
python -m unittest discover -s v3
python v3/checks/test_browser.py
python v3/checks/spatial_trial.py
~~~

The trial exercises project switching, first reading, equal camera projection, a narrow viewport, area totals, import protection, a reversible edit, section recall, an observer, conflicting scales, finish changes, study output, fin comparisons, simulated model return and portable reopen. Use only synthetic data in repository checks.
