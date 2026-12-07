from common import *
# Exact source comparison is deliberately conservative, not a visual motion oracle.
def normalized(p):
    source = script(p)
    source = re.sub(r'^\s*/\*\s*DEVELOPMENT (?:GUIDELINES|RULES)\b.*?\*/\s*/\*\s*\*\s*DEVELOPER GUIDE\b.*?\*/', '', source, count=1, flags=re.S)
    return re.sub(r"const APP_VERSION = '[^']+';", "const APP_VERSION = '<version>';",source)
assert normalized(APP)==normalized(REF), 'Runtime source changed; review animation regression baseline'
with browser() as page:
    click(page,'windowReset')
    def snapshot(): return page.locator('#holyFamilyLayer, #foregroundWalkingLayer, #distantWalkingLayer, #angelLayer').evaluate_all('(els)=>els.map(e=>e.innerHTML)')
    before=snapshot(); page.wait_for_timeout(1200); after=snapshot()
    assert before!=after, 'No observed scene motion'
    assert not page.locator('svg [transform]').evaluate_all('(els)=>els.some(e=>/NaN|Infinity/.test(e.getAttribute("transform")))'), 'Invalid transform'
print('Runtime source matches reference; scene motion observed')
