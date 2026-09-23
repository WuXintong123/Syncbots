#!/usr/bin/env python3
"""Report historical failure recovery, environment exclusions, and model costs."""
import csv
import json
from pathlib import Path
from common import ROOT, write


def main():
    state = ROOT / 'results/failure-experiment-v4'
    source = ROOT / 'vendor/bacardi/results-analysis/RQ1_RQ3/rq1_p8_data.csv'
    historical = {r['Commit']: {k.strip(): v for k, v in r.items()} for r in csv.DictReader(source.open())}
    plan = json.loads((ROOT / 'data/failure-plan-20.json').read_text())['primary']
    rows = []
    for commit in plan:
        prep = state / 'tasks' / (commit + '.json')
        task = json.loads(prep.read_text()) if prep.exists() else {'status': 'pending'}
        row = {'commit': commit, 'project': task.get('project'), 'preparation': task['status'],
               'scope': task.get('validation_scope'), 'byam_o3_p8': historical[commit]['o3']}
        for arm in ['o3', 'sol']:
            folder = state / arm / commit
            result = folder / 'result.json'
            if result.exists():
                r = json.loads(result.read_text())
                row[arm] = {k: r.get(k) for k in ['status', 'passed', 'validation_passed', 'protocol_valid', 'knowledge_calls']}
                validation = folder / 'validation-state.json'
                row[arm]['builds'] = len(json.loads(validation.read_text())['attempts']) if validation.exists() else 0
            else:
                row[arm] = {'status': 'running' if folder.exists() else 'pending'}
        rows.append(row)
    summary = {'protocol': 'java-upstream-codex-v4', 'planned': len(plan), 'rows': rows,
               'interpretation': 'conditional recovery among published o3-mini/P8 failures; compilation-only separate; Sol cross-model'}
    write(state / 'summary.json', summary)
    for row in rows:
        print(row['project'] or row['commit'][:8], row['preparation'], row['o3']['status'], row['sol']['status'])


if __name__ == '__main__':
    main()
