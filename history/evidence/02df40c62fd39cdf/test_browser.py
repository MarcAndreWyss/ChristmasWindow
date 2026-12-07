from common import *
with browser() as page:
    assert 'Christmas Window' in page.title()
    ids=page.locator('[id]').evaluate_all('(els)=>els.map(e=>e.id)'); assert len(ids)==len(set(ids))
    initial=page.locator('#windowPause').inner_text(); click(page,'windowPause'); assert page.locator('#windowPause').inner_text()!=initial; click(page,'windowPause'); assert page.locator('#windowPause').inner_text()==initial
    for lang in ['de-CH','en']:
        change(page,'uiLanguage',lang); assert page.locator('html').get_attribute('lang')==lang
    for profile in ['60','20','0','30']:
        change(page,'perfProfile',profile); assert page.locator('#perfProfile').input_value()==profile
    for id in ['lightsOn','showSaints','showAngels','enableWind','enableLocalLighting','enableBitmapCache']:
        initial=page.locator('#'+id).is_checked(); click(page,id); assert page.locator('#'+id).is_checked()!=initial; page.wait_for_timeout(200); click(page,id)
    page.wait_for_timeout(500)
print('Browser controls and DOM IDs passed')
