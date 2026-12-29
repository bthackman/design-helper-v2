# Reproduce Release 9 checks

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
```

Run the scripts in order. They exercise synthetic designs, revision mismatches, recovery, repeated tasks, print comparisons and desktop and mobile layouts. Generated evidence stays local. The helper pilot.py launches the browser.

## Local and hosted use

Open v3/studio.html directly for the portable workflow. Keep private exports outside the checkout. Local browser storage depends on the browser and origin.

Named server versions require a separate private host. Serve the HTML at the root and route /api/studies to archive(request, db) in v3/hosted/store.ts with a D1 database initialized using the included SQL. Only expose it behind a trusted authentication layer that removes incoming identity headers and sets the verified user ID itself. The SQLite test substitutes an in-memory database. Browser checks simulate the API. No live account or deployment is required.
