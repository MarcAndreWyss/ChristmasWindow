"""Deterministic screenshot capture and exact RGB comparison; never update baselines."""
import hashlib
import json
import os
import platform
import shutil
import subprocess
from pathlib import Path
from PIL import Image, ImageChops
from common import APP, ROOT, sync_playwright, change, click
from test_animation_regression import CLOCK

VISUAL = ROOT / 'tests/visual'
OUTPUT = ROOT / 'visual-test-output'


def capture(browser, scenario, destination):
    width, height = scenario['viewport']
    page = browser.new_page(viewport={'width': width, 'height': height},
                            device_scale_factor=1, locale='en-US', timezone_id='UTC')
    errors = []
    page.on('pageerror', lambda error: errors.append(str(error)))
    try:
        html = APP.read_text(encoding='utf-8')
        seed = "selectRandomSource(new URLSearchParams(window.location.search).get('seed'))"
        assert html.count(seed) == 1
        page.set_content(html.replace(seed, "selectRandomSource('12345')")
                         .replace('<script>', CLOCK + '<script>', 1), wait_until='domcontentloaded')
        change(page, 'uiLanguage', scenario['language'])
        assert page.locator('html').get_attribute('lang') == scenario['language']
        for control, desired in {'perfOn': False, **scenario.get('checks', {})}.items():
            if page.locator('#' + control).is_checked() != desired:
                click(page, control)
            assert page.locator('#' + control).is_checked() == desired
        for control, value in scenario.get('values', {}).items():
            change(page, control, value)
        page.evaluate('n => { for(let i=1;i<=n;i++) window.testStep(i*1000/60); }', scenario['frame'])
        page.evaluate('document.fonts.ready')
        # Exclude the release identifier and volatile diagnostic readings, not scene content.
        page.add_style_tag(content='#applicationVersion, #workspaceDiagnostics { visibility: hidden !important; }')
        assert not errors, errors
        page.screenshot(path=str(destination), animations='disabled', caret='hide', timeout=15000)
        assert not errors, errors
    finally:
        page.close()


def compare(reference, actual, diff):
    with Image.open(reference) as left, Image.open(actual) as right:
        left, right = left.convert('RGB'), right.convert('RGB')
        assert left.size == right.size, f'Screenshot dimensions differ: {left.size} / {right.size}'
        delta = ImageChops.difference(left, right)
        mask = ImageChops.lighter(ImageChops.lighter(*delta.split()[:2]), delta.split()[2]).point(lambda v: 255 if v else 0)
        changed = mask.histogram()[255]
        if changed:
            overlay = Image.composite(Image.new('RGB', left.size, 'red'), left.convert('L').convert('RGB'), mask)
            overlay.save(diff)
        return changed


def main():
    scenarios = json.loads((VISUAL / 'scenarios.json').read_text())
    assert scenarios and len({s['id'] for s in scenarios}) == len(scenarios)
    baselines = VISUAL / 'baselines'
    expected = {s['id'] + '.png' for s in scenarios}
    manifest = dict(line.split()[::-1] for line in (baselines / 'SHA256SUMS').read_text().splitlines())
    assert set(manifest) == expected, 'Baseline manifest does not match scenarios'
    assert {p.name for p in baselines.glob('*.png')} == expected, 'Missing or unexpected baseline PNGs'
    for name, digest in manifest.items():
        assert hashlib.sha256((baselines / name).read_bytes()).hexdigest() == digest, f'Baseline checksum mismatch: {name}'
    if OUTPUT.exists():
        shutil.rmtree(OUTPUT)
    OUTPUT.mkdir()
    results = []
    failures = []
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or None, args=['--no-sandbox'])
        metadata = {'browser': browser.version, 'platform': platform.platform(),
                    'ci_image': os.environ.get('ImageVersion'), 'seed': 12345}
        try:
            metadata['fonts'] = subprocess.check_output(['fc-list'], text=True).splitlines()
            metadata['fonts'].sort()
        except (OSError, subprocess.CalledProcessError):
            metadata['fonts'] = None
        (OUTPUT / 'environment.json').write_text(json.dumps(metadata, indent=2))
        try:
            for scenario in scenarios:
                name = scenario['id']
                actual = OUTPUT / f'{name}-actual.png'
                repeat = OUTPUT / f'{name}-repeat.png'
                capture(browser, scenario, actual)
                capture(browser, scenario, repeat)
                changed = compare(actual, repeat, OUTPUT / f'{name}-repeat-diff.png')
                result = {'scenario': name, 'repeat_changed_pixels': changed}
                baseline = VISUAL / 'baselines' / f'{name}.png'
                if changed:
                    failures.append(f'{name}: {changed} non-repeatable pixels')
                changed = compare(baseline, actual, OUTPUT / f'{name}-diff.png')
                if changed:
                    shutil.copyfile(baseline, OUTPUT / f'{name}-reference.png')
                    failures.append(f'{name}: {changed} changed pixels')
                result['baseline_changed_pixels'] = changed
                results.append(result)
                (OUTPUT / 'results.json').write_text(json.dumps(results, indent=2))
        finally:
            browser.close()
    assert not failures, '\n'.join(failures)
    print('All approved baselines checked with zero pixel tolerance.')


if __name__ == '__main__':
    main()
