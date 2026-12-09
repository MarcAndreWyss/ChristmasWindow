"""Simulated hidden frames: exercise the actual application branch, not OS visibility."""
from common import APP, script
import re
import subprocess

source = script(APP)
match = re.search(r'(?m)^( +)function runAnimationFrame\(', source)
body = source[match.start():source.index('\n' + match[1] + '}', match.end()) + len(match[1]) + 2]
subprocess.run(['node', '-e', '\n'.join([
    "const assert = require('node:assert/strict'); const calls=[];",
    "const document={hidden:true}; let windSettings; const readWindSettings=()=>({});",
    "const performanceMonitor={updateClock:t=>0,countFrame:()=>{},suspendSampling:t=>calls.push(['suspend',t])};",
    "const atmosphereSystem={updateMeteors:()=>{}};",
    "const animationScheduler={invalidate:()=>calls.push('invalidate')};",
    "const windUpdateBuffer={reset:()=>calls.push('wind')};",
    "const simulationClock={rebase:t=>calls.push(['rebase',t])};",
    "const frameDeadline={reset:()=>calls.push('deadline'),advance:()=>false};",
    "const DOM_ID={PERF_PROFILE:'profile'}; const $=()=>({value:'30'});",
    "const animationFrame=()=>{}; const requestAnimationFrame=f=>{assert.equal(f,animationFrame);calls.push('raf')};",
    body,
    "runAnimationFrame(1000); assert.deepEqual(calls,[['suspend',1000],'invalidate','wind',['rebase',1000],'deadline','raf']);",
    "calls.length=0; document.hidden=false; runAnimationFrame(1016); assert.deepEqual(calls,['raf']);",
])], check=True)
print('Simulated hidden-frame branch and visible frame admission verified; no native visibility coverage claimed')
