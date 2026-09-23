#!/usr/bin/env python3
"""Check a BUMP task locally before any repair; record container deviation."""
import argparse
import json
from pathlib import Path
import subprocess

from common import digest, lock, record, write
from run_pair import archive, validate


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--commit', required=True)
    parser.add_argument('--repository', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--maven', type=Path, required=True)
    parser.add_argument('--java-home', type=Path, required=True)
    parser.add_argument('--timeout', type=int, default=1800)
    parser.add_argument('--goal', choices=['test', 'test-compile'], default='test',
                        help='test-compile is a separate compilation-only protocol, not a passing test suite')
    args = parser.parse_args()
    row = record(args.commit)
    repo_name = 'java:' + row['projectOrganisation'] + '/' + row['project']
    command = [str(args.maven.resolve()), 'clean', args.goal, '-B']
    java = subprocess.run([str(args.java_home / 'bin/java'), '-version'], capture_output=True, text=True)
    if f'"{row["javaVersionUsedForReproduction"]}.' not in java.stderr:
        parser.error('Local JDK major must match BUMP metadata')
    with lock(digest(repo_name)[:24] + '.lock', blocking=True):
        args.output.mkdir(parents=True, exist_ok=False)
        states = {}
        for name, revision in [('pre', args.commit + '^'), ('breaking', args.commit)]:
            target = args.output / name
            archive(args.repository, revision, target)
            states[name] = validate(command, target, args.output / (name + '.log'), args.java_home, args.timeout)
            write(args.output / (name + '-result.json'), states[name])
            print(json.dumps({'phase': name, 'status': states[name]['status']}), flush=True)
            # Infrastructure failure in the old version is not a repair failure.
            if name == 'pre' and not states[name]['passed']:
                break
        result = {'commit': args.commit, 'pre_passed': states['pre']['passed'],
                  'validation_scope': 'compile_and_test' if args.goal == 'test' else 'compile_only',
                  'breaking_status': states.get('breaking', {}).get('status', 'not_run'),
                  'environment': 'local Java/Maven reconstruction; NOT original BUMP Docker image',
                  'java_version': java.stderr.strip(), 'validation_command': command,
                  'java_home': str(args.java_home.resolve()),
                  'log_sha256': {p.name: digest(p.read_bytes()) for p in args.output.glob('*.log')},
                  'revisions': {name: subprocess.check_output(['git', '-C', str(args.repository), 'rev-parse', rev], text=True).strip()
                                for name, rev in [('pre', args.commit + '^'), ('breaking', args.commit)]}}
        write(args.output / 'qualification.json', result)


if __name__ == '__main__':
    main()
