#!/usr/bin/env python3
"""Apply exact source replacements from a JSON list on stdin; never builds."""
import argparse
import json
from pathlib import Path
import sys


def apply_edits(repo, edits):
    repo = repo.resolve()
    pending = {}
    if not isinstance(edits, list) or not edits:
        raise ValueError('Expected a nonempty list of {path, old, new} replacements')
    for edit in edits:
        relative = Path(edit['path'])
        path = repo / relative
        if (relative.is_absolute() or '..' in relative.parts or path.is_symlink()
                or not path.resolve().is_relative_to(repo) or path.suffix != '.java'
                or any(x in {'.git', 'target', '.agents'} for x in relative.parts)):
            raise ValueError('Only Java source paths inside the checkout are allowed')
        source = pending.get(path, path.read_text())
        old, new = edit['old'], edit['new']
        if not isinstance(old, str) or not isinstance(new, str) or not old or old == new:
            raise ValueError('old and new must be distinct strings and old must be nonempty')
        if source.count(old) != 1:
            raise ValueError(f'{relative}: old text must match exactly once; no files changed')
        pending[path] = source.replace(old, new, 1)
    # Validate the complete batch before writing any source.
    for path, source in pending.items():
        path.write_text(source)
    return {'status': 'source_files_updated', 'paths': sorted(str(p.relative_to(repo)) for p in pending)}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', type=Path, required=True)
    args = parser.parse_args()
    try:
        print(json.dumps(apply_edits(args.repo, json.load(sys.stdin))))
    except (ValueError, KeyError, OSError) as error:
        print(json.dumps({'status': 'edit_rejected', 'error': str(error)}))
        raise SystemExit(1)
