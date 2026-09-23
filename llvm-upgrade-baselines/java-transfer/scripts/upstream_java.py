#!/usr/bin/env python3
"""Upstream-only Java contract ledger -> existing SyncBots card index.

Input is Maven coordinates and two releases, NEVER a downstream task/repository.
Release/class groups substitute for Git episodes; artifact hashes are snapshot
evidence IDs, not invented upstream commits. No release dates are fabricated.
"""
import argparse
import difflib
import json
from pathlib import Path
import re
import sqlite3
import subprocess
import sys
import zipfile
import urllib.error

from common import ROOT, PLATFORM, digest, download, write
sys.path.insert(0, str(PLATFORM))
from scripts import migration_knowledge as shared

SCHEMA = '''
CREATE TABLE metadata(key TEXT PRIMARY KEY,value TEXT);
CREATE TABLE commits(sha TEXT PRIMARY KEY,committed_at TEXT,migration_hint INTEGER,breaking_hint INTEGER);
CREATE TABLE episodes(id TEXT PRIMARY KEY,title TEXT,start_at TEXT,end_at TEXT,risk_score REAL,documentation_level INTEGER);
CREATE TABLE episode_commits(episode_id TEXT,commit_sha TEXT);
CREATE TABLE deltas(id TEXT PRIMARY KEY,commit_sha TEXT,change_kind TEXT,category TEXT,component TEXT,path TEXT,old_text TEXT,new_text TEXT,hunk_header TEXT,confidence REAL,risk_score REAL);
CREATE TABLE delta_symbols(delta_id TEXT,symbol TEXT);
'''


def key(group, artifact, old, new):
    return dict(dependencyGroupID=group, dependencyArtifactID=artifact, previousVersion=old, newVersion=new)


def folder_for(versions):
    return ROOT / 'data/upstream-java-v5' / digest(json.dumps(versions, sort_keys=True))[:20]


def parse_javap(text):
    result = {}
    current = None
    for line in text.splitlines():
        match = re.match(r'^(?:public|protected)\s+.*?\b(?:class|interface|enum)\s+([\w.$]+)', line)
        if match:
            current = match.group(1)
            result[current] = [line.strip()]
        elif line == '}':
            current = None
        elif current and line.strip() and not line.startswith('Compiled from'):
            result[current].append(line.strip())
    return result


def extract_api(jar, javap, output):
    with zipfile.ZipFile(jar) as z:
        classes = sorted(n[:-6].replace('/', '.') for n in z.namelist()
                         if n.endswith('.class') and not n.startswith('META-INF/')
                         and not n.endswith(('module-info.class', 'package-info.class')))
    texts = []
    for offset in range(0, len(classes), 150):
        result = subprocess.run([str(javap), '-protected', '-classpath', str(jar),
                                 *classes[offset:offset + 150]], text=True, capture_output=True, timeout=180)
        if result.returncode:
            raise RuntimeError('javap failed: ' + result.stderr[-1000:])
        texts.append(result.stdout)
    text = '\n'.join(texts)
    output.write_text(text)
    return parse_javap(text)


def contract_changes(old, new):
    pairs = [(name, name) for name in sorted(old.keys() & new.keys()) if old[name] != new[name]]
    removed, added = set(old) - set(new), set(new) - set(old)
    for before in sorted(tuple(removed)):
        afters = [n for n in added if n.rsplit('.', 1)[-1] == before.rsplit('.', 1)[-1]]
        befores = [n for n in removed if n.rsplit('.', 1)[-1] == before.rsplit('.', 1)[-1]]
        if len(afters) == len(befores) == 1:
            pairs.append((before, afters[0])); removed.remove(before); added.remove(afters[0])
    pairs.extend((n, None) for n in sorted(removed))
    # Purely new classes/methods remain in target API evidence but are not repair cards.
    records = []
    for before, after in pairs:
        a, b = old[before], new.get(after, [])
        for tag, i, j, k, l in difflib.SequenceMatcher(a=a, b=b, autojunk=False).get_opcodes():
            if tag not in {'replace', 'delete'}:
                continue
            old_text, new_text = '\n'.join(a[i:j]), '\n'.join(b[k:l])
            symbols = {before, before.rsplit('.', 1)[-1]}
            if after:
                symbols.update([after, after.rsplit('.', 1)[-1]])
            symbols.update(re.findall(r'\b([A-Za-z_$][\w$]*)\s*\(', old_text + '\n' + new_text))
            records.append({'old_class': before, 'new_class': after,
                            'old_text': old_text, 'new_text': new_text,
                            'kind': 'signature_or_contract_change' if new_text else 'removed_contract',
                            'symbols': sorted(symbols), 'location': f'old API lines {i+1}:{j}; new {k+1}:{l}'})
    return records


