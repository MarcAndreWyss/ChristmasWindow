from common import *
# Fixed seed and virtual clock; compare rendered SVG state, not source text.
from playwright.sync_api import sync_playwright

def capture(path):
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or None,args=['--no-sandbox'])
        try:
            page=b.new_page(viewport={'width':1440,'height':900}); errors=[]
            page.on('pageerror',lambda e:errors.append(str(e)))
            page.clock.install(); page.clock.pause_at(page.evaluate('Date.now()')+1000)
            page.set_content(path.read_text(encoding="utf-8").replace("selectRandomSource(new URLSearchParams(window.location.search).get('seed'))", "selectRandomSource('12345')"), wait_until="domcontentloaded"); click(page,'windowReset')
            states=[]
            for duration in [100,400,1000,2000]:
                page.clock.run_for(duration)
                states.append(page.locator('#holyFamilyLayer, #foregroundWalkingLayer, #distantWalkingLayer, #angelLayer').evaluate_all('(els)=>els.map(e=>e.innerHTML)'))
            assert states[0]!=states[-1], 'No motion'
            assert not errors,errors
            assert not page.locator('svg [transform]').evaluate_all('(els)=>els.some(e=>/NaN|Infinity/.test(e.getAttribute("transform")))')
            return states
        finally:b.close()
if __name__=='__main__':
    actual=capture(APP)
    failed=[]
    for ref in [REF,ROOT/'reference/christmas-window-v1.48.14.12.html']:
        if actual!=capture(ref):
            failed.append(ref.name); print("Rendered state differs",ref.name); continue
        print('Rendered SVG states match',ref.name)
    assert not failed, failed
