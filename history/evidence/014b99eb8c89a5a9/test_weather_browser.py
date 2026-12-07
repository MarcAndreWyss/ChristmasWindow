from common import *
with browser() as page:
    for id in ['enableWind','enableSteadyWind','clouds','starsOn']:
        initial=page.locator('#'+id).is_checked()
        click(page,id); assert page.locator('#'+id).is_checked()!=initial
        page.wait_for_timeout(200); click(page,id)
    for value in ['0','1.5','1']:
        change(page,'windStrength',value); page.wait_for_timeout(200)
    for id in ['startWindGust','startDustDevil','startTestMeteor']:
        click(page,id); page.wait_for_timeout(200)
    assert not page.locator('svg [transform]').evaluate_all('(els)=>els.some(e=>/NaN|Infinity/.test(e.getAttribute("transform")))')
print('Weather controls and SVG transform smoke test passed')
