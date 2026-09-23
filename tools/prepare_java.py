#!/usr/bin/env python3
"""Prepare the fixed paper Java cohort on a new machine, without model calls."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tarfile

ROOT = Path(__file__).resolve().parents[1]
JAVA_ROOT = ROOT / 'llvm-upgrade-baselines/java-transfer'
sys.path.insert(0, str(JAVA_ROOT/'scripts'))
from common import record, version_key


def hydrate(folder):
    """Extract only regular files, preserving the archived endpoint layout."""
    for side in ['old-source', 'new-source']:
        archive = folder / (side + '.tar.gz')
        with tarfile.open(archive, 'r:gz') as tar:
            for member in tar:
                relative = Path(member.name)
                if not member.isfile() or relative.is_absolute() or '..' in relative.parts or relative.parts[0] != side:
                    raise ValueError('Unexpected upstream archive entry: ' + member.name)
                target = folder / relative
                if not target.resolve().is_relative_to(folder.resolve()):
                    raise ValueError('Source archive escapes its destination')
                contents = tar.extractfile(member).read()
                if target.exists():
                    if target.read_bytes() != contents:
                        raise ValueError('Existing source differs from frozen endpoint: ' + member.name)
                else:
                    target.parent.mkdir(parents=True, exist_ok=True)
                    target.write_bytes(contents)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--commit', help='Prepare one frozen task; default is all 20')
    parser.add_argument('--output', type=Path, default=ROOT/'runs/java-preparation')
    parser.add_argument('--java-home', type=Path)
    parser.add_argument('--maven', type=Path)
    parser.add_argument('--execute', action='store_true', help='Fetch sources and run old/new qualification builds (no model)')
    parser.add_argument('--hydrate-only', action='store_true', help='Unpack shipped upstream endpoint sources, without downloads/builds')
    args = parser.parse_args()
    archived = json.loads((ROOT/'experiments/java/run/cohort.json').read_text())
    selected = [t for t in archived['selected'] if not args.commit or t['commit'] == args.commit]
    if not selected: parser.error('Commit is not in the frozen 20-task cohort')
    if not args.execute and not args.hydrate_only:
        print(json.dumps({'tasks': [{'commit': t['commit'], 'project': t['project'], 'versions': t['versions']} for t in selected],
                          'next_step': 'Use --hydrate-only for endpoint sources, or --execute --java-home PATH --maven PATH for qualification.'}, indent=2));return
    if args.execute and (not args.java_home or not args.maven):
        parser.error('--execute requires --java-home and --maven')
    args.output = args.output.resolve()
    def write(path, value):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(value, indent=2)+'\n')
    runtime = []
    for task in selected:
        suffix = task['knowledge'].split('/java-transfer/data/', 1)[1]
        folder = ROOT/'experiments/java/data'/suffix
        hydrate(folder)
        if not args.execute: continue
        commit = task['commit']; row = record(commit)
        source = args.output/'sources'/commit
        qualification = args.output/'qualifications'/commit/'qualification.json'
        if not (source/'.git').exists():
            source.mkdir(parents=True, exist_ok=True)
            subprocess.run(['git','init','-q',str(source)],check=True)
            subprocess.run(['git','-C',str(source),'remote','add','origin',f"https://github.com/{row['projectOrganisation']}/{row['project']}.git"],check=True)
        subprocess.run(['git','-C',str(source),'fetch','--depth=2','origin',commit],check=True)
        if not qualification.exists():
            subprocess.run([sys.executable,str(JAVA_ROOT/'scripts/qualify_local.py'),'--commit',commit,
                            '--repository',str(source),'--output',str(qualification.parent),
                            '--java-home',str(args.java_home.resolve()),'--maven',str(args.maven.resolve())],check=True)
        q=json.loads(qualification.read_text())
        if not q['pre_passed'] or q['breaking_status'] not in ['compilation_failure','test_failure']:
            raise ValueError('Environment not qualified; retain failure and inspect before repair: '+commit)
        index_sha=hashlib.sha256((folder/'cards.sqlite').read_bytes()).hexdigest()
        public=json.loads((folder/'public-index.json').read_text())
        if index_sha != public['cards_sha256']:raise ValueError('Published knowledge index changed')
        ready={**task,'source_mode':'git','source':str(source),'qualification':str(qualification),
               'knowledge':str(folder),'knowledge_index_sha256':index_sha,'status':'ready',
               'audit_passed':task['audit_passed'],'audit_basis':'Archived upstream-Git audit plus public artifact hash; no new full Git audit claimed'}
        runtime.append(ready)
        write(args.output/'tasks'/(commit+'.json'),ready)
    if args.execute:
        write(args.output/'cohort.json',{'selected':runtime,'repair_execution_authorized':True,
             'execution_protocol':{'name':'one-feedback'},
             'authorization':'Local reproduction configuration; no model was invoked during preparation.',
             'historical_cohort':'experiments/java/run/cohort.json'})
        print('Prepared',len(runtime),'task(s). Model execution is a separate java run/queue command.')
    else:
        print('Hydrated endpoint sources for',len(selected),'task(s); no downloads, builds, or model calls.')


if __name__ == '__main__': main()
