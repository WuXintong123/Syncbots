#!/usr/bin/env python3
"""Replay original Byam P8 initial inputs; one batch per arm, optional local validation.

The replay runner is NOT a replacement claim for the native Byam extractor.
Only first-batch prompts and untouched source are used, never published repairs.
"""
import argparse
import io
import json
import os
from pathlib import Path
import re
import signal
import shutil
import subprocess
import tarfile
import time

from common import ROOT, call_model, digest, lock, model_arguments, record, write
from java_knowledge import augment


def parse_java(response):
    blocks = re.findall(r'```java\s*\n(.*?)```', response, re.S)
    if not blocks or not blocks[-1].strip():
        raise ValueError('No complete fenced Java class')
    result = blocks[-1]
    if re.search(r'(?im)^\s*//\s*\.\.\.\s*\(?rest of', result):
        raise ValueError('Truncated replacement placeholder')
    return result


def validate(command, checkout, log, java_home, timeout):
    environment = dict(os.environ)
    tool_paths = [str(Path(command[0]).resolve().parent)]
    if java_home:
        environment['JAVA_HOME'] = str(java_home.resolve())
        tool_paths.insert(0, str(java_home.resolve() / 'bin'))
    # Tests may invoke Maven/Java themselves (e.g. Spoon's MavenLauncher).
    # Use the same qualified tools for those subprocesses as for the outer build.
    environment['PATH'] = os.pathsep.join(tool_paths + [environment.get('PATH', '')])
    started = time.monotonic()
    with log.open('w') as out:
        process = subprocess.Popen(command, cwd=checkout, env=environment, stdout=out,
                                   stderr=subprocess.STDOUT, start_new_session=True)
        try:
            code = process.wait(timeout=timeout)
        except subprocess.TimeoutExpired:
            os.killpg(process.pid, signal.SIGKILL)
            process.wait()
            return {'status': 'timeout', 'passed': False, 'duration_sec': time.monotonic() - started}
    text = re.sub(r'\x1b\[[0-9;]*m', '', log.read_text(errors='replace'))
    diagnostics = sorted(set(re.findall(r'^\[ERROR\] (.*?\.java):\[(\d+),(\d+)\] (.*)$', text, re.M)))
    if code == 0:
        status = 'passed'
    elif diagnostics or 'COMPILATION ERROR' in text:
        status = 'compilation_failure'
    elif 'There are test failures' in text or 'There was an error in the forked process' in text:
        status = 'test_failure'
    else:
        status = 'infrastructure_or_other_failure'
    return {'status': status, 'passed': code == 0, 'exit_code': code, 'diagnostics': diagnostics,
            'diagnostic_count': len(diagnostics), 'duration_sec': time.monotonic() - started,
            'diagnostic_metric': 'observed only; not a semantic error-fix rate'}


