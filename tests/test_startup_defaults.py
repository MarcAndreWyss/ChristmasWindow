from common import *

with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or None, args=['--no-sandbox'])
    try:
        page = b.new_page()
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.goto(APP.resolve().as_uri() + '?runtimeDiagnostics=1')
        assert not page.locator('#perfOn').is_checked()
        assert not page.locator('#enableBitmapCache').is_checked()
        assert page.evaluate('window.__cwRuntimeDiagnostics.performance()') == {'enabled': False, 'sample_count': 0}
        assert page.evaluate('window.__cwRuntimeDiagnostics.cache().phase') == 'bitmap_original'
        assert page.evaluate('window.__cwRuntimeDiagnostics.cache().size') == 0
        page.wait_for_timeout(1200)
        assert page.evaluate('window.__cwRuntimeDiagnostics.performance()') == {'enabled': False, 'sample_count': 0}
        assert page.evaluate('window.__cwRuntimeDiagnostics.cache().size') == 0
        assert not errors, errors
    finally:
        b.close()
print('Startup defaults verified: recording off, original SVG active')
