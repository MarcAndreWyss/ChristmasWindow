from common import *
old = script(ROOT / 'reference/christmas-window-v1.48.14.7.html')
new = script(APP)
def pose(s):
    return s[s.index('    function updateAngelPoses('):s.index('    /**',s.index('    function updateAngelPoses('))]
actual = pose(new)
assert '$(DOM_ID.' not in actual
mapping = {'ENABLE_ANGEL_FLOATING': 'floatingEnabled', 'SHOW_ANGELS': 'visible', 'ENABLE_ANGEL_WING_MOVEMENT': 'wingMovementEnabled', 'ENABLE_ANGEL_CLOTH_MOVEMENT': 'clothMovementEnabled', 'ENABLE_ANGEL_LIGHTING': 'lightingEnabled'}
for key, value in mapping.items():
    assert f'{value}: $(DOM_ID.{key}).checked' in new
    actual = actual.replace(f'settings.{value}', f'$(DOM_ID.{key}).checked')
assert actual.replace('timeSeconds, settings)', 'timeSeconds)') == pose(old)
print('Angel settings wiring and unchanged pose expressions verified')
