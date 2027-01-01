import os
from playwright.sync_api import sync_playwright
from pathlib import Path
import json,sys
pw=sync_playwright().start()
browser=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'))
errors=[]
def new(file,width=1280):
 p=browser.new_page(viewport={'width':width,'height':900},has_touch=True,is_mobile=width<500,accept_downloads=True)
 p.set_default_timeout(8000)
 p.on('pageerror',lambda e:errors.append(str(e)))
 p.route('https://local.test/**',lambda r:r.fulfill(content_type='text/html',body=Path(file).read_text()))
 p.goto('https://local.test/');return p
