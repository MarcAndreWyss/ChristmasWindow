from diagnostic_metadata import artifact_name, metadata

info = metadata()
info.update(started_utc='2026-12-09T06:54:00+00:00', github_run_number='123', github_run_attempt='2')
for scenario in ('idle', 'cache', 'tabs', 'control', 'reset', 'settings'):
    for duration in ('5', '15', '30', '60'):
        for performance in ('on', 'off'):
            assert artifact_name(info, scenario, duration, performance) == (
                f"runtime-diagnostics-20261209-065400Z-v{info['application_version']}-"
                f"{scenario}-{duration}min-perf-{performance}-run123-attempt2")
assert artifact_name(info, 'mixed', '60', 'default').startswith('extended-runtime-stability-')
print('Diagnostic artifact names verified')
