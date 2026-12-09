from copy import deepcopy
from visibility_diagnostics import classify

missing = dict(background='visible', foreground='visible', visibility_events=[], visibility_validated=False)
assert classify(missing) == 'inconclusive'
valid = dict(background='hidden', foreground='visible', visibility_events=['hidden', 'visible'], visibility_validated=True,
             hidden_start=dict(simulation=dict(time_seconds=10), performance=dict(sample_count=5)),
             hidden_end=dict(simulation=dict(time_seconds=10), performance=dict(sample_count=5)),
             resumed=dict(simulation=dict(time_seconds=11)))
assert classify(valid) == 'completed'
for change in ('clock', 'samples', 'resume', 'transition'):
    op = deepcopy(valid)
    if change == 'clock': op['hidden_end']['simulation']['time_seconds'] += 1
    if change == 'samples': op['hidden_end']['performance']['sample_count'] += 1
    if change == 'resume': op['resumed']['simulation']['time_seconds'] = 20
    if change == 'transition': op['visibility_validated'] = False
    try:
        classify(op)
    except RuntimeError:
        pass
    else:
        raise AssertionError(change)
print('Native visibility classification verified')
