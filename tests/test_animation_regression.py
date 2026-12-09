from common import *
from xml.etree import ElementTree as ET

LAYERS = ['holyFamilyLayer', 'foregroundWalkingLayer', 'distantWalkingLayer', 'angelLayer', 'grazingAnimalLayer']
CLOCK = '''<script>
let testTime = 0, pendingFrames = new Map(), frameId = 0;
Object.defineProperty(performance, 'now', {value: () => testTime});
window.requestAnimationFrame = cb => { pendingFrames.set(++frameId, cb); return frameId; };
window.cancelAnimationFrame = id => pendingFrames.delete(id);
window.testStep = time => { testTime = time; const batch = [...pendingFrames.values()]; pendingFrames.clear(); batch.forEach(cb => cb(time)); };
</script>'''

def capture(browser, path):
    page = browser.new_page(viewport={'width':1440,'height':900})
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    try:
        html = path.read_text(encoding='utf-8')
        seed = "selectRandomSource(new URLSearchParams(window.location.search).get('seed'))"
        assert html.count(seed) == 1
        html = html.replace(seed, "selectRandomSource('12345')").replace('<script>', CLOCK+'<script>', 1)
        page.set_content(html, wait_until='domcontentloaded')
        states = page.evaluate('''layers => { const states=[]; for(let i=1;i<=210;i++){window.testStep(i*1000/60); if([6,30,90,210].includes(i)) states.push(layers.map(id=>document.getElementById(id).outerHTML));} return states; }''', LAYERS)
        assert states[0] != states[-1], 'No motion'
        assert not errors, errors
        assert not page.locator('svg [transform]').evaluate_all('(els)=>els.some(e=>/NaN|Infinity/.test(e.getAttribute("transform")))')
        return states
    finally:
        page.close()

def compare(a,b,label):
    assert len(a) == len(b) == 4, "Unexpected frame count"
    assert all(len(frame) == len(LAYERS) for frame in [*a, *b]), "Unexpected layer count"
    for frame,(left,right) in enumerate(zip(a,b)):
        for layer,x,y in zip(LAYERS,left,right):
            if x == y: continue
            # XML parser may reject HTML-style SVG serialization; report raw offset as fallback.
            try:
                xs,ys=list(ET.fromstring(x).iter()),list(ET.fromstring(y).iter())
                for i,(u,v) in enumerate(zip(xs,ys)):
                    if (u.tag,u.attrib,u.text)!=(v.tag,v.attrib,v.text):
                        print(label,frame,layer,i,u.tag,repr(u.attrib),repr(v.attrib)); break
                else: print(label,frame,layer,'element counts or serialization differ',len(xs),len(ys))
            except ET.ParseError:
                i=next((i for i,(u,v) in enumerate(zip(x,y)) if u!=v),min(len(x),len(y)))
                print(label,frame,layer,'offset',i,repr(x[max(0,i-40):i+80]),repr(y[max(0,i-40):i+80]))
            return False
    print('Rendered SVG states match:',label)
    return True

def check_compare_dimensions():
    valid = [['<svg/>'] * len(LAYERS) for _ in range(4)]
    for invalid in (valid[:-1], [valid[0][:-1], *valid[1:]]):
        for left, right in ((valid, invalid), (invalid, valid)):
            try:
                compare(left, right, 'invalid dimensions')
            except AssertionError:
                continue
            raise AssertionError('Invalid capture dimensions accepted')

if __name__=='__main__':
    check_compare_dimensions()
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or None,args=['--no-sandbox'])
        try:
            actual=capture(b,APP)
            assert compare(actual,capture(b,APP),'self-repeat'), 'Test is not repeatable'
            results=[compare(actual,capture(b,ref),ref.name) for ref in [Path(os.environ.get('CW_PREVIOUS_REF', ROOT/'reference/christmas-window-v1.48.14.13.html')),REF]]
            assert all(results), 'Cross-version SVG mismatch'
        finally: b.close()
