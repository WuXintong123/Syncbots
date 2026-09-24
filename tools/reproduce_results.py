#!/usr/bin/env python3
"""Recompute frozen paper metrics; do not modify source observations."""
import argparse
from collections import Counter
import csv
import json
from decimal import Decimal
from audit_rounds import group_validation_rounds
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def compute(root=ROOT):
    data = root / 'experiments'
    snapshot = json.loads((data / 'paper/latest_completed_snapshot.json').read_text())
    cohort = {json.loads(line)['instance_id'] for line in (data / 'datasets/qualified-dataset-iree70-v1-20260917/all-qualified.jsonl').read_text().splitlines() if line.strip()}
    assert len(cohort) == 132
    summary, exported = {}, []
    names = {'category1': 'No compilation feedback', 'category2': 'No knowledge guidance', 'category3': 'SyncBots'}
    for category, audits in snapshot['rq2']['audits'].items():
        assert {r['instance_id'] for r in audits} == cohort
        rows = []
        for audit in audits:
            method = 'SyncBots' if category == 'category3' else category
            bundled = {item for c in audit['validation_round_items'] if c['test_already_bundled'] for item in c['build_items']}
            rebuilt = group_validation_rounds(audit, bundled, data/'llvm/raw'/method/audit['instance_id']/'codex_stdout.log.gz')
            assert rebuilt['validation_round_items'] == audit['validation_round_items'], audit['instance_id']
            cycles = rebuilt['validation_round_items']
            builds = sum(bool(c['build_items']) for c in cycles)
            rounds = len(cycles)
            assert builds == audit['actual_build_rounds']
            assert rounds == audit['validation_rounds']
            # Each completed build/test command belongs to exactly one cycle.
            for kind in ['build', 'test']:
                grouped = [item for c in cycles for item in c[kind + '_items']]
                original = [item for group in json.loads(audit[kind + '_round_items']) for item in group]
                assert Counter(grouped) == Counter(original)
                assert len(grouped) == len(set(grouped))
            method = 'SyncBots' if category == 'category3' else category
            raw = json.loads((data / 'llvm/raw' / method / audit['instance_id'] / 'result.json').read_text())
            assert raw['status'] == audit['status']
            passed = raw['status'] == 'pass' and raw['build_ok'] is True and raw['test_ok'] is True
            within = builds <= 3 and rounds <= 4
            row = {'method': names[category], 'historical_category': category, 'instance_id': audit['instance_id'],
                   'repo': audit['repo'], 'raw_final_pass': passed, 'build_rounds': builds,
                   'validation_rounds': rounds, 'within_budget': within, 'budget_pass': passed and within,
                   'reason': 'within_budget' if within else 'build_cap_exceeded' if builds > 3 else 'validation_cap_exceeded'}
            rows.append(row); exported.append(row)
        summary[names[category]] = {}
        for repo in ['overall'] + sorted({r['repo'] for r in rows}):
            rs = rows if repo == 'overall' else [r for r in rows if r['repo'] == repo]
            expected = snapshot['rq2']['summary'][category][repo]
            successes = [r for r in rs if r['budget_pass']]
            result = {'tasks': len(rs), 'raw_final_passed': sum(r['raw_final_pass'] for r in rs),
                      'budget_passed': len(successes), 'pass_percent': round(100 * len(successes) / len(rs), 1),
                      'over_budget_tasks': sum(not r['within_budget'] for r in rs),
                      'over_budget_raw_passes': sum(r['raw_final_pass'] and not r['within_budget'] for r in rs),
                      'pass_at_n': {str(n): sum(r['validation_rounds'] <= n for r in successes) if category != 'category1' else None for n in range(1, 5)}}
            assert result['budget_passed'] == expected['budget_passed'], (category, repo)
            assert result['pass_at_n'] == expected['pass_at_n'], (category, repo)
            summary[names[category]][repo] = result
    assert [summary[n]['overall']['budget_passed'] for n in ['SyncBots','No knowledge guidance','No compilation feedback']] == [115,102,89]
    with (data/'paper/rq1-request-costs.csv').open(encoding='utf-8-sig') as source:
        costs = [r for r in csv.DictReader(source) if r['category']=='category3']
    total_cost = sum((Decimal(r['official_usd']) for r in costs), Decimal(0))
    assert abs(float(total_cost) - snapshot['rq1']['paper_estimated_cost_usd']) < 1e-8
    missing_usage = sum(int(r['missing']) for r in costs)
    assert missing_usage == 73
    daily = sum(sum((Decimal(r['official_usd']) for r in costs if r['repo']==repo.split('/')[-1]), Decimal(0)) / (365 if repo=='iree-org/iree' else 730) for repo in snapshot['rq2']['repository_tasks']) / 5
    main_metrics = {'mean_cost_usd': float(total_cost/132), 'mean_daily_cost_usd': float(daily),
                    'missing_usage_requests': missing_usage,
                    'mean_validation_rounds': sum(r['validation_rounds'] for r in exported if r['historical_category']=='category3')/132}
    assert round(main_metrics['mean_cost_usd'],2)==3.51
    assert round(main_metrics['mean_daily_cost_usd'],3)==0.193
    assert round(main_metrics['mean_validation_rounds'],2)==2.39
    cross = json.loads((data/'paper/rq3_cross_model.json').read_text())
    selected = set(cross['selected_ids'])
    for model in cross['models']:
        if model['model'] == 'GPT-5.6-Sol':
            passed = sum(r['budget_pass'] for r in exported if r['historical_category']=='category3' and r['instance_id'] in selected)
        else:
            batch = model['result_source'].split('/results/')[1].split('/')[0]
            progress = json.loads((data/'cross-model'/batch/'progress.json').read_text())['tasks']
            assert {r['instance_id'] for r in progress} == selected
            passed = 0
            for r in progress:
                result = json.loads((data/'cross-model'/batch/r['instance_id']/'result.json').read_text())
                assert result['passed'] == r['passed']
                passed += result['passed']
        assert passed == model['passed']
    no_k = json.loads((data/'paper/rq3_same_task_no_knowledge.json').read_text())
    assert sum(r['budget_pass'] for r in exported if r['historical_category']=='category2' and r['instance_id'] in selected) == no_k['passed'] == 16
    java = json.loads((data/'paper/rq3_java_transfer.json').read_text())
    progress = json.loads((data/'java/selected-20/selected-20-progress.json').read_text())['completed']
    original = json.loads((data/'java/run/progress.json').read_text())['completed']
    comparison = json.loads((data/'java/selected-20/comparison-summary.json').read_text())
    assert comparison['cases'] == java['cases']
    assert set(progress) == set(original) == {c['commit'] for c in java['cases']}
    with (data/'java/byam-rq1-p8.csv').open() as source:
        baseline = {r['Commit']: r[' o3'] for r in csv.DictReader(source)}
    assert sum(baseline[c['commit']] == 'BUILD_SUCCESS' for c in java['cases']) == 5
    assert sum(baseline[c['commit']] == 'TEST_FAILURE' for c in java['cases']) == 4
    assert sum(c['is_retest'] for c in java['cases']) == 2
    for case in java['cases']:
        result = progress[case['commit']]
        if 'retry-open-pdf-sign' in case['result_source']:
            source = data/'java/selected-20/additional-retry'/case['commit']/'result.json'
        elif case['is_retest']:
            source = data/'java/selected-20/retests'/case['commit']/'result.json'
        else:
            source = data/'java/run'/case['commit']/'result.json'
        archived = json.loads(source.read_text())
        assert baseline[case['commit']] == case['byam_o3_p8']
        assert result['status'] == archived['status'] == case['ours']
        assert result['validation']['status'] == archived['validation']['status'] == case['raw_validation_status']
        assert result['agent_builds'] == case['agent_visible_builds']
        assert result['platform_builds'] == case['platform_builds']
        assert result['protocol_valid'] == archived['protocol_valid'] == case['protocol_valid']
        assert original[case['commit']]['status'] == case['original_status']
        assert case['build_pass'] == (case['raw_validation_status'] in {'passed', 'test_failure'})
        assert case['tests_pass'] == (case['raw_validation_status'] == 'passed')
        if case['is_retest']:
            assert case['original_status'] in {'protocol_violation', 'no_source_changes'}
            assert archived['source_changes']
        if case['commit'].startswith('4a3efad6'):
            assert not archived['protocol_valid'] and archived['reintroduced_upstream_types']
            assert case['raw_validation_status'] == 'test_failure'
    assert dict(Counter(c['ours'] for c in java['cases'])) == java['ours_counts']
    assert java['ours_counts'] == {'compilation_failure': 9, 'passed': 6, 'protocol_violation': 1, 'test_failure': 4}
    assert dict(Counter(c['raw_validation_status'] for c in java['cases'])) == java['raw_validation_counts']
    assert java['raw_validation_counts'] == {'compilation_failure': 9, 'passed': 6, 'test_failure': 5}
    assert java['test_passes'] == {'byam': 5, 'ours': sum(c['tests_pass'] for c in java['cases'])}
    assert java['build_passes'] == {'byam': 9, 'ours': sum(c['build_pass'] for c in java['cases'])} == {'byam': 9, 'ours': 11}
    assert sum(c['build_pass'] and c['protocol_valid'] for c in java['cases']) == 10
    assert java['valid_build_passes'] == {'byam': 9, 'ours': 10}
    return {'main_metrics': main_metrics, 'llvm': summary, 'cross_model': cross['models'], 'java': {'outcomes': java['ours_counts'], 'raw_validation_outcomes': java['raw_validation_counts'], 'test_passes': java['test_passes'], 'build_passes': java['build_passes'], 'valid_build_passes': java['valid_build_passes']},
            'definition': 'At most 3 completed build rounds and 4 composite validation rounds. A successful build and following test on the same candidate count once. Independent final scoring is excluded, matching the paper. Raw over-budget results are retained and excluded from budget-pass counts.'}, exported


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=ROOT/'experiments/derived')
    args = parser.parse_args()
    summary, rows = compute()
    args.output.mkdir(parents=True, exist_ok=True)
    (args.output/'summary.json').write_text(json.dumps(summary, indent=2)+'\n')
    with (args.output/'task-outcomes.csv').open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
    for method, values in summary['llvm'].items():
        r = values['overall']; print(f"{method}: {r['budget_passed']}/{r['tasks']} ({r['pass_percent']}%)")
    print('Cross-model: 19/20, 17/20, 13/20; Java tests: 6/20 vs 5/20; final build passes: 11/20 vs 9/20')
    print('Paper consistency checks passed; derived files written to', args.output.relative_to(ROOT) if args.output.is_relative_to(ROOT) else args.output)


if __name__ == '__main__': main()
