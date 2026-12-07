from common import *
s=script(APP)
for name in ['updateInteractions','updateMaryInteractionPose','updateJosephInteractionPose','updateInfantInteractionPose']:
    m=re.search(r'(?m)^( +)function '+name+r'\(',s)
    body=s[m.start():s.index('\n'+m[1]+'}',m.end())]
    assert not re.search(r'\$\(DOM_ID\.[A-Z_]+\)\.(checked|value)',body),name
print('Four interaction functions have no direct control reads')
