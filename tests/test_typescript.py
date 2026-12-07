from common import *
import tempfile, subprocess, shutil
with tempfile.TemporaryDirectory() as d:
    f=Path(d)/'app.js'; f.write_text(script(APP),encoding='utf-8')
    subprocess.run(['node','--check',str(f)],check=True)
    assert subprocess.check_output(['tsc','--version'], text=True).strip() == 'Version 5.8.3'
    subprocess.run(['tsc','--allowJs','--checkJs','--noEmit','--strict','--noUnusedLocals','--noUnusedParameters','--target','es2022','--lib','es2022,dom,dom.iterable',str(f)],check=True)
    npm = shutil.which('npm.cmd') or shutil.which('npm')
    module = Path(subprocess.check_output([npm,'root','-g'],text=True).strip())/'typescript'
    checker = ROOT/'tests/check_direct_any.cjs'
    for name,source,expected in [('safe','const value = 1;',0),('unsafe','/** @type {any} */\nconst value = 1;',1)]:
        fixture = Path(d)/(name+'.js'); fixture.write_text(source,encoding='utf-8')
        assert subprocess.run(['node',str(checker),str(module),str(fixture)]).returncode == expected
    subprocess.run(['node',str(checker),str(module),str(f)],check=True)
