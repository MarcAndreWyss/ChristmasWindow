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
# Verify every live static marker and translated accessibility attribute.
# Some markers are intentionally replaced by dynamic textContent updates.
static_markers = re.findall(r'<!--i18n:(\w+)-->', html)
from collections import Counter
expected_markers = Counter(static_markers)
for key in ('ui_pause', 'ui_fullscreen', 'ui_scene_updates'):
    expected_markers[key] -= 1
attributes = re.findall(r'data-i18n-(aria-label|title)="(\w+)"', html)
subsystem_keys = re.findall(r'\[SUBSYSTEM\.\w+\]: "(\w+)"',
    source.split('const DASHBOARD_SUBSYSTEM_LABELS = Object.freeze({', 1)[1].split('});', 1)[0])
assert len(subsystem_keys) == 10
with browser() as page:
    if not page.locator('#perfOn').is_checked():
        click(page, 'perfOn')
    change(page, 'windowRate', '1.4')
    for lang,catalog in [('de-CH',de),('en',en),('de-CH',de)]:
        change(page,'uiLanguage',lang)
        assert page.locator('html').get_attribute('lang') == lang
        assert page.locator('#windowPause').inner_text() == catalog['ui_pause']
        click(page,'windowPause')
        assert page.locator('#windowPause').inner_text() == catalog['playback_play']
        click(page,'windowPause')
        assert page.locator('#windowStage').get_attribute('aria-label') == catalog['ui_scene_preview']
        assert page.locator('#windowFull').inner_text() == catalog['ui_fullscreen']
        assert page.locator('#windowRateText').evaluate('(e) => e.value') == ('1.4×' if lang == 'en' else '1,4×')
        markers = page.evaluate("""() => {
            const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_COMMENT);
            const result = [];
            while (walker.nextNode()) {
                const n = walker.currentNode;
                if (n.nodeValue.startsWith('i18n:')) result.push([n.nodeValue.slice(5), n.nextSibling?.textContent?.trim()]);
            }
            return result;
        }""")
        assert Counter(key for key, _ in markers) == +expected_markers
        for key, value in markers:
            assert value == catalog[key], (lang, key, value)
        for attribute, key in attributes:
            elements = page.locator(f'[data-i18n-{attribute}="{key}"]')
            assert elements.count() > 0, key
            for element in elements.all():
                assert element.get_attribute(attribute) == catalog[key], (lang, key)
        assert page.locator('[data-chart-history-label]').text_content() == catalog['history_label'].replace('{count}', '60')
        meters = page.locator('.perf-subsystem meter').all()
        assert len(meters) == len(subsystem_keys)
        assert Counter(m.get_attribute('aria-label') for m in meters) == Counter(catalog[k] for k in subsystem_keys)
        for meter in meters:
            assert meter.get_attribute('aria-label') == meter.locator('xpath=preceding-sibling::span[1]').text_content()
        # Exercise the language refresh of a visible interaction status without
        # depending on the randomly positioned herd. This is a presentation fixture.
        page.locator('#interactionFeedback').evaluate('(e) => { e.hidden = false; }')
        change(page, 'uiLanguage', lang)
        assert page.locator('#interactionFeedback').text_content() == catalog['interaction_wait']
        click(page, 'stopTestEvent')
        assert page.locator('#interactionFeedback').evaluate('(e) => e.hidden')
print(f'Localization: {len(en)} keys checked')