def build(versions, javap):
    folder = folder_for(versions)
    manifest_path = folder / 'manifest.json'
    if manifest_path.exists():
        prior = json.loads(manifest_path.read_text())
        if prior['versions'] != versions or prior['builder_sha256'] != digest(Path(__file__).read_bytes()):
            raise ValueError('Frozen upstream index differs; use a new experiment version')
        return folder
    folder.mkdir(parents=True, exist_ok=True)
    base = ('https://repo.maven.apache.org/maven2/' + versions['dependencyGroupID'].replace('.', '/')
            + '/' + versions['dependencyArtifactID'])
    provenance, apis = {}, {}
    for side, v in [('old', versions['previousVersion']), ('new', versions['newVersion'])]:
        prefix = f"{base}/{v}/{versions['dependencyArtifactID']}-{v}"
        for label, suffix, filename in [(side, '.jar', side + '.jar'),
                                        (side + '_source', '-sources.jar', side + '-sources.jar')]:
            try:
                provenance[label] = download(prefix + suffix, folder / filename)
                provenance[label]['available'] = True
            except urllib.error.HTTPError as error:
                if error.code != 404:
                    raise
                provenance[label] = {'url': prefix + suffix, 'available': False, 'http_status': 404}
        if provenance[side]['available']:
            apis[side] = extract_api(folder / (side + '.jar'), javap, folder / (side + '-api.txt'))
        else:
            apis[side] = {}
            (folder / (side + '-api.txt')).write_text('Artifact unavailable; no API evidence.\n')
        write(folder / (side + '-api.json'), apis[side])
        # Exact target/source evidence available to both methods independently of cards.
        (folder / (side + '-source')).mkdir(exist_ok=True)
        if not provenance[side + '_source']['available']:
            continue
        with zipfile.ZipFile(folder / (side + '-sources.jar')) as archive:
            for name in archive.namelist():
                path = Path(name)
                if name.endswith('.java') and not path.is_absolute() and '..' not in path.parts:
                    target = folder / (side + '-source') / path
                    target.parent.mkdir(parents=True, exist_ok=True)
                    target.write_bytes(archive.read(name))
    # Missing artifacts do not imply removal of every API.
    deltas = contract_changes(apis['old'], apis['new']) if all(provenance[s]['available'] for s in ['old', 'new']) else []
    write(folder / 'deltas.json', deltas)
    ledger = folder / 'ledger.sqlite'
    if ledger.exists():
        ledger.unlink()  # Incomplete build only; a complete manifest above is immutable.
    db = sqlite3.connect(ledger)
    db.executescript(SCHEMA)
    snapshot = provenance['new'].get('sha256', digest(json.dumps(versions, sort_keys=True)))
    db.executemany('INSERT INTO metadata VALUES (?,?)', [('since', versions['previousVersion']),
                   ('until', versions['newVersion']), ('resolved_revision', snapshot)])
    episodes = set()
    for item in deltas:
        component = item['old_class']
        episode = digest(json.dumps(versions, sort_keys=True) + component)[:20]
        event = digest(snapshot + ':' + component)
        if episode not in episodes:
            db.execute('INSERT INTO episodes VALUES (?,?,?,?,?,?)',
                       (episode, component + ' API changes', '', '', 0.5, 0))
            db.execute('INSERT INTO commits VALUES (?,?,?,?)', (event, '', 0, 0))
            db.execute('INSERT INTO episode_commits VALUES (?,?)', (episode, event))
            episodes.add(episode)
        delta = digest(json.dumps(item, sort_keys=True))[:20]
        db.execute('INSERT INTO deltas VALUES (?,?,?,?,?,?,?,?,?,?,?)',
                   (delta, event, item['kind'], 'java_public_api', component,
                    component.replace('.', '/') + '.class', item['old_text'], item['new_text'],
                    item['location'], 1.0, 0.5))
        db.executemany('INSERT INTO delta_symbols VALUES (?,?)', [(delta, s) for s in item['symbols']])
    db.commit(); db.close()
    index = folder / 'cards.sqlite'
    stats = shared.build_card_index(ledger, index)
    db = sqlite3.connect(index)
    # A removed declaration is not permission to delete client behavior.
    db.execute("UPDATE cards SET migration_action = ? || migration_action",
               ('Compare exact target declarations and preserve client behavior. A removed API has no implied replacement. ',))
    db.execute("UPDATE metadata SET value=? WHERE key='description'", ('Java upstream release-pair API migration index',))
    db.commit(); db.close()
    write(manifest_path, {'versions': versions, 'construction': 'upstream-only javap public/protected API ledger + SyncBots build_card_index',
          'scope': 'all classes in both artifacts; no downstream sources, diagnostics or outcomes',
          'episode_unit': 'release pair + API class, NOT reconstructed Git episodes',
          'source_id_kind': 'SHA256(artifact SHA256 + API class) virtual event, NOT Git commit', 'provenance': provenance,
          'builder_sha256': digest(Path(__file__).read_bytes()),
          'shared_builder_sha256': digest(Path(shared.__file__).read_bytes()),
          'index_sha256': digest(index.read_bytes()), 'statistics': stats,
          'limitations': 'binary public/protected declarations; does not capture behavioral changes, docs, or generic inference rules'})
    return folder


def java_retrieve(index, repo, query='', limit=8):
    shared.SOURCE_SUFFIXES = set(shared.SOURCE_SUFFIXES) | {'.java'}
    shared.GENERIC_SYMBOLS.update({'public', 'protected', 'private', 'abstract', 'interface',
        'extends', 'implements', 'static', 'final', 'annotation', 'java', 'javax', 'jakarta',
        'throws', 'boolean', 'double', 'native', 'default', 'synchronized', 'volatile'})
    identifiers = tuple(re.findall(r'\b[A-Za-z_$][\w$]{2,}\b', query))
    context = shared.retrieve_context(index, repo, limit=limit, query=query,
               query_identifiers=identifiers, excluded_paths=('target', '.agents'))
    context['description'] = 'Repository-relevant Java upstream migration context'
    return context


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ['group', 'artifact', 'old', 'new']:
        parser.add_argument('--' + arg, required=True)
    parser.add_argument('--javap', type=Path, default=ROOT / 'tools/jdk-11.0.32.1+1/bin/javap')
    args = parser.parse_args()
    print(build(key(args.group, args.artifact, args.old, args.new), args.javap))
