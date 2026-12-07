from common import *
with browser() as page:
    for id in ['lightsOn','enableLocalLighting','showSaints','showIlluminatedDust','beamOn','starsOn']:
        initial=page.locator('#'+id).is_checked()
        click(page,id); page.wait_for_timeout(120)
        assert page.locator('#'+id).is_checked()!=initial
        click(page,id); page.wait_for_timeout(120)
    rate=page.locator('#lightRate'); initial=rate.input_value()
    change(page,'lightRate',rate.get_attribute('min') or '0'); page.wait_for_timeout(150)
    change(page,'lightRate',initial)
    route=page.locator('#route'); initial=route.input_value()
    for value in route.locator('option').evaluate_all('(els)=>els.map(e=>e.value)'):
        change(page,'route',value); page.wait_for_timeout(150)
    change(page,'route',initial)
    assert not page.locator('svg [transform]').evaluate_all('(els)=>els.some(e=>/NaN|Infinity/.test(e.getAttribute("transform")))')
print('Lighting controls, intensity and routes exercised without browser errors or invalid transforms')
