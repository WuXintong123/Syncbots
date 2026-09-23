#!/usr/bin/env python3
"""Freeze the original o3-mini/P8 failure population; never expose repairs."""
import collections
import csv
import json
from common import ROOT, digest, write


def main():
    source = ROOT / 'vendor/bacardi/results-analysis/RQ1_RQ3/rq1_p8_data.csv'
    rows = [{k.strip(): v.strip() for k, v in row.items()}
            for row in csv.DictReader(source.open())]
    original = json.loads((ROOT / 'data/selection.json').read_text())
    failures = [r['Commit'] for r in rows if r['o3'] in {'COMPILATION_FAILURE', 'TEST_FAILURE'}]
    manifest = {'protocol': 'java-upstream-codex-sol-v2', 'configuration': 'o3-mini + P8',
                'source': str(source.relative_to(ROOT)), 'source_sha256': digest(source.read_bytes()),
                'byam_revision': original['byam_revision'],
                'statuses': dict(collections.Counter(r['o3'] for r in rows)),
                'failures': failures, 'population': len(failures),
                'development': [c for c in original['development'] if c in failures],
                'development_selection': 'previously metadata-selected 5 cases; all in published failure cohort',
                'excluded': [r for r in rows if r['o3'] not in {'COMPILATION_FAILURE', 'TEST_FAILURE'}],
                'scope': 'conditional recovery on published failures, not overall BUMP success rate'}
    target = ROOT / 'data/byam-o3-p8-failures.json'
    if target.exists() and json.loads(target.read_text()) != manifest:
        raise ValueError('Frozen cohort differs')
    write(target, manifest)
    print(json.dumps({k: manifest[k] for k in ['population', 'statuses', 'development']}))


if __name__ == '__main__':
    main()
