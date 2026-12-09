from common import *
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or None,args=['--no-sandbox'])
    try:
        context = b.new_context(offline=True,service_workers='block')
        requests,errors = [],[]
        def block(route):
            requests.append(route.request.url)
            route.abort()
        context.route(re.compile(r'^(https?|wss?)://'),block)
        page = context.new_page()
        page.on('pageerror',lambda e: errors.append(str(e)))
        page.on('console',lambda m: errors.append(m.text) if m.type=='error' else None)
        page.goto(APP.resolve().as_uri(),wait_until='load')
        assert 'Christmas Window' in page.title()
        assert page.locator('#holyFamilyLayer').count()==1
        assert not page.locator('#perfOn').is_checked()
        assert not page.locator('#enableBitmapCache').is_checked()
        change(page,'uiLanguage','de-CH')
        assert page.locator('html').get_attribute('lang')=='de-CH'
        initial=page.locator('#windowPause').inner_text()
        click(page,'windowPause')
        assert page.locator('#windowPause').inner_text()!=initial
        click(page,'windowPause')
        page.wait_for_timeout(700)
        assert not requests, requests
        assert not errors, errors
    finally: b.close()
print('Offline file navigation passed')
