#!/usr/bin/env python3
"""Authoritative counted Maven validation for native Codex Java sessions."""
import argparse
import fcntl
import json
from pathlib import Path
import subprocess
import shutil
from common import digest, write
from run_pair import validate
from repair_delivery import source_snapshot, changed_sources


def copy_candidate(repo, destination):
    # Keep repository symlinks intact, including links unused by this build that
    # intentionally point to absent optional/generated files.
    shutil.copytree(repo, destination, symlinks=True,
                    ignore=shutil.ignore_patterns('.git', 'target', '.agents'))


def fingerprint(repo):
    # Include edits, additions and deletions of source/config; ignore generated outputs.
    parts = []
    for path in sorted(repo.rglob('*')):
        if not path.is_file() or any(p in {'target', '.git', '.agents'} for p in path.relative_to(repo).parts):
            continue
        if path.suffix in {'.java', '.xml', '.properties', '.yml', '.yaml', '.json'}:
            parts.append(str(path.relative_to(repo)) + ':' + digest(path.read_bytes()))
    return digest('\n'.join(parts))


def run(config_path, *, host=False):
    config = json.loads(config_path.read_text())
    output, repo = Path(config['output']), Path(config['repo'])
    if config.get('host_only') and not host:
        return {'status': 'host_owned_validation_only', 'passed': False,
                'message': 'Edit source and finish this repair round; only the host may build.'}
    with (output / 'validation.lock').open('a+') as stream:
        fcntl.flock(stream, fcntl.LOCK_EX)
        state_path = output / 'validation-state.json'
        state = json.loads(state_path.read_text()) if state_path.exists() else {'attempts': []}
        current = fingerprint(repo)
        if state['attempts'] and state['attempts'][-1].get('passed') and state['attempts'][-1].get('fingerprint') == current:
            return state['attempts'][-1]
        limit = int(config.get('max_builds', 3))
        if limit < 1:
            raise ValueError('Build limit must be positive')
        if len(state['attempts']) >= limit:
            return {'status': 'budget_exhausted', 'passed': False, 'builds': len(state['attempts'])}
        if 'initial_sources' in config and not changed_sources(config['initial_sources'], source_snapshot(repo)):
            return {'status': 'no_source_changes', 'passed': False, 'builds': len(state['attempts']),
                    'message': 'Apply the patch to Java source first. No build was run.'}
        number = len(state['attempts']) + 1
        entry = {'attempt': number, 'status': 'started', 'fingerprint': current}
        state['attempts'].append(entry)
        write(state_path, state)  # Count even interrupted builds.
        if config.get('snapshot_candidate'):
            snapshot = output / f'validation-{number}-candidate'
            copy_candidate(repo, snapshot)
        log = output / f'validation-{number}.log'
        entry.update(validate(config['command'], repo, log, Path(config['java_home']), config.get('timeout', 1800)))
        entry['log'] = str(log)
        entry['fingerprint_after'] = fingerprint(repo)
        write(state_path, state)
        return entry


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--config', type=Path, required=True)
    args = parser.parse_args()
    result = run(args.config)
    print(json.dumps(result, ensure_ascii=False))
    if result.get('log') and not result.get('passed'):
        text = Path(result['log']).read_text(errors='replace')
        errors = [line for line in text.splitlines() if '[ERROR]' in line or 'FAILURE' in line]
        print('\n'.join(errors) if errors else text[-16000:])
