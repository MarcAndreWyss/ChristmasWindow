"""Opt-in isolated runtime diagnostics; no unvalidated leak thresholds."""
import argparse
from diagnostic_metadata import metadata, utc_now
from visibility_diagnostics import classify
import json
import math
import os
import time
from pathlib import Path
from playwright.sync_api import sync_playwright
from common import APP, ROOT, change, click

SCENARIOS = ('idle', 'reset', 'cache', 'settings', 'tabs', 'control')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('scenario', choices=SCENARIOS, help='tabs is experimental native visibility diagnostics')
    parser.add_argument('--seconds', type=float, default=3600)
    parser.add_argument('--interval', type=float, default=50)
    parser.add_argument('--cache-timeout', type=float, default=120)
    parser.add_argument('--performance', choices=('on', 'off'), default='on')
    parser.add_argument('--headed', action='store_true')
    parser.add_argument('--no-snapshots', action='store_true')
    args = parser.parse_args()
    if not all(math.isfinite(x) and x >= 1 for x in (args.seconds, args.interval, args.cache_timeout)):
        parser.error('Duration and interval must be finite and at least one second')
    out = ROOT / 'runtime-diagnostics-output' / args.scenario
    out.mkdir(parents=True, exist_ok=True)
    report = dict(scenario=args.scenario, requested_seconds=args.seconds,
                  performance_requested=args.performance, interval_seconds=args.interval, cache_timeout_seconds=args.cache_timeout, headed=args.headed, samples=[],
                  operations=[], errors=[], status='running', snapshots=[])

    report.update(metadata(APP))

    def save():
        (out / 'diagnostics.json').write_text(json.dumps(report, indent=2)+'\n', encoding='utf-8')

    save()
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or None,
                                        headless=not args.headed, args=['--no-sandbox'],
                                        ignore_default_args=['--disable-background-timer-throttling',
                                            '--disable-backgrounding-occluded-windows', '--disable-renderer-backgrounding']
                                        if args.scenario == 'tabs' else None)
            snapshot = None
            try:
                page = browser.new_context(viewport={'width': 1440, 'height': 900}).new_page()
                page.on('pageerror', lambda e: report['errors'].append(str(e)))
                report['warnings'] = []
                page.on('console', lambda m: report['warnings'].append(m.text) if m.type == 'warning' else None)
                page.on('console', lambda m: report['errors'].append(m.text) if m.type == 'error' else None)
                if args.scenario == 'control':
                    page.set_content('<!doctype html><title>Control</title>')
                else:
                    html = APP.read_text(encoding='utf-8')
                    # Enable the opt-in probe in the existing set_content harness only.
                    marker = "new URLSearchParams(window.location.search).get('runtimeDiagnostics') === '1'"
                    assert html.count(marker) == 1
                    page.set_content(html.replace(marker, 'true', 1))
                page.wait_for_timeout(700)
                report['browser'] = browser.version
                if args.scenario != 'control':
                    if args.scenario == 'cache':
                        change(page, 'uiLanguage', 'en')
                    if page.locator('#perfOn').is_checked() != (args.performance == 'on'):
                        click(page, 'perfOn')
                page.evaluate('''() => {
                    window.__visibilityEvents = [];
                    document.addEventListener('visibilitychange', () => {
                        window.__visibilityEvents.push(document.visibilityState);
                    });
                }''')
                page.evaluate('''() => {
                    const s = window.__diagnosticProbe = {count:0,sum:0,max:0,last:null};
                    function frame(t) { if(s.last !== null) { const d=t-s.last; s.count++; s.sum+=d; s.max=Math.max(s.max,d); } s.last=t; requestAnimationFrame(frame); }
                    requestAnimationFrame(frame);
                }''')
                cdp = page.context.new_cdp_session(page)
                cdp.send('Performance.enable')
                cdp.send('HeapProfiler.enable')

                def snapshot(name):
                    if args.no_snapshots:
                        return
                    cdp.send('HeapProfiler.collectGarbage')
                    path = out / (name + '.heapsnapshot')
                    with path.open('w', encoding='utf-8') as f:
                        def chunk(event):
                            f.write(event['chunk'])
                        cdp.on('HeapProfiler.addHeapSnapshotChunk', chunk)
                        try:
                            cdp.send('HeapProfiler.takeHeapSnapshot', {'reportProgress': False})
                        finally:
                            cdp.remove_listener('HeapProfiler.addHeapSnapshotChunk', chunk)
                    report['snapshots'].append(path.name)
                    save()

                snapshot('start')
                start = time.monotonic()

                def sample():
                    cdp.send('HeapProfiler.collectGarbage')
                    heap = cdp.send('Runtime.getHeapUsage')
                    dom = cdp.send('Memory.getDOMCounters')
                    metrics = {m['name']: m['value'] for m in cdp.send('Performance.getMetrics')['metrics']}
                    frames = page.evaluate('''() => {const s=window.__diagnosticProbe; const r={...s}; s.count=s.sum=s.max=0;s.last=null;return r;}''')
                    measurement = None if args.scenario == 'control' else page.evaluate('() => window.__cwRuntimeDiagnostics.performance()')
                    if measurement is not None:
                        assert measurement['enabled'] == (args.performance == 'on'), measurement
                        if args.performance == 'off':
                            assert measurement['sample_count'] == 0, measurement
                    report['samples'].append(dict(performance=measurement, elapsed_seconds=time.monotonic()-start,
                        heap_used_bytes_after_gc=heap['usedSize'], dom=dom,
                        document_elements=page.locator('*').count(),
                        task_seconds=metrics.get('TaskDuration'), script_seconds=metrics.get('ScriptDuration'),
                        raf_intervals=frames['count'], mean_raf_interval_ms=frames['sum']/frames['count'] if frames['count'] else None,
                        max_raf_interval_ms=frames['max']))
                    save()
                    if report['errors']:
                        raise RuntimeError(str(report['errors']))

                sample()
                cycle = 0
                while time.monotonic()-start < args.seconds:
                    tick = time.monotonic()
                    op = dict(cycle=cycle, elapsed_seconds=tick-start)
                    report['operations'].append(op)
                    op['status'] = 'running'
                    save()
                    if args.scenario == 'reset':
                        click(page, 'windowReset')
                    elif args.scenario == 'cache':
                        control = page.locator('#enableBitmapCache')
                        if control.is_checked():
                            click(page, 'enableBitmapCache')
                        click(page, 'enableBitmapCache')
                        def cache_state():
                            return page.evaluate("""() => ({checked: document.querySelector('#enableBitmapCache').checked,
                                ...window.__cwRuntimeDiagnostics.cache(),
                                feedback: document.querySelector('#bitmapCacheFeedback')?.textContent})""")
                        op['phase'] = 'building'
                        save()
                        try:
                            page.wait_for_function("""() => !document.querySelector('#enableBitmapCache').checked ||
                                window.__cwRuntimeDiagnostics.cache().phase === 'bitmap_ready'""", timeout=args.cache_timeout*1000)
                            op['cache_ready'] = cache_state()
                            assert op['cache_ready']['checked'] and op['cache_ready']['phase'] == 'bitmap_ready' and op['cache_ready']['size'] > 0, op['cache_ready']
                            op['phase'] = 'clearing'
                            save()
                            click(page, 'enableBitmapCache')
                            page.wait_for_function("window.__cwRuntimeDiagnostics.cache().phase === 'bitmap_original' && window.__cwRuntimeDiagnostics.cache().size === 0", timeout=args.cache_timeout*1000)
                            op['cache_cleared'] = not control.is_checked()
                            assert op['cache_cleared']
                        finally:
                            op['last_cache_state'] = cache_state()
                            save()
                    elif args.scenario == 'settings':
                        change(page, 'route', ['right', 'both', 'behind'][cycle % 3])
                        change(page, 'windStrength', ['0.5', '1', '1.5'][cycle % 3])
                        change(page, 'uiLanguage', ['de-CH', 'en'][cycle % 2])
                        click(page, 'lightsOn')
                    elif args.scenario == 'tabs':
                        # Minimize the real browser window via CDP; do not spoof document.hidden.
                        window_id = cdp.send('Browser.getWindowForTarget')['windowId']
                        other = page.context.new_page()
                        page.evaluate('window.__visibilityEvents.length = 0')
                        try:
                            other.bring_to_front()
                            page.wait_for_timeout(1000)
                            op['tab_switch_visibility'] = page.evaluate('document.visibilityState')
                            if op['tab_switch_visibility'] != 'hidden':
                                cdp.send('Browser.setWindowBounds', {'windowId': window_id, 'bounds': {'windowState': 'minimized'}})
                            page.wait_for_timeout(1500)
                            op['window_state_background'] = cdp.send('Browser.getWindowBounds', {'windowId': window_id})['bounds']['windowState']
                            op['background'] = page.evaluate('document.visibilityState')
                            if op['background'] == 'hidden':
                                probe = '() => ({simulation: window.__cwRuntimeDiagnostics.simulation(), performance: window.__cwRuntimeDiagnostics.performance()})'
                                op['hidden_start'] = page.evaluate(probe)
                                page.wait_for_timeout(1000)
                                op['hidden_end'] = page.evaluate(probe)
                        finally:
                            cdp.send('Browser.setWindowBounds', {'windowId': window_id, 'bounds': {'windowState': 'normal'}})
                            page.bring_to_front()
                            other.close()
                        page.wait_for_timeout(1000)
                        op['foreground'] = page.evaluate('document.visibilityState')
                        op['visibility_events'] = page.evaluate('window.__visibilityEvents.slice()')
                        if op['background'] == 'hidden':
                            op['resumed'] = page.evaluate(probe)
                        op['visibility_validated'] = (op['background'] == 'hidden' and op['foreground'] == 'visible'
                            and 'hidden' in op['visibility_events'] and op['visibility_events'][-1] == 'visible')
                        op['visibility_result'] = classify(op)
                    op['status'] = 'completed'
                    save()
                    cycle += 1
                    if args.scenario != 'control':
                        assert page.locator('#windowSvg').count() == 1
                    remaining = min(args.interval-(time.monotonic()-tick), args.seconds-(time.monotonic()-start))
                    if remaining > 0:
                        page.wait_for_timeout(int(remaining*1000))
                    sample()
                report['elapsed_seconds'] = time.monotonic()-start
                report['visibility_validated'] = any(o.get('visibility_validated') for o in report['operations']) if args.scenario == 'tabs' else None
                snapshot('end')
                assert sum(s['raf_intervals'] for s in report['samples']) > 0
                assert not report['errors'], report['errors']
                if args.scenario == 'tabs' and not report['visibility_validated']:
                    report['status'] = 'inconclusive'
                    report['reason'] = 'No native hidden/visible transition observed; application coverage missing'
                    print('INCONCLUSIVE: ' + report['reason'], flush=True)
                    if os.environ.get('GITHUB_ACTIONS') == 'true':
                        print('::warning::' + report['reason'], flush=True)
                else:
                    report['status'] = 'completed'
            except BaseException:
                if report['operations'] and report['operations'][-1]['status'] == 'running':
                    report['operations'][-1]['status'] = 'failed'
                if snapshot is not None and 'end.heapsnapshot' not in report['snapshots']:
                    try:
                        snapshot('end')
                    except Exception as exc:
                        report['snapshot_error'] = repr(exc)
                raise
            finally:
                browser.close()
    except BaseException as exc:
        report['status'] = 'failed'
        report['error'] = repr(exc)
        raise
    finally:
        report['ended_utc'] = utc_now()
        save()


if __name__ == '__main__':
    main()