def archive(repo, commit, target):
    content = subprocess.check_output(['git', '-C', str(repo), 'archive', commit])
    target.mkdir(parents=True)
    with tarfile.open(fileobj=io.BytesIO(content)) as tar:
        tar.extractall(target, filter='data')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--commit', required=True)
    parser.add_argument('--arm', choices=['both', 'baseline'], default='both')
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument('--repository', type=Path)
    source.add_argument('--bump-export', type=Path, help='Verified export_bump.py output; use breaking/project')
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--validation-command', required=True, help='JSON array, executed without a shell')
    parser.add_argument('--java-home', type=Path)
    parser.add_argument('--timeout', type=int, default=1800)
    parser.add_argument('--preflight', type=Path, required=True,
                        help='Qualification JSON recording pre-version pass and breaking-version compilation failure')
    model_arguments(parser)
    args = parser.parse_args()
    selection = json.loads((ROOT / 'data/selection.json').read_text())
    if args.commit not in selection['development']:
        parser.error('Only development tasks are enabled until implementation is frozen')
    qualification = json.loads(args.preflight.read_text())
    if qualification.get('commit') != args.commit or not qualification.get('pre_passed') or qualification.get('breaking_status') != 'compilation_failure':
        parser.error('Both baseline environment checks must be satisfied before paid repair')
    command = json.loads(args.validation_command)
    assert isinstance(command, list) and command and all(isinstance(v, str) for v in command)
    row = record(args.commit)
    if args.bump_export:
        provenance = json.loads((args.bump_export / 'provenance.json').read_text())
        if provenance['commit'] != args.commit or 'breaking' not in provenance['images']:
            raise ValueError('BUMP snapshot provenance mismatch')
    initial = ROOT / 'data/initial' / args.commit
    prompts = sorted((initial / 'prompts').glob('*_prompt.txt'))
    if not prompts:
        parser.error('No official initial P8 prompts; do not synthesize a baseline silently')
    repo_name = 'java:' + row['projectOrganisation'] + '/' + row['project']
    with lock(digest(repo_name)[:24] + '.lock'):
        args.output.mkdir(parents=True, exist_ok=False)
        manifest = {'protocol': selection['protocol'], 'commit': args.commit, 'scope': 'development',
                    'baseline': 'Byam P8 initial-prompt replay', 'repair_batches_per_arm': 1,
                    'validation_command': command, 'qualification': qualification,
                    'script_sha256': {p.name: digest(p.read_bytes()) for p in Path(__file__).parent.glob('*.py')},
                    'knowledge_sha256': None}
        from common import knowledge_dir
        cards = knowledge_dir(row) / 'cards.json'
        if cards.exists():
            manifest['knowledge_sha256'] = digest(cards.read_bytes())
        order = ['baseline', 'knowledge'] if int(digest(args.commit)[0], 16) % 2 == 0 else ['knowledge', 'baseline']
        if args.arm == 'baseline':
            order = ['baseline']
            manifest['knowledge_sha256'] = None
        manifest['arm_order'] = order
        write(args.output / 'manifest.json', manifest)
        aggregate = {}
        for arm in order:
            folder = args.output / arm; checkout = folder / 'checkout'
            if args.bump_export:
                shutil.copytree(args.bump_export / 'breaking/project', checkout,
                                ignore=shutil.ignore_patterns('.git', 'target', '*.log'))
            else:
                archive(args.repository, args.commit, checkout)
            plans = []
            for prompt_file in prompts:
                name = prompt_file.name.removesuffix('_prompt.txt')
                original = (initial / 'original' / name).read_text()
                matches = [p for p in checkout.rglob(name) if p.read_text().strip() == original.strip()]
                if len(matches) != 1:
                    raise ValueError('Archived original does not uniquely match pinned checkout: ' + name)
                prompt = prompt_file.read_text()
                coverage = {'status': 'baseline', 'card_ids': [], 'fallback': False}
                if arm == 'knowledge':
                    prompt, coverage = augment(row, prompt)
                output = folder / 'files' / digest(str(matches[0].relative_to(checkout)))[:20]
                output.mkdir(parents=True)
                (output / 'prompt.txt').write_text(prompt)
                write(output / 'input.json', {'file': str(matches[0].relative_to(checkout)),
                      'original_sha256': digest(original), 'prompt_sha256': digest(prompt), 'coverage': coverage})
                plans.append((matches[0], prompt, output))
            try:
                replacements = []
                for target, prompt, output in plans:
                    response = call_model(args, prompt, output / 'model')
                    replacements.append((target, parse_java(response)))
                # Apply after all initial-file requests; no cross-file feedback.
                for target, replacement in replacements:
                    target.write_text(replacement)
                result = validate(command, checkout, folder / 'validation.log', args.java_home, args.timeout)
                result.update(files=len(plans), requests=len(plans), repair_batches=1,
                              environment=qualification.get('environment', 'unspecified'))
            except Exception as error:
                result = {'status': 'error', 'error_type': type(error).__name__, 'passed': False}
                write(folder / 'result.json', result)
                raise
            write(folder / 'result.json', result)
            aggregate[arm] = result
            print(json.dumps({'arm': arm, **result}), flush=True)
        write(args.output / 'pair-result.json', aggregate)


if __name__ == '__main__':
    main()
