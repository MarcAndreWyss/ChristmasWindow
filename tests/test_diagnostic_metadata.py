from diagnostic_metadata import artifact_name, artifact_prefix, metadata

info = metadata()
info.update(started_utc='2026-12-09T06:54:00+00:00', github_run_number='123',
            github_run_attempt='2', git_commit='abcdef0123456789')
prefix = f"ChristmasWindow-v{info['application_version']}-run123-attempt2-abcdef0"
assert artifact_prefix(info) == prefix
for scenario in ('idle', 'cache', 'tabs', 'control', 'reset', 'settings'):
    for duration in ('5', '15', '30', '60'):
        for performance in ('on', 'off'):
            assert artifact_name(info, scenario, duration, performance) == (
                f'{prefix}-runtime-diagnostics-20261209-065400Z-'
                f'{scenario}-{duration}min-perf-{performance}')
assert artifact_name(info, 'mixed', '60', 'default') == (
    f'{prefix}-extended-runtime-stability-20261209-065400Z-mixed-60min-perf-default')
print('Diagnostic artifact names verified')
