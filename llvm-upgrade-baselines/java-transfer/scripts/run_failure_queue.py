#!/usr/bin/env python3
"""Native Codex worker; fixed cohort, endpoint and per-repository exclusion."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import time
from common import ROOT, digest, lock, model_arguments, record, write


def main():
    if (ROOT / 'MODEL_EXECUTION_HOLD.json').exists():
        raise SystemExit('Java model execution is on hold pending user confirmation of the prepared cohort.')
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--name', required=True)
    p.add_argument('--state-root', type=Path, default=ROOT / 'results/failure-experiment-v4')
    p.add_argument('--hours', type=float, default=22)
    p.add_argument('--rotation', type=int, default=0)
    p.add_argument('--knowledge-transport', choices=['native', 'mcp-cli'], default='native')
    p.add_argument('--cohort-manifest', type=Path, help='Approved audited cohort instead of historical failures only')
    p.add_argument('--repair-protocol', choices=['iterative', 'one-feedback'], default='iterative')
    model_arguments(p)
    args = p.parse_args()
    state = args.state_root.resolve()
    state.mkdir(parents=True, exist_ok=True)
    if args.cohort_manifest:
        cohort = json.loads(args.cohort_manifest.read_text())
        if not cohort.get('repair_execution_authorized'):
            raise ValueError('Cohort execution is not authorized')
        if cohort.get('execution_protocol', {}).get('name', args.repair_protocol) != args.repair_protocol:
            raise ValueError('Requested repair protocol differs from the approved cohort')
        order = [t['commit'] for t in cohort['selected']]
    else:
        order = json.loads((ROOT / 'data/failure-plan-20.json').read_text())['primary']
    order = order[args.rotation:] + order[:args.rotation]
    output = state / args.name
    output.mkdir(exist_ok=True)
    if (output / 'progress.json').exists():
        previous = json.loads((output / 'progress.json').read_text())
        start, deadline = previous['started_at'], previous['deadline']
    else:
        start = time.time(); deadline = start + args.hours*3600
    results = {c: json.loads((output / c / 'result.json').read_text()) for c in order
               if (output / c / 'result.json').exists()}; skipped = {}
    def report(status, **kw):
        write(output / 'progress.json', {'status': status, 'started_at': start, 'deadline': deadline,
              'completed': results, 'not_run': skipped, 'order': order, **kw})
    while time.time() < deadline:
        if (ROOT / 'MODEL_EXECUTION_HOLD.json').exists():
            report('awaiting_user_confirmation'); return
        changed = False
        for commit in order:
            if commit in results:
                continue
            prepared = state / 'tasks' / (commit + '.json')
            if not prepared.exists():
                continue
            task = json.loads(prepared.read_text())
            if task['status'] in {'preparation_error', 'environment_unqualified', 'source_unavailable', 'qualification_error', 'incomplete_qualification'}:
                skipped[commit] = task; changed = True; continue
            if task['status'] != 'ready':
                continue
            skipped.pop(commit, None)
            target = output / commit
            if (target / 'result.json').exists():
                results[commit] = json.loads((target / 'result.json').read_text()); changed = True; continue
            if target.exists():
                row = record(commit)
                try:
                    with lock(digest('java:' + row['projectOrganisation'] + '/' + row['project'])[:24] + '.lock'):
                        pass
                except BlockingIOError:
                    continue
                report('incomplete_existing_run', commit=commit); return
            if deadline - time.time() < 600:
                report('time_budget_reached'); return
            row = record(commit)
            repository = row['projectOrganisation'] + '/' + row['project']
            try:
                with lock(args.api_lock_name or f'api-{args.api_index}.lock'):
                    pass
                with lock(digest('java:' + repository)[:24] + '.lock'):
                    pass  # Skip tasks occupied by a qualification or development smoke.
                with lock('java-scheduler-' + digest(repository)[:24] + '.lock'):
                    report('running', current=commit, project=task['project'])
                    command = [sys.executable, str(ROOT / 'scripts/run_codex_java.py'), '--commit', commit,
                               '--repository' if task['source_mode']=='git' else '--bump-export', task['source'],
                               '--output', str(target), '--preflight', task['qualification'],
                               '--config', str(args.config.resolve()), '--api-key-file', str(args.api_key_file.resolve()),
                               '--api-index', str(args.api_index), '--timeout', str(min(3600, int(deadline-time.time())))]
                    command += ['--knowledge-transport', args.knowledge_transport]
                    command += ['--knowledge-folder', task['knowledge']]
                    command += ['--repair-protocol', args.repair_protocol]
                    if args.cohort_manifest:
                        command += ['--cohort-manifest', str(args.cohort_manifest.resolve())]
                    if args.api_lock_name:
                        command += ['--api-lock-name', args.api_lock_name]
                    with (output / (commit + '.log')).open('w') as log:
                        code = subprocess.call(command, stdout=log, stderr=subprocess.STDOUT)
                    if (target / 'result.json').exists():
                        results[commit] = json.loads((target / 'result.json').read_text())
                        if results[commit]['status'] == 'agent_error':
                            report('agent_error_requires_inspection', current=commit); return
                    else:
                        report('runner_error', current=commit, exit_code=code); return
                    changed = True
                    report('between_tasks')
            except BlockingIOError:
                continue  # Other model owns this repository; try the next ready task.
        if len(results) + len(skipped) == len(order) and (state / 'preparation-final.json').exists():
            report('completed'); return
        if not changed:
            report('waiting_for_preparation_repository_or_endpoint')
            time.sleep(10)
    report('time_budget_reached')


if __name__ == '__main__':
    main()
