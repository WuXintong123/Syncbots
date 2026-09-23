#!/usr/bin/env python3
"""Prepare a knowledge-covered stratified sample; NEVER invoke a repair model."""
import collections
import json
import re
import subprocess
import sys
import time
from pathlib import Path

from common import ROOT, record, version_key, write, digest
from java_git_knowledge import build
from prepare_git_failure_tasks import resolve
from prepare_failure_tasks import execute, JAVA, MAVEN

STATE = ROOT / 'results/stratified-git-preparation-v1'
OLD = ROOT / 'results/failure-git-experiment-v1'
TARGETS = {'BUILD_SUCCESS': 5, 'COMPILATION_FAILURE': 11, 'TEST_FAILURE': 4}
EXCLUDE = {'docker-adapter', 'nem'}


def save(commit, **data):
    value = {'commit': commit, 'project': record(commit)['project'], 'updated_at': time.time(), **data}
    write(STATE / 'tasks' / (commit + '.json'), value)
    print(json.dumps(value), flush=True)
    return value


def verified_knowledge(folder, row):
    manifest = json.loads((folder / 'manifest.json').read_text())
    if not manifest.get('upstream_git') or manifest['statistics']['cards'] <= 0:
        raise ValueError('Nonempty upstream Git cards required')
    if manifest['versions'] != version_key(row):
        raise ValueError('Upstream versions do not match task')
    for side, field in [('old', 'previousVersion'), ('new', 'newVersion')]:
        version = manifest['versions'][field]
        ref = manifest['spec'][side + '_ref']
        if not ref.endswith(version) and not ref.endswith(version.replace('.', '_')):
            raise ValueError('Compare ref does not match declared Maven version: ' + ref)
    return manifest


def prepare(commit):
    row = record(commit)
    existing = OLD / 'tasks' / (commit + '.json')
    if existing.exists():
        old = json.loads(existing.read_text())
        if old['status'] == 'environment_unqualified':
            return save(commit, status='excluded', reason='Previously failed environment qualification')
        if old['status'] == 'ready' and old.get('upstream_knowledge_available'):
            verified_knowledge(Path(old['knowledge']), row)
            if old['validation_scope'] != 'compile_and_test':
                return save(commit, status='excluded', reason='Full test qualification required')
            old.pop('commit'); old.pop('project'); old.pop('updated_at', None)
            return save(commit, **old, reused=True)
    save(commit, status='building_upstream_git')
    spec = resolve(row)
    write(STATE / 'specs' / (commit + '.json'), spec)
    # Validate metadata before committing to an expensive history scan.
    for side, field in [('old', 'previousVersion'), ('new', 'newVersion')]:
        version = spec['versions'][field]
        if not spec[side + '_ref'].endswith(version) and not spec[side + '_ref'].endswith(version.replace('.', '_')):
            raise ValueError('BUMP compare ref/version mismatch: ' + spec[side + '_ref'])
    folder = build(spec)
    manifest = verified_knowledge(folder, row)
    save(commit, status='preparing_environment', knowledge=str(folder), cards=manifest['statistics']['cards'])
    mode = 'git'; source = ROOT / 'work/stratified-v1' / commit
    source.parent.mkdir(parents=True, exist_ok=True)
    if not (source / '.git').exists():
        subprocess.run(['git', 'init', '-q', str(source)], check=True)
        subprocess.run(['git', '-C', str(source), 'remote', 'add', 'origin',
                        f"https://github.com/{row['projectOrganisation']}/{row['project']}.git"], check=True)
    code = execute(['git', '-C', str(source), 'fetch', '-q', '--depth=2', 'origin', commit],
                   STATE / (commit + '-fetch.log'), 300)
    if code:
        mode = 'export'; source = ROOT / 'work/stratified-oci-v1' / commit
        if not (source / 'provenance.json').exists():
            code = execute([sys.executable, str(ROOT / 'scripts/export_bump.py'), '--commit', commit,
                            '--output', str(source)], STATE / (commit + '-export.log'), 1200)
            if code:
                return save(commit, status='excluded', reason='Source unavailable', exit_code=code)
    qualification_dir = STATE / 'qualifications' / commit
    qualification = qualification_dir / 'qualification.json'
    if not qualification.exists():
        if qualification_dir.exists():
            return save(commit, status='excluded', reason='Incomplete prior qualification requires inspection')
        command = [sys.executable, str(ROOT / 'scripts' / ('qualify_local.py' if mode == 'git' else 'qualify_export.py')),
                   '--output', str(qualification_dir), '--maven', str(MAVEN), '--java-home', str(JAVA), '--timeout', '900']
        command += ['--commit', commit, '--repository', str(source)] if mode == 'git' else ['--bump-export', str(source), '--allow-downloads']
        code = execute(command, STATE / (commit + '-qualification.log'), 1900)
        if code or not qualification.exists():
            return save(commit, status='excluded', reason='Qualification error', exit_code=code)
    q = json.loads(qualification.read_text())
    if q['commit'] != commit or not q['pre_passed'] or q['breaking_status'] not in {'compilation_failure', 'test_failure'}:
        return save(commit, status='excluded', reason='Environment did not reproduce clean old and failing new version',
                    qualification=str(qualification))
    return save(commit, status='ready', source_mode=mode, source=str(source), qualification=str(qualification),
                validation_scope='compile_and_test', knowledge=str(folder), upstream_knowledge_available=True)


