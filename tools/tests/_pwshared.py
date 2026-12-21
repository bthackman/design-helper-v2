"""One headless Chromium per test process, shared by every test module (Playwright's sync API can only be
started once per process, so a second module starting its own made its browser tests skip)."""
import atexit

browser = None
error = None
try:
    from playwright.sync_api import sync_playwright
    _pw = sync_playwright().start()
    browser = _pw.chromium.launch()

    @atexit.register
    def _close():
        try:
            browser.close()
            _pw.stop()
        except Exception:  # noqa: BLE001
            pass
except Exception as e:  # noqa: BLE001
    error = e
