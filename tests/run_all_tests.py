from pathlib import Path
import argparse, json, os, subprocess, sys, time
parser = argparse.ArgumentParser()
parser.add_argument('--timeout', type=float, default=120)
parser.add_argument('--report', type=Path, default=Path('ci-test-report.json'))
args = parser.parse_args()
if not 0 < args.timeout < float('inf') or not __debug__ or os.environ.get('PYTHONOPTIMIZE'):
    parser.error('Positive finite timeout and enabled assertions required')
tests = sorted(Path(__file__).resolve().parent.glob('test_*.py'))
assert tests, 'No tests discovered'
results = []
for test in tests:
    print(f'\n=== {test.stem} ===', flush=True)
    start = time.monotonic()
    timeout = args.timeout + (float(os.environ.get('CW_PERF_SECONDS', '10')) if test.stem == 'test_performance' else 0)
    if test.stem == "test_runtime_stability":
        timeout += float(os.environ.get("CW_RUNTIME_SECONDS", "60"))
    if test.stem == "test_visual_regression":
        timeout = max(timeout, 900)
    code = None
    try:
        code = subprocess.run([sys.executable, str(test)], timeout=timeout).returncode
        status = 'pass' if code == 0 else 'fail'
    except subprocess.TimeoutExpired:
        status = 'timeout'
    results.append(dict(test=test.stem, status=status, exit_code=code, duration_seconds=round(time.monotonic()-start,3), timeout_seconds=timeout))
    args.report.write_text(json.dumps({'tests':results}, indent=2)+'\n', encoding='utf-8')
    print(status.upper(), flush=True)
sys.exit(any(r['status'] != 'pass' for r in results))
