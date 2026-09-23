"""Shared provenance and model client for the Java transfer pilot."""
import contextlib
import fcntl
import hashlib
import json
import os
from pathlib import Path
import sys
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
BASELINES = ROOT.parent
PLATFORM = BASELINES.parent / 'llvm-upgrade-test-platform'
sys.path.insert(0, str(BASELINES / 'scripts'))
from run_baselines import ResponsesClient, response_text
sys.path.insert(0, str(PLATFORM / 'scripts'))
from migration_knowledge import select_cards_for_delivery


def digest(data):
    return hashlib.sha256(data if isinstance(data, bytes) else data.encode()).hexdigest()


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')


def record(commit):
    selection = json.loads((ROOT / 'data/selection.json').read_text())
    return next(r for r in selection['records'] if r['breakingCommit'] == commit)


def version_key(row):
    d = row['updatedDependency']
    return {k: d[k] for k in ['dependencyGroupID', 'dependencyArtifactID', 'previousVersion', 'newVersion']}


def knowledge_dir(row):
    return ROOT / 'data/knowledge' / digest(json.dumps(version_key(row), sort_keys=True))[:20]


@contextlib.contextmanager
def lock(name, blocking=False):
    folder = PLATFORM / 'workdir/rq3-repository-locks'
    folder.mkdir(parents=True, exist_ok=True)
    with (folder / name).open('a+') as stream:
        # Fail explicitly instead of silently competing with another experiment.
        fcntl.flock(stream, fcntl.LOCK_EX | (0 if blocking else fcntl.LOCK_NB))
        yield


def model_arguments(parser):
    parser.add_argument('--config', type=Path, required=True)
    parser.add_argument('--api-key-file', type=Path, required=True)
    parser.add_argument('--api-index', type=int, choices=[1, 2], required=True)
    parser.add_argument('--api-lock-name', help='Independent endpoint lock; default matches the existing API slot')


def call_model(args, prompt, output, instructions=''):
    import yaml
    connection = yaml.safe_load(args.config.read_text())['codex']['connection']
    key = args.api_key_file.read_text().splitlines()[args.api_index - 1].strip()
    output.mkdir(parents=True, exist_ok=False)
    write(output / 'provenance.json', {'connection': {k: connection[k] for k in ['model', 'reasoning_effort'] if k in connection},
          'prompt_sha256': digest(prompt), 'output_limit': None, 'api_index': args.api_index})
    with lock(getattr(args, 'api_lock_name', None) or f'api-{args.api_index}.lock'):
        client = ResponsesClient(connection, output, key, timeout=600)
        response = client.request([{'role': 'user', 'content': prompt}], instructions)
    result = response_text(response)
    (output / 'response.txt').write_text(result)
    return result


def download(url, target):
    target.parent.mkdir(parents=True, exist_ok=True)
    if not target.exists():
        temporary = target.with_suffix(target.suffix + '.partial')
        with urllib.request.urlopen(url, timeout=90) as response, temporary.open('wb') as out:
            import shutil
            shutil.copyfileobj(response, out)
        temporary.replace(target)
    return {'url': url, 'path': str(target), 'sha256': digest(target.read_bytes())}


def maven_url(row, version, sources=False):
    d = row['updatedDependency']
    group = d['dependencyGroupID'].replace('.', '/')
    artifact = d['dependencyArtifactID']
    suffix = '-sources' if sources else ''
    return f'https://repo.maven.apache.org/maven2/{group}/{artifact}/{version}/{artifact}-{version}{suffix}.jar'
