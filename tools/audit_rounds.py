"""Original paper cycle-pairing rule, adapted to packaged compressed traces.

Build/test command classification is retained from the original reviewed audit;
cycle pairing is reconstructed from completion events and intervening edits.
"""
import gzip
import hashlib
import json
import re
from pathlib import Path

def group_validation_rounds(row, combined_items, log_path):
    log_path = Path(log_path)
    ends, starts, edits = {}, {}, []
    mutation = re.compile(r"apply_patch|git\s+(?:apply|checkout|restore|reset|cherry-pick)\b|sed\s+-[^\s]*i|perl\s+-[^\s]*i|write_text|write_bytes|\.write\(|open\([^\n]*[\"'](?:w|a|wb)[\"']|(?:^|[;\n])\s*(?:cp|mv|rm|touch)\s|cat\s*>[^>]")
    for line_no, line in enumerate(gzip.decompress(log_path.read_bytes()).decode().splitlines(), 1):
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        item = event.get('item', {})
        if event.get('type') == 'item.started':
            starts[item.get('id')] = line_no
        if event.get('type') != 'item.completed':
            continue
        ends[item.get('id')] = (line_no, item)
        if item.get('type') == 'file_change' and item.get('status') != 'failed':
            edits.append(line_no)
        elif item.get('type') == 'command_execution' and mutation.search(item.get('command', '')):
            edits.append(line_no)
    sequence = []
    for kind, field in [('build', 'build_round_items'), ('test', 'test_round_items')]:
        for items in json.loads(row[field]):
            sequence.append({'kind': kind, 'items': items, 'start': min(starts.get(i, ends[i][0]) for i in items), 'end': max(ends[i][0] for i in items)})
    sequence.sort(key=lambda g: g['start'])
    cycles = []
    pairs = []
    for group in sequence:
        items = group['items']
        if group['kind'] == 'build':
            last = ends[items[-1]][1]
            output = last.get('aggregated_output', '')
            failed = bool(re.search(r'ninja: build stopped: subcommand failed|make(?:\[\d+\])?: \*\*\*|gmake(?:\[\d+\])?: \*\*\*|CMake Error', output))
            cycles.append({'build_items': items, 'test_items': [], 'start': group['start'], 'end': group['end'], 'test_already_bundled': any(i in combined_items for i in items), 'build_succeeded': not failed and last.get('exit_code') == 0})
        else:
            previous = cycles[-1] if cycles else None
            same_candidate = previous and not any(previous['end'] < x < group['start'] for x in edits)
            if previous and previous['build_items'] and previous['build_succeeded'] and not previous['test_items'] and not previous['test_already_bundled'] and same_candidate:
                previous['test_items'] = items
                previous['end'] = group['end']
                pairs.append({'build_items': previous['build_items'], 'test_items': items})
            else:
                cycles.append({'build_items': [], 'test_items': items, 'start': group['start'], 'end': group['end'], 'test_already_bundled': False, 'build_succeeded': False})
    assert sum(bool(c['build_items']) for c in cycles) == row['actual_build_rounds']
    return {'validation_rounds': len(cycles), 'standalone_test_rounds': sum(not c['build_items'] for c in cycles), 'sequential_build_test_pairs': pairs, 'validation_round_items': cycles, 'round_log_path': str(log_path), 'round_log_sha256': hashlib.sha256(log_path.read_bytes()).hexdigest()}
