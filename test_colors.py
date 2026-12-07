from common import *
# Compare the central palette and all literal hex colors in source order.
def palette(p):
    s=script(p); start=s.index('const COLORS = Object.freeze(')
    return s[start:s.index('\n    });',start)+7]
assert palette(APP)==palette(REF), 'Central palette changed; review baseline'
assert re.findall(r'#[0-9a-fA-F]{3,8}\b',APP.read_text())==re.findall(r'#[0-9a-fA-F]{3,8}\b',REF.read_text()), 'Hex colors changed'
print('Palette and literal hex colors match reference')
