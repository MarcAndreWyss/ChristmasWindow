"""Execute original and current gait solvers in isolated Node contexts."""
from pathlib import Path
import subprocess
import os
import re
import json

ROOT = Path(__file__).resolve().parents[1]
APP = Path(os.environ.get('CW_APP', ROOT / 'christmas-window.html'))
HIST = ROOT / 'reference/animationslabor_v1_26.html'

def extract(source, name, following):
    start = source.index('function ' + name + '(')
    end = source.index(following, start)
    return source[start:end].rstrip()

historical = HIST.read_text(encoding='utf-8')
current = APP.read_text(encoding='utf-8')
old = extract(historical, 'gait', '\nfunction animal(')
new = extract(current, 'updateWalkingGait', '\n    /**')
names = ('WALK_STRIDE_LENGTH WALK_CYCLE_SECONDS WALK_STANCE_FRACTION WALK_LIFT_HEIGHT '
         'WALK_RESTING_LEG_COMPRESSION WALK_REACH_MARGIN SHEEP_LEG_LIFT_FACTOR '
         'SHEEP_SWING_DEFORMATION ANIMAL_FOOTFALL_PHASES DEGREES_PER_RADIAN').split()
constants = '\n'.join(re.search(r'const '+name+r' = [^;]+;', current).group() for name in names)
js = r'''
const assert = require('node:assert/strict');
const vm = require('node:vm');
const old = vm.createContext({});
const now = vm.createContext({});
vm.runInContext(`let rigs=[], groupParent=true, output={};
function move(n,a){output[n]=a;}
` + OLD, old);
vm.runInContext(`let output={};
function clamp(v,min,max){return Math.max(min,Math.min(max,v));}
function transformBodyPart(c,n,a){output[n]=a;}
function drawSheepLeg(r,h,k,f){output['leg'+r.legIndex]=h*180/Math.PI;output['knee'+r.legIndex]=k*180/Math.PI;output['hoof'+r.legIndex]=f;}
` + CONSTANTS + NEW, now);
function sample(ctx, code, rigs, t, scale){
  ctx.input=rigs;ctx.t=t;ctx.scale=scale;
  return vm.runInContext('output={};'+code+';output',ctx);
}
function close(a,b,label){assert(Number.isFinite(a)&&Number.isFinite(b)&&Math.abs(a-b)<1e-9,label+': '+a+' vs '+b);}
const profile=vm.runInContext('[WALK_STRIDE_LENGTH,WALK_CYCLE_SECONDS,WALK_STANCE_FRACTION,WALK_LIFT_HEIGHT, ...ANIMAL_FOOTFALL_PHASES]',now);
assert.deepEqual(Array.from(profile),[48,1.3,.65,18,0,.5,.75,.25]);
let count=0;
for(const animal of [false,true]) for(const scale of [.5,1,1.5]) {
  const length=animal?53:48;
  const rigs=Array.from({length:animal?4:2},(_,i)=>({i,animal,l1:length,l2:length,legIndex:i,isAnimal:animal,upperLegLength:length,lowerLegLength:length}));
  for(let frame=0;frame<=260;frame++){
    const t=frame/100;
    const a=sample(old,'rigs=input;gait(t,scale,false,0)',rigs,t,scale);
    const b=sample(now,'updateWalkingGait({legRigs:input},t,scale)',rigs,t,scale);
    assert.deepEqual(Object.keys(a),Object.keys(b));
    for(const key of Object.keys(a)){close(a[key],b[key],key+' at '+t);count++;}
    if(animal){
      const sheep=sample(now,'updateWalkingGait({legRigs:input.map(r=>({...r,usesDeformableSheepLeg:true}))},t,scale)',rigs,t,scale);
      for(const r of rigs){
        const phase=(t/1.3+[0,.5,.75,.25][r.i])%1;
        const swing=Math.max(0,(phase-.65)/.35);
        const x=48*scale*(phase<.65?.5-phase/.65:-.5+swing*swing*(3-2*swing));
        const y=106-3-18*scale*.72*Math.sin(Math.PI*swing);
        const reach=Math.min(105.9,Math.hypot(x,y));
        const k=(r.i<2?1:-1)*Math.acos(Math.max(-1,Math.min(1,(reach*reach-2*53*53)/(2*53*53))));
        const h=Math.atan2(-x,y)-Math.atan2(Math.sin(k),1+Math.cos(k));
        close(sheep['leg'+r.i],h*180/Math.PI,'sheep hip');
        close(sheep['knee'+r.i],k*180/Math.PI,'sheep knee');
        close(sheep['hoof'+r.i],phase<.65?0:.20*Math.sin(2*Math.PI*swing),'sheep hoof');count+=3;
      }
    }
  }
}
console.log('Historical gait and current sheep profile:',count,'numeric comparisons passed');
'''
payload = 'const OLD='+json.dumps(old)+';const NEW='+json.dumps(new)+';const CONSTANTS='+json.dumps(constants)+';\n'+js
subprocess.run(['node', '-'], input=payload, text=True, check=True)
