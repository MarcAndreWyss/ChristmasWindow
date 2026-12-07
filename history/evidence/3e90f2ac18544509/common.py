from pathlib import Path
import re, os
from contextlib import contextmanager
from playwright.sync_api import sync_playwright
ROOT = Path(__file__).resolve().parents[1]
APP = Path(os.environ.get('CW_APP', ROOT / 'christmas-window-v1.48.14.12.html'))
REF = Path(os.environ.get('CW_REF', ROOT / 'reference/christmas-window-v1.48.14.5.html'))
def script(path):
    return re.search(r'<script>(.*?)</script\s*>', path.read_text(encoding='utf-8'), re.S).group(1)
@contextmanager
def browser(path=APP, viewport=None):
    with sync_playwright() as p:
        exe = os.environ.get('CHROMIUM_PATH')
        b = p.chromium.launch(executable_path=exe or None, args=['--no-sandbox'])
        try:
            page = b.new_page(viewport=viewport or {'width':1440,'height':900})
            errors=[]
            page.on('pageerror', lambda e: errors.append(str(e)))
            page.on('console', lambda m: errors.append(m.text) if m.type=='error' else None)
            page.set_content(path.read_text(encoding="utf-8")); page.wait_for_timeout(700)
            yield page
            assert not errors, errors
        finally: b.close()
def click(page,id): page.locator('#'+id).evaluate('(e)=>e.click()')
def change(page,id,value):
    page.locator('#'+id).evaluate('(e,v)=>{e.value=v;e.dispatchEvent(new Event("change",{bubbles:true}));e.dispatchEvent(new Event("input",{bubbles:true}))}',value)
