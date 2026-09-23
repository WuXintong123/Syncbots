#!/usr/bin/env python3
"""Build upstream-only Git knowledge while reusing independent environment qualification."""
import json
from pathlib import Path
import re
import subprocess
import time
from urllib.parse import unquote
from common import ROOT, digest, record, version_key, write
from java_git_knowledge import build, folder_for_spec, ledger, build_card_index

STATE = ROOT / 'results/failure-git-experiment-v1'
ENVIRONMENT = ROOT / 'results/failure-experiment-v4'
OVERRIDES = {
 'jakarta.annotation:jakarta.annotation-api': ('jakartaee/common-annotations-api', '1.3.5', '2.0.0'),
 'jakarta.validation:jakarta.validation-api': ('jakartaee/validation', '', ''),
 'com.hazelcast:hazelcast': ('hazelcast/hazelcast', '', ''),
 'com.artipie:http': ('artipie/http', '', ''),
}


def publish(commit, status, **fields):
    target = STATE / 'tasks' / (commit + '.json')
    temp = target.with_suffix('.tmp')
    write(temp, {'commit': commit, 'status': status, 'updated_at': time.time(), **fields})
    temp.replace(target)


def resolve(row):
    d = row['updatedDependency']; versions = version_key(row)
    library = d['dependencyGroupID'] + ':' + d['dependencyArtifactID']
    compare = d.get('githubCompareLink', '')
    match = re.fullmatch(r'https://github.com/([^/]+/[^/]+)/compare/(.+)\.\.\.(.+)', compare)
    if match:
        repo, old, new = [unquote(x) for x in match.groups()]
    else:
        repo, old, new = OVERRIDES.get(library, (d.get('githubRepoSlug', ''), '', ''))
        if not re.fullmatch(r'[\w.-]+/[\w.-]+', repo):
            raise ValueError('No verified upstream Git repository mapping')
        if not old or not new:
            refs = subprocess.check_output(['git', 'ls-remote', '--tags', 'https://github.com/' + repo + '.git'],
                                          text=True, stderr=subprocess.PIPE, timeout=120)
            tags = {line.split('refs/tags/', 1)[1].removesuffix('^{}') for line in refs.splitlines() if 'refs/tags/' in line}
            def choose(version):
                candidates = [version, 'v'+version, 'v_'+version, d['dependencyArtifactID']+'-'+version,
                              repo.split('/')[1]+'-'+version, version.replace('.', '_')]
                exact = [t for t in candidates if t in tags]
                if exact:
                    return exact[0]
                raise ValueError('No unambiguous upstream release tag for ' + version)
            old, new = choose(d['previousVersion']), choose(d['newVersion'])
    return {'versions': versions, 'repository': 'https://github.com/' + repo + '.git',
            'old_ref': old, 'new_ref': new}


def empty_knowledge(row, reason):
    versions = version_key(row)
    folder = ROOT / 'data/upstream-java-git-unavailable-v1' / digest(json.dumps(versions, sort_keys=True))[:20]
    folder.mkdir(parents=True, exist_ok=True)
    if (folder / 'manifest.json').exists():
        return folder
    connection = ledger.initialize_database(folder / 'ledger.sqlite', force=True)
    connection.executemany('INSERT INTO metadata VALUES (?,?)', [('since',''),('until',''),('resolved_revision','')])
    connection.commit(); connection.close()
    stats = build_card_index(folder / 'ledger.sqlite', folder / 'cards.sqlite')
    for side in ['old', 'new']:
        (folder / (side+'-source')).mkdir(exist_ok=True)
        (folder / (side+'-api.txt')).write_text('No verified upstream Git evidence is available.\n')
    write(folder / 'manifest.json', {'versions': versions, 'knowledge_unavailable': True,
          'upstream_git': False, 'reason': reason, 'construction': 'empty evidence; no artifact-derived cards',
          'downstream_inputs': [], 'statistics': stats})
    return folder


def main():
    STATE.mkdir(parents=True, exist_ok=True)
    ids = json.loads((ROOT / 'data/failure-plan-20.json').read_text())['primary']
    knowledge = {}
    # Construct by upstream release interval even before any downstream environment is ready.
    for commit in ids:
        row = record(commit)
        publish(commit, 'building_upstream_git_knowledge', project=row['project'])
        try:
            spec = resolve(row)
            write(STATE / 'upstream-specs' / (digest(json.dumps(spec['versions'],sort_keys=True))[:20]+'.json'), spec)
            folder = build(spec)
            knowledge[commit] = {'folder': str(folder), 'available': True}
        except (ValueError, subprocess.SubprocessError, OSError) as error:
            reason = type(error).__name__ + ': ' + str(error)[:500]
            folder = empty_knowledge(row, reason)
            knowledge[commit] = {'folder': str(folder), 'available': False, 'reason': reason}
        write(STATE / 'knowledge-progress.json', knowledge)
        publish_ready(commit, knowledge[commit])
        # Publish earlier cases whose environment finished while the next library was built.
        for previous, info in knowledge.items():publish_ready(previous, info)
    while True:
        done = True
        for commit, info in knowledge.items():
            done = publish_ready(commit, info) and done
        if done:
            break
        time.sleep(10)
    write(STATE / 'preparation-final.json', {'finished_at':time.time(), 'cases':len(ids)})


def publish_ready(commit, knowledge):
    source = ENVIRONMENT / 'tasks' / (commit + '.json')
    row = record(commit)
    if not source.exists():
        publish(commit, 'waiting_for_environment', project=row['project']);return False
    task = json.loads(source.read_text())
    # Environment qualification is independent from the retired artifact-card builder.
    qualification = ENVIRONMENT / 'qualifications' / commit / 'qualification.json'
    if task['status'] != 'ready' and qualification.exists():
        q = json.loads(qualification.read_text())
        if q.get('pre_passed') and q.get('breaking_status') == 'compilation_failure':
            mode = 'export' if q.get('image_provenance') else 'git'
            repository = ROOT / 'work' / ('failure-oci-v4' if mode == 'export' else 'failure-v4') / commit
            task = {'status':'ready','source_mode':mode,'source':str(repository),
                    'qualification':str(qualification),'validation_scope':q.get('validation_scope','compile_and_test')}
    if task['status'] == 'ready':
        publish(commit, 'ready', project=row['project'], source_mode=task['source_mode'], source=task['source'],
                qualification=task['qualification'], validation_scope=task['validation_scope'],
                knowledge=knowledge['folder'], upstream_knowledge_available=knowledge['available'])
        return True
    final = (ENVIRONMENT / 'preparation-final.json').exists()
    if final and task['status'] not in {'preparing_environment','building_upstream_knowledge'}:
        publish(commit, 'environment_unqualified', project=row['project'], environment_status=task['status'])
        return True
    publish(commit, 'waiting_for_environment', project=row['project'], environment_status=task['status'])
    return False


if __name__ == '__main__':main()
