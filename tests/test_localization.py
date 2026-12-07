from common import *
import json
source = script(APP)
catalogs = []
for name in ('GERMAN_MESSAGES', 'ENGLISH_MESSAGES'):
    body = re.search(r'const '+name+r' = Object.freeze\(\{(.*?)\}\);', source, re.S).group(1)
    entries = re.findall(r'^\s*(\w+):\s*("(?:[^"\\]|\\.)*")\s*,?\s*$', body, re.M)
    assert len(entries) == len(body.strip().splitlines()), name
    catalog = {key: json.loads(value) for key,value in entries}
    assert len(catalog) == len(entries) and all(catalog.values()), name
    catalogs.append(catalog)
de,en = catalogs
assert de.keys() == en.keys()
for key in en:
    assert sorted(re.findall(r'\{\w+\}', en[key])) == sorted(re.findall(r'\{\w+\}', de[key])), key
html = APP.read_text(encoding='utf-8').split('<script>',1)[0]
assert all((a or b) in en for a,b in re.findall(r'<!--i18n:(\w+)-->|data-i18n-[\w-]+="(\w+)"',html))
with browser() as page:
    for lang,catalog in [('de-CH',de),('en',en),('de-CH',de)]:
        change(page,'uiLanguage',lang)
        assert page.locator('html').get_attribute('lang') == lang
        assert page.locator('#windowPause').inner_text() == catalog['ui_pause']
        click(page,'windowPause')
        assert page.locator('#windowPause').inner_text() == catalog['playback_play']
        click(page,'windowPause')
        assert page.locator('#windowStage').get_attribute('aria-label') == catalog['ui_scene_preview']
print(f'Localization: {len(en)} keys checked')
