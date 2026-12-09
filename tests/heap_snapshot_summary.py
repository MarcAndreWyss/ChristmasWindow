"""Compare endpoint V8 heap snapshots by node type/name (not retained size)."""
import argparse
from collections import Counter
import json
from pathlib import Path


def summarize(path):
    data = json.loads(path.read_text(encoding='utf-8'))
    meta = data['snapshot']['meta']
    fields = meta['node_fields']
    width = len(fields)
    kind, name, size = (fields.index(k) for k in ('type', 'name', 'self_size'))
    detached = fields.index('detachedness') if 'detachedness' in fields else None
    types = meta['node_types'][kind]
    nodes, strings = data['nodes'], data['strings']
    counts, sizes = Counter(), Counter()
    detached_count = 0
    for i in range(0, len(nodes), width):
        key = (types[nodes[i+kind]], strings[nodes[i+name]])
        counts[key] += 1
        sizes[key] += nodes[i+size]
        if detached is not None and nodes[i+detached] == 2:
            detached_count += 1
    return counts, sizes, detached_count if detached is not None else None


def compare(start, end):
    a, sa, da = summarize(start)
    b, sb, db = summarize(end)
    keys = sorted(a.keys() | b.keys(), key=lambda k: (-(sb[k]-sa[k]), k))
    return dict(detached_nodes_start=da, detached_nodes_end=db,
                total_self_bytes_start=sum(sa.values()), total_self_bytes_end=sum(sb.values()),
                largest_positive_self_size_changes=[dict(type=k[0], name=k[1], count_start=a[k], count_end=b[k], self_bytes_delta=sb[k]-sa[k]) for k in keys[:50] if sb[k]>sa[k]])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory', type=Path)
    args = parser.parse_args()
    result = compare(args.directory/'start.heapsnapshot', args.directory/'end.heapsnapshot')
    (args.directory/'heap-summary.json').write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
