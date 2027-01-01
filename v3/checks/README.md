# Run the checks

Run from the repository root on branch `v3-studio`. Use Python 3.12 in a virtual environment and Node 24. The browser scripts use Chromium. Set CHROMIUM_PATH to an existing executable to skip the browser install.

```sh
python -m pip install -r v3/requirements-wp02.txt playwright==1.62.0
python -m playwright install chromium
python -m unittest discover -s v3
python v3/dorms.py "$(mktemp -d)/sample"
node v3/check-bay.cjs
(cd v3/hosted && node store-test.mjs)
cd v3/checks
node regress.cjs
python trial.py
python recovery.py
python repeat.py
python verify9.py
python test_browser.py
```

Run the scripts in order. They exercise synthetic designs, revision mismatches, recovery, repeated tasks, print comparisons and desktop and mobile layouts. Generated evidence stays local. The helper pilot.py launches the browser.

`test_browser.py` covers the Studio's saving and delivery: refresh in a local file, two tabs, revisions, note edits, duplicate and delete, saved versions with many images, the dimensions file and the client export. Run one group with `python test_browser.py TwoTabs`. Set `STUDIO` to a different HTML file to test another build. Release 9 fails the refresh, two-tab, revision and note tests.

## Local and hosted use

Open v3/studio.html directly for the portable workflow. Keep private exports outside the checkout. Workspace text is kept in localStorage and images in IndexedDB, separately for each browser and address. An exported copy has its own storage.

Named server versions require a separate private host. Serve the HTML at the root and route /api/studies to archive(request, db) in v3/hosted/store.ts with a D1 database initialized using both included SQL files. A host set up before Release 10 needs `0001_studio_images.sql` and the new store.ts to keep images beside its versions. Until then the Studio sends images inside a version while they fit in 1.4 MB, and says so when they stay in the browser. Only expose it behind a trusted authentication layer that removes incoming identity headers and sets the verified user ID itself. The SQLite test substitutes an in-memory database. Browser checks simulate the API. No live account or deployment is required.