def main():
    STATE.mkdir(parents=True, exist_ok=True)
    write(STATE / 'EXECUTION_REQUIRES_USER_CONFIRMATION.json', {
        'repair_execution_authorized': False,
        'instruction': 'Prepare environment and upstream Git cards, present final 20 cases, then ask user before any model repair.'})
    plan = json.loads((ROOT / 'data/proportional-git-plan-20.json').read_text())
    candidates = {c['commit']: c for c in plan['candidates']}
    # User explicitly retains all previously qualified cases with Git knowledge except NEM.
    retained = []
    for p in sorted((OLD / 'tasks').glob('*.json')):
        t = json.loads(p.read_text())
        if t['status'] == 'ready' and t.get('upstream_knowledge_available') and t['project'].lower() not in EXCLUDE:
            retained.append(t['commit'])
    order = retained + [c['commit'] for c in plan['candidates'] if c['commit'] not in retained]
    write(STATE / 'selection-policy.json', {'targets': TARGETS, 'retained': retained,
        'excluded_projects': sorted(EXCLUDE), 'order': order, 'new_candidate_order': plan['seed'],
        'selection': 'retain user-requested prepared cases; then first qualifying candidates in frozen order per stratum',
        'model_outputs_used_for_selection': False,
        'development_policy': 'Retained development cases explicitly flagged; no claim of untouched formal sample.'})
    selected = []; counts = collections.Counter(); exclusions = []
    for commit in order:
        candidate = candidates[commit]; status = candidate['historical_status']
        if counts[status] >= TARGETS[status] or candidate['project'].lower() in EXCLUDE:
            continue
        path = STATE / 'tasks' / (commit + '.json')
        task = json.loads(path.read_text()) if path.exists() else {}
        if task.get('status') not in {'ready', 'excluded'}:
            try:
                task = prepare(commit)
            except Exception as error:
                task = save(commit, status='excluded', reason=type(error).__name__ + ': ' + str(error)[:500])
        if task['status'] == 'ready':
            selected.append({**candidate, **task, 'retained': commit in retained})
            counts[status] += 1
        else:
            exclusions.append(task)
        write(STATE / 'progress.json', {'status': 'preparing', 'selected': selected, 'counts': dict(counts),
                                      'targets': TARGETS, 'exclusions': exclusions})
        if dict(counts) == TARGETS:
            break
    final = {'status': 'ready_awaiting_user_confirmation' if dict(counts) == TARGETS else 'insufficient_qualified_candidates',
             'repair_execution_authorized': False, 'selected': selected, 'counts': dict(counts), 'targets': TARGETS,
             'exclusions': exclusions, 'finished_at': time.time()}
    write(STATE / 'progress.json', final)
    write(STATE / 'preparation-final.json', final)
    print(json.dumps({'status': final['status'], 'counts': dict(counts)}), flush=True)


if __name__ == '__main__':
    main()
