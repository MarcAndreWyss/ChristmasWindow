from pathlib import Path
import subprocess,sys
root=Path(__file__).resolve().parent
names=['typescript','angel_settings','angel_browser','wind_settings','weather_browser','lighting_settings','lighting_browser','interaction_settings','diagnostics_settings','colors','animationslabor','interactions','browser','performance']
failed=[]
for name in names:
    print('\n=== '+name+' ===',flush=True)
    result=subprocess.run([sys.executable,str(root/'tests'/('test_'+name+'.py'))])
    print('PASS' if result.returncode==0 else 'FAIL',flush=True)
    if result.returncode: failed.append(name)
print('Failed: '+', '.join(failed) if failed else 'All test processes passed')
sys.exit(bool(failed))
