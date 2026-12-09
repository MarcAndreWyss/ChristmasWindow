"""Verify historical changelog digests against local release tags (no writes)."""
from pathlib import Path
import hashlib
import re
import subprocess

root = Path(__file__).resolve().parents[1]
text = (root / 'CHANGELOG.md').read_text(encoding='utf-8')
for suffix in ('15','16','17','18','19','20','20.1','20.2','20.3','20.4','21','22','23','24','25'):
    version = '1.48.14.' + suffix
    tag = 'v' + version
    entry = text.split(f'## [V{version}](../../tree/{tag})', 1)[1].split('\n## ', 1)[0]
    expected = re.search(r'Source SHA-256: `([a-f0-9]{64})`', entry).group(1)
    data = subprocess.check_output(['git','show',f'{tag}:christmas-window.html'], cwd=root)
    if hashlib.sha256(data).hexdigest() != expected:
        raise SystemExit(f'{tag}: digest mismatch')
    print(f'{tag}: verified')
