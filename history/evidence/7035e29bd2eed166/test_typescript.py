from common import *
import tempfile, subprocess
with tempfile.TemporaryDirectory() as d:
    f=Path(d)/'app.js'; f.write_text(script(APP),encoding='utf-8')
    subprocess.run(['node','--check',str(f)],check=True)
    subprocess.run(['tsc','--version'],check=True)
    subprocess.run(['tsc','--allowJs','--checkJs','--noEmit','--strict','--noUnusedLocals','--noUnusedParameters','--target','es2022','--lib','es2022,dom,dom.iterable',str(f)],check=True)
