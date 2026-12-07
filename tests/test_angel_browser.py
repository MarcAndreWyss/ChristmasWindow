from common import *
with browser() as page:
    for id in ['showAngels','enableAngelFloating','enableAngelWingMovement','enableAngelClothMovement','enableAngelLighting']:
        initial=page.locator('#'+id).is_checked()
        click(page,id)
        assert page.locator('#'+id).is_checked()!=initial
        page.wait_for_timeout(150)
        click(page,id)
        page.wait_for_timeout(150)
    assert not page.locator('#angelLayer [transform]').evaluate_all('(els)=>els.some(e=>/NaN|Infinity/.test(e.getAttribute("transform")))')
print('Angel controls exercised without browser errors or invalid transforms')
