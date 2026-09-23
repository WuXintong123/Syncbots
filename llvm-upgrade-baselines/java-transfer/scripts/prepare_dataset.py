#!/usr/bin/env python3
"""Freeze Byam's official IDs and metadata-only, group-disjoint selections."""
import argparse
import collections
import hashlib
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SEED = 'syncbots-byam-java-v1-20260923'


def digest(value):
    return hashlib.sha256(value if isinstance(value, bytes) else value.encode()).hexdigest()


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')


def group(record):
    d = record['updatedDependency']
    return ':'.join(d[k] for k in ['dependencyGroupID', 'dependencyArtifactID', 'previousVersion', 'newVersion'])


def select(records, dev_size=5, evaluation_size=30):
    groups = collections.defaultdict(list)
    for record in records:
        groups[group(record)].append(record)
    rank = lambda value: digest(SEED + ':' + value)
    keys = sorted(groups, key=rank)
    for values in groups.values():
        values.sort(key=lambda r: rank(r['breakingCommit']))
    development, dev_groups, seen_libraries = [], set(), set()
    for key in keys:
        library = ':'.join(key.split(':')[:2])
        if library in seen_libraries:
            continue
        development.append(groups[key][0]['breakingCommit'])
        dev_groups.add(key)
        seen_libraries.add(library)
        if len(development) == dev_size:
            break
    # Round-robin groups, prioritize new downstream repositories and libraries.
    pool = [r for key in keys if key not in dev_groups for r in groups[key]]
    evaluation, used_groups, used_repos, used_libs = [], collections.Counter(), collections.Counter(), collections.Counter()
    while pool and len(evaluation) < evaluation_size:
        def priority(r):
            g = group(r)
            repo = r['projectOrganisation'] + '/' + r['project']
            return (used_groups[g], used_repos[repo], used_libs[':'.join(g.split(':')[:2])], rank(r['breakingCommit']))
        r = min(pool, key=priority)
        pool.remove(r)
        evaluation.append(r['breakingCommit'])
        used_groups[group(r)] += 1
        used_repos[r['projectOrganisation'] + '/' + r['project']] += 1
        used_libs[':'.join(group(r).split(':')[:2])] += 1
    assert len(development) == dev_size and len(evaluation) == evaluation_size
    return development, evaluation, dev_groups


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--byam', type=Path, required=True)
    parser.add_argument('--bump', type=Path, required=True)
    parser.add_argument('--output', type=Path, default=ROOT / 'data')
    args = parser.parse_args()
    ids_path = args.byam / 'analysis/api_diff.txt'
    ids = ids_path.read_text().splitlines()
    assert len(ids) == len(set(ids)) == 103
    records = [json.loads((args.bump / 'data/benchmark' / (c + '.json')).read_text()) for c in ids]
    assert all(r['breakingCommit'] == c for r, c in zip(records, ids))
    dev, evaluation, dev_groups = select(records)
    manifest = {
        'protocol': 'syncbots-byam-java-single-batch-v1', 'seed': SEED,
        'byam_revision': subprocess.check_output(['git', '-C', str(args.byam), 'rev-parse', 'HEAD'], text=True).strip(),
        'bump_revision': subprocess.check_output(['git', '-C', str(args.bump), 'rev-parse', 'HEAD'], text=True).strip(),
        'official_ids_source': 'analysis/api_diff.txt', 'ids_sha256': digest(ids_path.read_bytes()),
        'population': len(records), 'development': dev, 'evaluation': evaluation,
        'development_groups': sorted(dev_groups),
        'selection_inputs': 'IDs and BUMP metadata only; no repair outcomes or knowledge coverage',
        'evaluation_status': 'IDs frozen; implementation/environment qualification pending',
        'missing_evidence_policy': 'retain task; enhanced prompt is byte-identical to baseline if no matching cards',
        'records': records,
    }
    out = args.output / 'selection.json'
    if out.exists() and json.loads(out.read_text()) != manifest:
        raise ValueError('Refusing to overwrite a different frozen selection')
    write(out, manifest)
    # Copy only initial prompts, original inputs, and initial diagnostics.
    # Never copy model responses, patches, updated source, or final outcomes.
    inventory = []
    for c in dev:
        initial = args.byam / 'results/results_baseline_api_diff_cot_buggy/gpt-4o-mini' / c / 'patches/patch1'
        item = {'commit': c, 'files': []}
        for source in sorted((initial / 'prompts').glob('*_prompt.txt')):
            name = source.name.removesuffix('_prompt.txt')
            original = initial / 'original' / name
            copies = [(source, 'prompts/' + source.name)]
            if original.exists():
                copies.append((original, 'original/' + name))
            else:
                # Byam saves original/ only after the model responds; an absent
                # copy must not exclude a task. Recover the initial class block.
                match = re.search(r'the following client code fails:\s*```java\n(.*?)\n```', source.read_text(), re.S)
                if not match:
                    raise ValueError('Cannot recover initial source for ' + name)
                target = args.output / 'initial' / c / 'original' / name
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(match.group(1))
                item['files'].append({'path': 'original/' + name, 'sha256': digest(target.read_bytes()),
                                      'source': str(source.relative_to(args.byam)), 'derivation': 'first client code fence'})
            errors = initial / 'errors/prefix' / (name + '.txt')
            if errors.exists():
                copies.append((errors, 'errors/' + errors.name))
            for source_file, relative in copies:
                target = args.output / 'initial' / c / relative
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(source_file.read_bytes())
                item['files'].append({'path': relative, 'sha256': digest(source_file.read_bytes()),
                                      'source': str(source_file.relative_to(args.byam))})
        inventory.append(item)
    write(args.output / 'initial-input-provenance.json', inventory)
    print(json.dumps({'population': len(records), 'development': dev, 'evaluation_count': len(evaluation),
                      'evaluation_libraries': len({':'.join(group(r).split(':')[:2]) for r in records if r['breakingCommit'] in evaluation}),
                      'evaluation_projects': len({(r['projectOrganisation'], r['project']) for r in records if r['breakingCommit'] in evaluation})}, indent=2))


if __name__ == '__main__':
    main()
