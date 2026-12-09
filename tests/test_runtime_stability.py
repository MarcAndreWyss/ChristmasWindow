"""Real-time runtime exercise; measurements are not validated leak thresholds."""
from diagnostic_metadata import metadata, utc_now
import json
import math
import time
from common import APP, ROOT, browser, change, click, os


def main():
    duration = float(os.environ.get('CW_RUNTIME_SECONDS', '60'))
    if not math.isfinite(duration) or duration < 15:
        raise ValueError('CW_RUNTIME_SECONDS must be finite and at least 15')
    output = ROOT / 'runtime-test-output'
    output.mkdir(exist_ok=True)
    report = {'requested_seconds': duration, 'samples': [], 'cycles': 0,
              'visibility_transitions': [], 'status': 'running'}
    report.update(metadata(APP))

    def save():
        (output / 'runtime.json').write_text(json.dumps(report, indent=2) + '\n')
    save()
    try:
        with browser() as page:
            cdp = page.context.new_cdp_session(page)
            cdp.send('Performance.enable')
            report['browser'] = page.context.browser.version
            page.evaluate('''() => {
                const stats = window.__runtimeProbe = {frames: 0, sum: 0, max: 0, last: null};
                function frame(t) {
                    if (stats.last !== null) { const d = t - stats.last; stats.frames++; stats.sum += d; stats.max = Math.max(stats.max, d); }
                    stats.last = t; requestAnimationFrame(frame);
                }
                requestAnimationFrame(frame);
            }''')
            start = time.monotonic()
            def sample():
                cdp.send('HeapProfiler.collectGarbage')
                heap = cdp.send('Runtime.getHeapUsage')
                dom = cdp.send('Memory.getDOMCounters')
                metrics = {m['name']: m['value'] for m in cdp.send('Performance.getMetrics')['metrics']}
                frames = page.evaluate('''() => { const s = window.__runtimeProbe; const r = {...s}; s.frames = s.sum = s.max = 0; s.last = null; return r; }''')
                report['samples'].append({'elapsed_seconds': time.monotonic()-start,
                    'heap_used_bytes_after_gc': heap['usedSize'], 'dom': dom,
                    'document_elements': page.locator('*').count(),
                    'task_seconds': metrics.get('TaskDuration'), 'script_seconds': metrics.get('ScriptDuration'),
                    'raf_intervals': frames['frames'], 'mean_raf_interval_ms': frames['sum']/frames['frames'] if frames['frames'] else None,
                    'max_raf_interval_ms': frames['max']})
                save()
            sample()
            while time.monotonic()-start < duration:
                cycle = report['cycles']
                change(page, 'route', ['right', 'both', 'behind'][cycle % 3])
                click(page, 'windowReset')
                change(page, 'windStrength', ['0.5', '1', '1.5'][cycle % 3])
                change(page, 'uiLanguage', ['de-CH', 'en'][cycle % 2])
                for control in ('enableBitmapCache', 'lightsOn'):
                    initial = page.locator('#'+control).is_checked()
                    click(page, control)
                    page.wait_for_timeout(1500)
                    click(page, control)
                    assert page.locator('#'+control).is_checked() == initial, control
                other = page.context.browser.new_page()
                try:
                    other.bring_to_front()
                    page.wait_for_timeout(500)
                    hidden = page.evaluate('document.visibilityState')
                    page.bring_to_front()
                    page.wait_for_timeout(500)
                    visible = page.evaluate('document.visibilityState')
                    report['visibility_transitions'].append([hidden, visible])
                finally:
                    other.close()
                report['cycles'] += 1
                page.wait_for_timeout(1000)
                sample()
                assert page.locator('#windowSvg').count() == 1
                assert page.locator('#route').input_value() == ['right', 'both', 'behind'][cycle % 3]
                remaining = duration - (time.monotonic()-start)
                if remaining > 0:
                    page.wait_for_timeout(int(min(remaining, 10 if duration <= 60 else 45)*1000))
            sample()
            assert report['cycles'] > 0
            assert sum(s['raf_intervals'] for s in report['samples']) > 0, 'No animation frames observed'
            report['elapsed_seconds'] = time.monotonic()-start
        report['status'] = 'completed'
    except BaseException as exc:
        report['status'] = 'failed'
        report['error'] = repr(exc)
        raise
    finally:
        report['ended_utc'] = utc_now()
        save()
    print('Runtime exercise completed; numeric thresholds and leak conclusions remain pending.')


if __name__ == '__main__':
    main()
