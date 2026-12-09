"""Verify localized credits, exact embedded legal texts and modal behavior."""
from common import *
from html.parser import HTMLParser

class LegalTextParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.current = None
        self.texts = {}

    def handle_starttag(self, tag, attrs):
        if tag == 'pre' and dict(attrs).get('id', '').startswith('embedded'):
            self.current = dict(attrs)['id']
            self.texts[self.current] = ''

    def handle_endtag(self, tag):
        if tag == 'pre':
            self.current = None

    def handle_data(self, data):
        if self.current:
            self.texts[self.current] += data

parser = LegalTextParser()
parser.feed(APP.read_text(encoding='utf-8'))
for identifier, filename in [('embeddedLicense', 'LICENSE'), ('embeddedTerms', 'ADDITIONAL_TERMS.md'), ('embeddedNotice', 'NOTICE')]:
    assert parser.texts[identifier] == (ROOT / filename).read_text(encoding='utf-8')
with browser() as page:
    for language, credit in [('en', 'Based on Christmas Window by Marc André Wyss.'), ('de-CH', 'Basierend auf Christmas Window von Marc André Wyss.')]:
        change(page, 'uiLanguage', language)
        page.locator('#informationOpen').click()
        dialog = page.locator('#informationDialog')
        assert dialog.evaluate('(e) => e.matches(":modal")')
        assert dialog.get_by_text(credit, exact=True).is_visible()
        assert dialog.locator('#informationVersion').inner_text() == page.locator('#applicationVersion').inner_text()
        dialog.locator('summary').nth(1).click()
        dialog.locator('summary').nth(2).click()
        for identifier in parser.texts:
            text = dialog.locator('#' + identifier)
            text.locator('xpath=../summary').click()
            assert text.is_visible()
            assert text.text_content() == parser.texts[identifier]
        page.keyboard.press('Escape')
        assert not dialog.is_visible()
        assert page.locator('#informationOpen').evaluate('(e) => e === document.activeElement')
        # Reset disclosure state for the next language.
        dialog.locator('details').evaluate_all('(items) => items.forEach((item, i) => item.open = i === 0)')
    page.locator('#informationOpen').click()
    dialog.locator('button').click()
    assert not dialog.is_visible()
print('Information dialog and embedded legal texts passed')
