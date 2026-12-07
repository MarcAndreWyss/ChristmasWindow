#!/usr/bin/env python3
"""Offline regression checks. Usage: python test_animationslabor.py candidate.html baseline.html
Requires Node.js and validate_colors.cjs in the same directory.
"""
import sys,re,subprocess,tempfile,shutil
from pathlib import Path
from html.parser import HTMLParser

class Markup(HTMLParser):
    def __init__(self): super().__init__(); self.ids=[]; self.refs=[]
    def handle_starttag(self,tag,attrs):
        for k,v in attrs:
            if not v: continue
            if k=='id': self.ids.append(v)
            if k in ('href','xlink:href') and v.startswith('#'): self.refs.append(v[1:])
            self.refs.extend(re.findall(r'url\(#([^)]*)\)',v))
    handle_startendtag=handle_starttag

def main():
    candidate=Path(sys.argv[1]); source=candidate.read_text(); script=re.search(r'<script>(.*?)</script>',source,re.S).group(1)
    failures=[]
    def check(name,ok):
        print(('PASS ' if ok else 'FAIL ')+name)
        if not ok: failures.append(name)
    with tempfile.TemporaryDirectory() as d:
        p=Path(d)/'app.js'; p.write_text(script)
        check('JavaScript syntax',subprocess.run(['node','--check',str(p)]).returncode==0)
        compiler=shutil.which('tsc') or str(Path(__file__).parent / 'node_modules' / 'typescript' / 'bin' / 'tsc')
        command=[compiler] if shutil.which('tsc') else ['node',compiler]
        check('TypeScript release gate',subprocess.run(command+['--allowJs','--checkJs','--noEmit','--target','es2022','--skipLibCheck','--noUnusedLocals','--noUnusedParameters','--pretty','false',str(p)]).returncode==0)
        check('No TypeScript suppression directives',not re.search(r'@ts-(?:ignore|nocheck|expect-error)\b',script))
    check('Baseline supplied for release',len(sys.argv)>2)
    markup=Markup(); markup.feed(source)
    check('Static IDs unique',len(markup.ids)==len(set(markup.ids)))
    missing=set(markup.refs)-set(markup.ids); check('Static SVG references: '+str(sorted(missing)),not missing)
    literal_ids=set(re.findall(r"(?:\$|document\.getElementById)\(['\"]([^'\"]+)['\"]\)",script))
    generated_ids=set(re.findall(r"(?:['\"]id['\"]|\bid)\s*:\s*['\"]([^'\"]+)['\"]",script))
    missing_ids=literal_ids-set(markup.ids)-generated_ids
    check(f'Literal DOM references ({len(literal_ids)}): {sorted(missing_ids)}',not missing_ids)
    handlers=re.findall(r"\$\(['\"]([^'\"]+)['\"]\)\.on(\w+)\s*=",script)
    check('Direct event assignments unique',len(handlers)==len(set(handlers)))
    if len(sys.argv)>2:
        baseline=Path(sys.argv[2]).read_text()
        normalize=lambda s:re.sub(r"(const APP_VERSION = ')[^']+",r'\g<1>VERSION',s)
        print('INFO: baseline source identical except version:',normalize(source)==normalize(baseline))
        for tag in ('style','svg'):
            pattern=rf'<{tag}\b[^>]*>.*?</{tag}>'
            normalize_markup = lambda value: re.sub(r'/\*.*?\*/', '', value, flags=re.S) if tag == 'style' else value
            check(f'{tag} structure unchanged from baseline (CSS comments excluded)',re.findall(pattern,normalize_markup(source),re.S)==re.findall(pattern,normalize_markup(baseline),re.S))
    helpers='\n'.join(re.search(r'function '+name+r'\([^)]*\)\s*\{[^}]*\}',script).group() for name in ['clamp','radiansToDegrees','degreesToRadians'])
    math_test=helpers+'''\nconst assert=require('node:assert/strict'); for(let i=-5000;i<=5000;i++){const x=i/13; assert.equal(radiansToDegrees(x),x*180/Math.PI); assert.equal(degreesToRadians(x),x*Math.PI/180); assert.equal(clamp(x,-1,1),Math.max(-1,Math.min(1,x)));}'''
    check('30,003 numerical comparisons',subprocess.run(['node','-e',math_test]).returncode==0)
    validator=Path(__file__).with_name('validate_colors.cjs')
    check('Color validation',subprocess.run(['node',str(validator),*sys.argv[1:3]]).returncode==0)
    check('Extended regression suite',subprocess.run(['node',str(Path(__file__).with_name('validate_regression.cjs')),str(candidate)]).returncode==0)
    if len(sys.argv)>2:
        for name in ("compare_poses.cjs", "compare_terrain.cjs", "compare_lighting.cjs"):
            check(name, subprocess.run(["node", str(Path(__file__).with_name(name)), sys.argv[2], sys.argv[1]]).returncode==0)
    return bool(failures)
if __name__=='__main__': sys.exit(main())
