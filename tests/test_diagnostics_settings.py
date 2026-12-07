from common import *
s=script(APP)
for name in ['collectPerformanceRow','collectDashboardStatus','updateBitmapCache']:
    m=re.search(r'(?m)^( +)(?:async )?function '+name+r'\(',s)
    body=s[m.start():s.index('\n'+m[1]+'}',m.end())]
    assert not re.search(r'\$\(DOM_ID\.[A-Z_]+\)\.(checked|value)',body),name
assert 'bitmapCache.update(control.checked, () => { control.checked = false; })' in s
print('Diagnostics and cache control boundaries passed')
