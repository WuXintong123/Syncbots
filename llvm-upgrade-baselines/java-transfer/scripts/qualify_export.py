#!/usr/bin/env python3
"""Validate exported BUMP snapshots with local Java/Maven and original cached jars."""
import argparse
import json
from pathlib import Path
import shutil
import subprocess

from common import digest, lock, record, write
from run_pair import validate


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--bump-export', type=Path, required=True)
    p.add_argument('--output', type=Path, required=True)
    p.add_argument('--java-home', type=Path, required=True)
    p.add_argument('--maven', type=Path, required=True)
    p.add_argument('--timeout', type=int, default=600)
    p.add_argument('--allow-downloads', action='store_true', help='Replenish missing artifacts without changing declared versions')
    args = p.parse_args()
    provenance = json.loads((args.bump_export / 'provenance.json').read_text())
    row = record(provenance['commit'])
    java = subprocess.run([str(args.java_home / 'bin/java'), '-version'], capture_output=True, text=True)
    if f'"{row["javaVersionUsedForReproduction"]}.' not in java.stderr:
        p.error('JDK major mismatch')
    with lock(digest('java:' + row['projectOrganisation'] + '/' + row['project'])[:24] + '.lock', blocking=True):
        args.output.mkdir(parents=True, exist_ok=False)
        states, commands = {}, {}
        for phase in ['pre', 'breaking']:
            source = args.bump_export / phase
            target = args.output / phase
            shutil.copytree(source / 'project', target, ignore=shutil.ignore_patterns('.git', 'target', '*.log'))
            commands[phase] = [str(args.maven.resolve())] + ([] if args.allow_downloads else ['-o']) + ['-Dmaven.repo.local=' + str((source / 'm2/repository').resolve()), 'clean', 'test', '-B']
            states[phase] = validate(commands[phase], target, args.output / (phase + '.log'), args.java_home, args.timeout)
            write(args.output / (phase + '-result.json'), states[phase])
            print(json.dumps({'phase': phase, 'status': states[phase]['status']}), flush=True)
            if phase == 'pre' and not states[phase]['passed']:
                break
        result = {'commit': provenance['commit'], 'pre_passed': states['pre']['passed'],
                  'breaking_status': states.get('breaking', {}).get('status', 'not_run'),
                  'environment': 'original BUMP project/cache exported from OCI; local Java/Maven, no Docker execution',
                  'allow_downloads': args.allow_downloads,
                  'image_provenance': provenance, 'java_version': java.stderr.strip(),
                  'validation_command': commands.get('breaking'),
                  'java_home': str(args.java_home.resolve()),
                  'log_sha256': {f.name: digest(f.read_bytes()) for f in args.output.glob('*.log')}}
        write(args.output / 'qualification.json', result)


if __name__ == '__main__':
    main()
