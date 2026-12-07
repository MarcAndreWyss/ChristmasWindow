#!/usr/bin/env python3
"""Offline regression checks. Usage: python test_animationslabor.py candidate.html baseline.html
Requires Node.js; optional browser checks require Python Playwright and Chromium.
"""
import sys,re,subprocess,tempfile,collections,shutil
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
    markup=Markup(); markup.feed(source)
    check('Static IDs unique',len(markup.ids)==len(set(markup.ids)))
    missing=set(markup.refs)-set(markup.ids); check('Static SVG references: '+str(sorted(missing)),not missing)
    if len(sys.argv)>2:
        baseline=Path(sys.argv[2]).read_text()
        normalize=lambda s:re.sub(r"(const APP_VERSION = ')[^']+",r'\g<1>VERSION',s)
        check('Baseline identical except version',normalize(source)==normalize(baseline))
    helpers='\n'.join(re.search(r'function '+name+r'\([^)]*\)\s*\{[^}]*\}',script).group() for name in ['clamp','radiansToDegrees','degreesToRadians'])
    math_test=helpers+'''\nconst assert=require('node:assert/strict'); for(let i=-5000;i<=5000;i++){const x=i/13; assert.equal(radiansToDegrees(x),x*180/Math.PI); assert.equal(degreesToRadians(x),x*Math.PI/180); assert.equal(clamp(x,-1,1),Math.max(-1,Math.min(1,x)));}'''
    check('30,003 numerical comparisons',subprocess.run(['node','-e',math_test]).returncode==0)
    try:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as pw:
            browser=pw.chromium.launch(executable_path=shutil.which('chromium'),args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu'])
            page=browser.new_page(); errors=[]; page.on('pageerror',lambda e:errors.append(str(e)))
            page.goto(candidate.resolve().as_uri(),wait_until='domcontentloaded',timeout=15000)
            page.wait_for_timeout(1500)
            check('Browser initialization and animation: '+str(errors),not errors)
            check('Version displayed',bool(page.locator('#applicationVersion').inner_text().strip()))
            duplicates=page.evaluate("() => {const a=[...document.querySelectorAll('[id]')].map(n=>n.id);return [...new Set(a.filter((v,i)=>a.indexOf(v)!==i))]}")
            check('Runtime IDs unique: '+str(duplicates),not duplicates)
            browser.close()
    except Exception as e:
        print('SKIP browser checks:',e); failures.append('Browser checks incomplete')
    return bool(failures)
if __name__=='__main__': sys.exit(main())
