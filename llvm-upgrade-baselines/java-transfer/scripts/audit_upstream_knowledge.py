#!/usr/bin/env python3
"""Audit Git provenance and absence of benchmark answers in card content, without LLMs."""
import argparse
import json
from pathlib import Path
import sqlite3
import subprocess

from common import ROOT, digest, write
from java_git_knowledge import GitBlobs, git


def audit(folder):
    manifest = json.loads((folder / 'manifest.json').read_text())
    errors = []
    def require(ok, message):
        if not ok:
            errors.append(message)
    require(manifest.get('upstream_git') is True, 'Not upstream Git knowledge')
    require(manifest.get('downstream_inputs') == [], 'Downstream construction inputs present')
    require(set(manifest['spec']) == {'versions', 'repository', 'old_ref', 'new_ref'}, 'Unexpected construction input fields')
    require(set(manifest['versions']) == {'dependencyGroupID', 'dependencyArtifactID', 'previousVersion', 'newVersion'},
            'Unexpected version metadata')
    require(digest((folder / 'cards.sqlite').read_bytes()) == manifest['index_sha256'], 'Index hash mismatch')
    repo = ROOT / 'work/java-upstream-git' / digest(manifest['upstream_repository'])[:20]
    old, new = manifest['old_sha'], manifest['new_sha']
    for side, sha in [('old', old), ('new', new)]:
        require(git(repo, 'rev-parse', manifest['spec'][side + '_ref'] + '^{commit}') == sha, 'Pinned tag mismatch')
    patterns = manifest.get('source_patterns', ['*.java'])
    require(patterns in [['*.java'], ['*.java', '*pom.xml']], 'Unexpected upstream source patterns')
    interval = set(git(repo, 'rev-list', '--no-merges', old + '..' + new, '--', *patterns).splitlines())
    ledger = sqlite3.connect(folder / 'ledger.sqlite'); ledger.row_factory = sqlite3.Row
    commits = {r['sha']: dict(r) for r in ledger.execute('SELECT * FROM commits')}
    require(set(commits) == interval, 'Ledger commits do not exactly match upstream Git interval')
    deltas = list(ledger.execute('SELECT * FROM deltas'))
    blobs = GitBlobs(repo)
    rename_cache = {}
    try:
        for d in deltas:
            sha, path = d['commit_sha'], d['path']
            parent = commits[sha]['parent_sha']
            before = blobs.read(parent + ':' + path)
            after = blobs.read(sha + ':' + path)
            if d['old_text'] and d['old_text'] not in before:
                if sha not in rename_cache:
                    names = git(repo, 'diff-tree', '--no-commit-id', '-r', '-M', '--name-status', parent, sha)
                    rename_cache[sha] = {p[2]: p[1] for line in names.splitlines()
                                         if len(p := line.split('\t')) == 3 and p[0].startswith('R')}
                old_path = rename_cache[sha].get(path, path)
                before = blobs.read(parent + ':' + old_path)
            require(not d['old_text'] or d['old_text'] in before, 'Old declaration not found in upstream parent: ' + str(d['id']))
            require(not d['new_text'] or d['new_text'] in after, 'New declaration not found in upstream commit: ' + str(d['id']))
    finally:
        blobs.close()
    index = sqlite3.connect(folder / 'cards.sqlite'); index.row_factory = sqlite3.Row
    cards = list(index.execute('SELECT * FROM cards'))
    evidence = {(d['commit_sha'], d['old_text'], d['new_text']) for d in deltas}
    sample = json.loads((ROOT / 'data/selection.json').read_text())
    downstream_ids = [r['breakingCommit'] for r in sample['records']]
    forbidden = downstream_ids + ['rq1_p8_data.csv', 'chains-project/bacardi', 'chains-project/bump',
                                  'COMPILATION_FAILURE', 'TEST_FAILURE', 'BUILD_SUCCESS',
                                  '/java-transfer/results/', '/java-transfer/data/initial/',
                                  '/vendor/bacardi/']
    for card in cards:
        require(set(json.loads(card['commits_json'])).issubset(interval), 'Card cites non-upstream commit: ' + card['id'])
        for ex in json.loads(card['examples_json']):
            require(all((sha, ex['old_text'], ex['new_text']) in evidence for sha in ex['evidence_commits']),
                    'Card example absent from upstream ledger: ' + card['id'])
        content = json.dumps(dict(card), ensure_ascii=False)
        for token in forbidden:
            if token in content:
                errors.append('Benchmark identifier/outcome token in card ' + card['id'] + ': ' + token)
    ledger.close(); index.close()
    report = {'passed': not errors, 'upstream_repository': manifest['upstream_repository'],
              'old_sha': old, 'new_sha': new, 'cards': len(cards), 'commits': len(commits),
              'declarations_verified': len(deltas), 'errors': errors,
              'index_sha256': manifest['index_sha256'],
              'checks': ['upstream-only input schema', 'exact upstream Git commit interval',
                         'all declaration snippets against actual upstream Git blobs',
                         'all card examples against upstream ledger', 'no dataset IDs, labels, or result paths in cards'],
              'scope': 'Card construction/content audit; not a claim of OS-level isolation of a future agent.'}
    return report


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--folder', type=Path, required=True)
    p.add_argument('--output', type=Path, required=True)
    args = p.parse_args()
    report = audit(args.folder)
    write(args.output, report)
    print(json.dumps(report, ensure_ascii=False))
    raise SystemExit(0 if report['passed'] else 1)
