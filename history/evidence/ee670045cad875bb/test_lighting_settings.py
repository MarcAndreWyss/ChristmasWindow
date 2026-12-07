from common import *
s=script(APP)
for name in ['calculateLampInfluence','updateActorLighting','updateLanternGroundGlow','updateAmbientEffects','updateSaintNimbusVisibility','updateIlluminatedDust']:
    start=s.index('function '+name+'(')
    indent=' '* (start-s.rfind('\n',0,start)-1-(7 if name=='updateLanternGroundGlow' else 0))
    body=s[start:s.index('\n'+indent+'}',start)]
    assert not re.search(r'\$\(DOM_ID\.[A-Z_]+\)\.(checked|value)',body),name
print('Six lighting functions have no direct control reads')
