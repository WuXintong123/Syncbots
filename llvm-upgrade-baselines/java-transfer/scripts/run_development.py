#!/usr/bin/env python3
"""Serial no-Docker development pairs; reuse verified qualifications, never outcomes for selection."""
import argparse
import json
from pathlib import Path
import subprocess
import sys

from common import ROOT, knowledge_dir, model_arguments, record, write

CASES = [
    ('docker-adapter', 'd38182a8a0fe1ec039aed97e103864fce717a0be', 'qualify-docker-adapter-export-v2', 'export', 'bump-docker-adapter'),
    ('assertj-vavr', '1cc7071371953a7880c2c2c3a5a32c36af7f88f9', 'qualify-assertj-vavr-v2', 'git', 'assertj-vavr-source'),
    ('nem', '1d43bce1de6a81ac017c233d72f348d3c850299e', 'qualify-nem-compile-v1', 'git', 'nem-source'),
    ('pdb', 'd401e189fb6435110e3dc4ca1a94838f167e7ddf', 'qualify-pdb-v2', 'git', 'pdb-source'),
]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    model_arguments(parser)
    args = parser.parse_args()
    config = ['--config', str(args.config.resolve()), '--api-key-file', str(args.api_key_file.resolve()), '--api-index', str(args.api_index)]
    states = []
    def update(name, commit, status, **extra):
        if states and states[-1]['commit'] == commit:
            states[-1].update(status=status, **extra)
        else:
            states.append({'name': name, 'commit': commit, 'status': status, **extra})
        write(ROOT / 'results/no-docker-development-progress.json', states)
        print(json.dumps(states[-1]), flush=True)

    for name, commit, qualify_name, mode, source in CASES:
        qualification = ROOT / 'results' / qualify_name / 'qualification.json'
        if not qualification.exists():
            update(name, commit, 'qualification_missing'); continue
        q = json.loads(qualification.read_text())
        if not q.get('pre_passed') or q.get('breaking_status') != 'compilation_failure':
            update(name, commit, 'environment_unqualified'); continue
        output = ROOT / 'results' / ('dev-' + name + '-terra-v1')
        if (output / 'pair-result.json').exists():
            update(name, commit, 'completed', output=str(output)); continue
        if output.exists():
            update(name, commit, 'incomplete_existing_run', output=str(output)); return
        cards = knowledge_dir(record(commit)) / 'cards.json'
        if not cards.exists():
            update(name, commit, 'building_knowledge')
            cmd = [sys.executable, str(ROOT / 'scripts/java_knowledge.py'), 'build', '--focus-initial', '--commit', commit, *config]
            with (ROOT / 'results' / ('knowledge-' + name + '-queue.log')).open('w') as log:
                code = subprocess.call(cmd, stdout=log, stderr=subprocess.STDOUT)
            if code:
                update(name, commit, 'knowledge_error', exit_code=code); return
        update(name, commit, 'repairing', output=str(output))
        cmd = [sys.executable, str(ROOT / 'scripts/run_pair.py'), '--commit', commit,
               '--bump-export' if mode == 'export' else '--repository', str(ROOT / 'work' / source),
               '--output', str(output), '--validation-command', json.dumps(q['validation_command']),
               '--java-home', q['java_home'], '--preflight', str(qualification), *config]
        with (ROOT / 'results' / ('pair-' + name + '-queue.log')).open('w') as log:
            code = subprocess.call(cmd, stdout=log, stderr=subprocess.STDOUT)
        if code:
            update(name, commit, 'repair_error', exit_code=code); return
        update(name, commit, 'completed', output=str(output), validation_scope=q.get('validation_scope', 'compile_and_test'))


if __name__ == '__main__':
    main()
