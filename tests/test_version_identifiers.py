"""Validate the current release identifier against exact repository bytes."""
from pathlib import Path
import hashlib
import re

root = Path(__file__).resolve().parents[1]
source = (root / 'christmas-window.html').read_bytes()
version = re.search(rb"const APP_VERSION = '([0-9.]+)';", source).group(1).decode('ascii')
changelog = (root / 'CHANGELOG.md').read_text(encoding='utf-8')
heading = f'## [V{version}](../../tree/v{version})'
assert changelog.count(heading) == 1, heading
entry = changelog.split(heading, 1)[1].split('\n## ', 1)[0]
assert entry.count('### Version identifiers') == 1
assert re.findall(r'Source SHA-256: `([a-f0-9]{64})`', entry) == [hashlib.sha256(source).hexdigest()]
assert re.findall(r'Release tag: `([^`]+)`', entry) == ['v' + version]
print('Current release identifiers verified')
