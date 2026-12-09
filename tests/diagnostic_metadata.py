"""Shared UTC report metadata and unique GitHub artifact names."""
from datetime import datetime, timezone
import os
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def utc_now():
    return datetime.now(timezone.utc).isoformat(timespec='seconds')


def metadata(app=ROOT / 'christmas-window.html'):
    version = re.search(r"const APP_VERSION = '([0-9.]+)';", app.read_text(encoding='utf-8')).group(1)
    return dict(application_version=version, git_commit=os.getenv('GITHUB_SHA'),
                github_run_id=os.getenv('GITHUB_RUN_ID'), github_run_number=os.getenv('GITHUB_RUN_NUMBER'),
                github_run_attempt=os.getenv('GITHUB_RUN_ATTEMPT'), started_utc=utc_now())


def artifact_name(info, scenario, duration, performance):
    stamp = datetime.fromisoformat(info['started_utc']).strftime('%Y%m%d-%H%M%SZ')
    prefix = 'extended-runtime-stability' if scenario == 'mixed' else 'runtime-diagnostics'
    return (f"{prefix}-{stamp}-v{info['application_version']}-{scenario}-{duration}min-"
            f"perf-{performance}-run{info['github_run_number']}-attempt{info['github_run_attempt']}")


if __name__ == '__main__':
    print('artifact=' + artifact_name(metadata(), os.getenv('SCENARIO', 'mixed'),
          os.getenv('DURATION_MINUTES', '60'), os.getenv('PERFORMANCE_MODE', 'default')))
