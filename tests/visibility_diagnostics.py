"""Classify native visibility evidence without masking application failures."""


def classify(operation):
    events = operation['visibility_events']
    if operation['background'] != 'hidden' and 'hidden' not in events:
        if operation['foreground'] != 'visible':
            raise RuntimeError('Browser did not return to visible state')
        return 'inconclusive'
    if not operation['visibility_validated']:
        raise RuntimeError('Incomplete native visibility transition')
    before, after = operation['hidden_start'], operation['hidden_end']
    if abs(after['simulation']['time_seconds'] - before['simulation']['time_seconds']) > 0.001:
        raise RuntimeError('Simulation advanced while hidden')
    if after['performance']['sample_count'] != before['performance']['sample_count']:
        raise RuntimeError('Performance recording advanced while hidden')
    resumed = operation['resumed']['simulation']['time_seconds'] - after['simulation']['time_seconds']
    if not 0 < resumed <= 3:
        raise RuntimeError('Simulation did not resume normally after backgrounding')
    return 'completed'
