from common import *
import time,json
seconds=float(os.environ.get('CW_PERF_SECONDS','10'))
assert seconds>0
with browser() as page:
    session=page.context.new_cdp_session(page); session.send('Performance.enable')
    start=time.monotonic(); samples=[]
    while True:
        metrics={m['name']:m['value'] for m in session.send('Performance.getMetrics')['metrics']}
        samples.append({'elapsed_s':round(time.monotonic()-start,2),**{k:metrics.get(k) for k in ['JSHeapUsedSize','Nodes','TaskDuration','ScriptDuration']}})
        if time.monotonic()-start>=seconds: break
        page.wait_for_timeout(int(min(2,seconds)*1000))
    print(json.dumps(samples,indent=2))
print('Measurement only; no validated performance or leak thresholds')
