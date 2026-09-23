#!/usr/bin/env python3
"""Prepare the fixed 20 historical failures independently of model outcomes."""
import json
from pathlib import Path
import signal
import subprocess
import sys
import time
from common import ROOT, record, version_key, write
from upstream_java import build

STATE = ROOT / 'results/failure-experiment-v4'
JAVA = ROOT / 'tools/jdk-11.0.32.1+1'
MAVEN = ROOT / 'tools/apache-maven-3.8.6/bin/mvn'
KNOWN = {
 'docker-adapter': ('export', 'bump-docker-adapter', 'qualify-docker-adapter-export-v2'),
 'assertj-vavr': ('git', 'assertj-vavr-source', 'qualify-assertj-vavr-v2'),
 'cdi-test': ('git', 'cdi-test-source', 'qualify-cdi-v2'),
 'nem': ('git', 'nem-source', 'qualify-nem-compile-v1'),
 'pdb': ('git', 'pdb-source', 'qualify-pdb-v2'),
}


def save(commit, status, **kwargs):
    path = STATE / 'tasks' / (commit + '.json')
    value = {'commit': commit, 'status': status, 'updated_at': time.time(), **kwargs}
    temporary = path.with_suffix('.tmp')
    write(temporary, value); temporary.replace(path)
    print(json.dumps(value), flush=True)


def execute(command, log, timeout):
    with log.open('w') as out:
        process = subprocess.Popen(command, stdout=out, stderr=subprocess.STDOUT, start_new_session=True,
                                   env=__import__('os').environ | {'GIT_TERMINAL_PROMPT': '0'})
        try:
            return process.wait(timeout=timeout)
        except subprocess.TimeoutExpired:
            __import__('os').killpg(process.pid, signal.SIGKILL); process.wait()
            return 124


def prepare(commit):
    row = record(commit); name = row['project']
    save(commit, 'preparing_environment', project=name)
    if name in KNOWN:
        mode, source_name, qualification_name = KNOWN[name]
        source = ROOT / 'work' / source_name
        qualification = ROOT / 'results' / qualification_name / 'qualification.json'
    else:
        mode = 'git'; source = ROOT / 'work/failure-v4' / commit
        source.parent.mkdir(parents=True, exist_ok=True)
        if not (source / '.git').exists():
            subprocess.run(['git', 'init', '-q', str(source)], check=True)
            subprocess.run(['git', '-C', str(source), 'remote', 'add', 'origin',
                            f"https://github.com/{row['projectOrganisation']}/{name}.git"], check=True)
        code = execute(['git', '-C', str(source), 'fetch', '-q', '--depth=2', 'origin', commit],
                       STATE / (commit + '-fetch.log'), 300)
        if code:
            mode = 'export'; source = ROOT / 'work/failure-oci-v4' / commit
            if not (source / 'provenance.json').exists():
                code = execute([sys.executable, str(ROOT / 'scripts/export_bump.py'), '--commit', commit,
                                '--output', str(source)], STATE / (commit + '-export.log'), 1200)
                if code:
                    save(commit, 'source_unavailable', project=name, exit_code=code); return
        qualification_dir = STATE / 'qualifications' / commit
        qualification = qualification_dir / 'qualification.json'
        if not qualification.exists():
            if qualification_dir.exists():
                save(commit, 'incomplete_qualification', project=name); return
            command = [sys.executable, str(ROOT / 'scripts' / ('qualify_local.py' if mode == 'git' else 'qualify_export.py')),
                       '--output', str(qualification_dir), '--maven', str(MAVEN), '--java-home', str(JAVA), '--timeout', '900']
            command += ['--commit', commit, '--repository', str(source)] if mode == 'git' else ['--bump-export', str(source), '--allow-downloads']
            code = execute(command, STATE / (commit + '-qualification.log'), 1900)
            if code or not qualification.exists():
                save(commit, 'qualification_error', project=name, exit_code=code); return
    q = json.loads(qualification.read_text())
    if q.get('commit') != commit or not q.get('pre_passed') or q.get('breaking_status') != 'compilation_failure':
        save(commit, 'environment_unqualified', project=name, qualification=str(qualification)); return
    save(commit, 'building_upstream_knowledge', project=name)
    folder = build(version_key(row), JAVA / 'bin/javap')
    save(commit, 'ready', project=name, source_mode=mode, source=str(source),
         qualification=str(qualification), knowledge=str(folder),
         validation_scope=q.get('validation_scope', 'compile_and_test'))


def main():
    STATE.mkdir(parents=True, exist_ok=True)
    ids = json.loads((ROOT / 'data/failure-plan-20.json').read_text())['primary']
    started = time.time()
    for commit in ids:
        state = STATE / 'tasks' / (commit + '.json')
        if state.exists() and json.loads(state.read_text())['status'] in {'ready', 'environment_unqualified', 'source_unavailable'}:
            continue
        try:
            prepare(commit)
        except Exception as error:
            # No API credentials participate in preparation.
            save(commit, 'preparation_error', error_type=type(error).__name__, message=str(error)[:400])
    write(STATE / 'preparation-complete.json', {'completed_at': time.time(), 'duration_sec': time.time()-started})


if __name__ == '__main__':
    main()
