from common import *
old=script(ROOT/'reference/christmas-window-v1.48.14.8.html'); new=script(APP)
def body(s,name):
    start=s.index('    function '+name+'('); return s[start:s.index('\n    }',start)+6]
for name, replacements in {
    'getWindStrengthAtPosition': [('windSettings.enabled','$(DOM_ID.ENABLE_WIND).checked'),('windSettings.steadyEnabled','$(DOM_ID.ENABLE_STEADY_WIND).checked'),('windSettings.strength','+$(DOM_ID.WIND_STRENGTH).value')],
    'updateWind':[('windSettings.enabled','$(DOM_ID.ENABLE_WIND).checked')],
    'updateSky':[(', cloudsEnabled)',')'),('cloudsEnabled','$(DOM_ID.CLOUDS).checked')],
    'updateMeteors':[(', starsEnabled)',')'),('starsEnabled','$(DOM_ID.STARS_ON).checked')],
}.items():
    actual=body(new,name)
    for a,b in replacements: actual=actual.replace(a,b)
    assert actual==body(old,name),name
print('All four weather function bodies match after reversing settings substitutions')
