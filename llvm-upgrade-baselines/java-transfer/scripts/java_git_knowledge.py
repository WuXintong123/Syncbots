#!/usr/bin/env python3
"""Java upstream Git history -> original SyncBots ledger/episodes/card index.

Only upstream coordinates, repository and release refs enter construction.
No downstream repository, diagnostic, model output or repair is read.
"""
import argparse
from datetime import datetime, timezone
import functools
import io
import json
from pathlib import Path
import re
import sqlite3
import subprocess
import sys
import tarfile

from common import ROOT, PLATFORM, digest, write
sys.path.insert(0, str(ROOT / 'tools/java-parser'))
sys.path.insert(0, str(ROOT.parent.parent / 'llvm-upgrade-collector'))
sys.path.insert(0, str(PLATFORM))
from tree_sitter import Language, Parser
import tree_sitter_java
from llvm_upgrade_collector import compatibility_ledger as ledger
from scripts.migration_knowledge import build_card_index

PARSER = Parser(Language(tree_sitter_java.language()))
TYPE_NODES = {'class_declaration', 'interface_declaration', 'enum_declaration',
              'annotation_type_declaration', 'record_declaration'}
MEMBER_NODES = {'method_declaration', 'constructor_declaration', 'field_declaration',
                'constant_declaration', 'annotation_type_element_declaration', 'enum_constant'}


def extract_contracts(source):
    data = source.encode()
    root = PARSER.parse(data).root_node
    if root.has_error:
        raise ValueError('Java syntax parse error')
    package = next((data[n.start_byte:n.end_byte].decode() for n in root.named_children
                    if n.type == 'package_declaration'), '')
    package_name = re.sub(r'^package\s+|;\s*$', '', package).strip()
    contracts = []
    def text(node):
        return data[node.start_byte:node.end_byte].decode()
    def visit(node, owners=(), implicit=False):
        modifiers = next((text(n) for n in node.named_children if n.type == 'modifiers'), '')
        visible = bool(re.search(r'\b(public|protected)\b', modifiers)) or (implicit and not re.search(r'\bprivate\b', modifiers))
        if node.type in TYPE_NODES:
            if not visible:
                return
            name_node = node.child_by_field_name('name')
            if name_node is None:
                return
            name = text(name_node); owner = (*owners, name)
            body = node.child_by_field_name('body')
            header_end = body.start_byte if body else node.end_byte
            header = data[node.start_byte:header_end].decode().rstrip()
            full = '.'.join(filter(None, [package_name, *owner]))
            contracts.append({'owner': full, 'name': name, 'text': header,
                              'line': node.start_point.row + 1, 'kind': 'type'})
            if package:
                contracts.append({'owner': full, 'name': name, 'text': package,
                                  'line': 1, 'kind': 'package'})
            if body:
                is_interface = node.type in {'interface_declaration', 'annotation_type_declaration'}
                for child in body.named_children:
                    if child.type == 'enum_body_declarations':
                        for declaration in child.named_children:visit(declaration, owner, False)
                    else:visit(child, owner, is_interface)
        elif node.type in MEMBER_NODES and owners and (visible or node.type == 'enum_constant'):
            name_node = node.child_by_field_name('name')
            body = node.child_by_field_name('body')
            stop = body.start_byte if body else node.end_byte
            header = data[node.start_byte:stop].decode().rstrip()
            name = text(name_node) if name_node else ''
            if not name:
                declarator = next((n for n in node.named_children if n.type == 'variable_declarator'), None)
                if declarator:
                    name = text(declarator.child_by_field_name('name'))
            contracts.append({'owner': '.'.join(filter(None, [package_name, *owners])),
                              'name': name, 'text': header, 'line': node.start_point.row + 1,
                              'kind': node.type})
    for node in root.named_children:
        visit(node)
    return contracts


def deltas_for_file(before, after, path):
    import difflib
    # Keep package moves pairable while preserving the exact declaration text.
    a, b = extract_contracts(before), extract_contracts(after)
    old_lines = [c['text'] for c in a]; new_lines = [c['text'] for c in b]
    deltas = []
    for kind, i, j, k, l in difflib.SequenceMatcher(a=old_lines, b=new_lines, autojunk=False).get_opcodes():
        if kind not in {'replace', 'delete'}:
            continue
        # Evidence examples contain contiguous individual declarations; never concatenate
        # unrelated source lines and claim that they are a literal source excerpt.
        old_chunk, new_chunk = a[i:j], b[k:l]
        for offset, old in enumerate(old_chunk):
            new = new_chunk[offset] if len(old_chunk) == len(new_chunk) else None
            old_text, new_text = old['text'], new['text'] if new else ''
            symbols = {old['owner'], old['owner'].rsplit('.', 1)[-1], old['name']}
            if new:
                symbols.update([new['owner'], new['owner'].rsplit('.', 1)[-1], new['name']])
            symbols.discard('')
            deltas.append(ledger.Delta(path=path, category='java_public_api', component=old['owner'],
                  change_kind='signature_or_contract_change' if new else 'removed_contract',
                  old_text=old_text, new_text=new_text,
                  hunk_header=f"old declaration line {old['line']}; new {new['line'] if new else 'absent'}",
                  symbols=sorted(symbols), confidence=1.0, risk_score=5.0))
    return deltas


class GitBlobs:
    def __init__(self, repo):
        self.process = subprocess.Popen(['git', '-C', str(repo), 'cat-file', '--batch'],
                                        stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    @functools.lru_cache(maxsize=256)
    def read(self, revision_path):
        self.process.stdin.write((revision_path + '\n').encode()); self.process.stdin.flush()
        header = self.process.stdout.readline().decode().strip().split()
        if header[-1] == 'missing':
            return ''
        count = int(header[-1]); data = self.process.stdout.read(count)
        self.process.stdout.read(1)
        return data.decode(errors='replace')
    def close(self):
        self.process.stdin.close(); self.process.wait(); self.process.stdout.close()


def git(repo, *args, timeout=900):
    return subprocess.check_output(['git', '-C', str(repo), *args], text=True,
                                   stderr=subprocess.PIPE, timeout=timeout).strip()


def production_java(path):
    parts = Path(path).parts
    return path.endswith('.java') and not any(p.lower() in {'test', 'tests', 'testsrc', 'examples', 'test-fixtures'} for p in parts)


def production_pom(path):
    return Path(path).name == 'pom.xml' and not any(
        p.lower() in {'test', 'tests', 'testsrc', 'examples', 'test-fixtures', 'it'} for p in Path(path).parts)


def relocation_contracts(source):
    result = {}
    for match in re.finditer(r'<relocation\b[^>]*>.*?</relocation>', source, re.S):
        text = match.group(0)
        pattern = re.search(r'<pattern>\s*([^<]+?)\s*</pattern>', text)
        shaded = re.search(r'<shadedPattern>\s*([^<]+?)\s*</shadedPattern>', text)
        if pattern and shaded:
            result[pattern.group(1)] = (text, shaded.group(1))
    return result


def deltas_for_pom(before, after, path):
    old, new = relocation_contracts(before), relocation_contracts(after)
    deltas = []
    for pattern, (old_text, shaded) in old.items():
        new_text = new.get(pattern, ('', ''))[0]
        if old_text == new_text:
            continue
        deltas.append(ledger.Delta(path=path, category='java_packaging_contract', component=pattern,
            change_kind='namespace_relocation_changed' if new_text else 'namespace_relocation_removed',
            old_text=old_text, new_text=new_text, hunk_header='Exact Maven shade relocation element',
            symbols=sorted({pattern, shaded, pattern.rsplit('.', 1)[-1], shaded.rsplit('.', 1)[-1]}),
            confidence=1.0, risk_score=5.0))
    return deltas


def folder_for_spec(spec, include_packaging=False):
    return ROOT / ('data/upstream-java-git-v3' if include_packaging else 'data/upstream-java-git-v2') / digest(json.dumps(spec['versions'], sort_keys=True))[:20]


def build(spec, include_packaging=False):
    folder = folder_for_spec(spec, include_packaging); folder.mkdir(parents=True, exist_ok=True)
    manifest_path = folder / 'manifest.json'
    if manifest_path.exists():
        previous = json.loads(manifest_path.read_text())
        if previous['spec'] != spec:
            raise ValueError('Frozen upstream specification mismatch')
        return folder
    repo = ROOT / 'work/java-upstream-git' / digest(spec['repository'])[:20]
    repo.parent.mkdir(parents=True, exist_ok=True)
    if not repo.exists():
        subprocess.run(['git', 'init', '--bare', '-q', str(repo)], check=True)
        git(repo, 'remote', 'add', 'origin', spec['repository'])
    # The shared patch parser expects a/ and b/ prefixes; override any user Git defaults.
    git(repo, 'config', 'diff.mnemonicPrefix', 'false')
    git(repo, 'config', 'diff.noprefix', 'false')
    git(repo, 'fetch', '-q', 'origin', f"refs/tags/{spec['old_ref']}:refs/tags/{spec['old_ref']}",
        f"refs/tags/{spec['new_ref']}:refs/tags/{spec['new_ref']}")
    old = git(repo, 'rev-parse', spec['old_ref'] + '^{commit}')
    new = git(repo, 'rev-parse', spec['new_ref'] + '^{commit}')
    since = git(repo, 'show', '-s', '--format=%cI', old)
    until = git(repo, 'show', '-s', '--format=%cI', new)
    revision = old + '..' + new
    patterns = ('*.java', '*pom.xml') if include_packaging else ('*.java',)
    ids = git(repo, 'rev-list', '--no-merges', revision, '--', *patterns).splitlines()
    write(folder / 'commit-range.json', {'repository': spec['repository'], 'old_sha': old, 'new_sha': new,
                                        'old_ref': spec['old_ref'], 'new_ref': spec['new_ref'], 'commits': ids})
    database = folder / 'ledger.sqlite'
    connection = ledger.initialize_database(database, force=database.exists())
    meta = {'schema_version': '1', 'repo_path': str(repo), 'revision': revision, 'resolved_revision': new,
            'since': since, 'until': until, 'construction': 'upstream-git-java-ast-no-downstream-inputs',
            'total_upstream_commits': str(len(ids)), 'surface_paths': json.dumps(patterns)}
    connection.executemany('INSERT INTO metadata VALUES (?,?)', meta.items())
    commits, failures = [], []
    blobs = GitBlobs(repo)
    try:
        for number, (fields, patch) in enumerate(ledger.iter_git_patch_records(repo, revision,
                None, None, patterns), 1):
            sha, parents, timestamp, author, email, subject, body = fields
            parent = parents.split()[0] if parents else ''
            files = [f for f in ledger.parse_file_patches(patch) if production_java(f.path) or
                     (include_packaging and production_pom(f.path))]
            deltas = []
            for f in files:
                before = blobs.read(parent + ':' + (f.old_path or f.path)) if parent else ''
                after = blobs.read(sha + ':' + f.path)
                try:
                    deltas.extend(deltas_for_pom(before, after, f.path) if production_pom(f.path)
                                  else deltas_for_file(before, after, f.path))
                except ValueError:
                    failures.append({'sha': sha, 'path': f.path, 'reason': 'Java parse error; not silently treated as no change'})
            message = subject + '\n' + body
            match = ledger.PR_NUMBER_RE.search(subject)
            evidence = ledger.CommitEvidence(sha=sha, parent_sha=parent, committed_at=timestamp,
                author_name=author, author_email=email, subject=subject, body=body,
                pr_number=int(match.group(1)) if match else None, files=files, deltas=deltas,
                documentation_level=ledger.documentation_level(message, deltas),
                migration_hint=bool(ledger.MIGRATION_HINT_RE.search(message)),
                breaking_hint=bool(ledger.BREAKING_HINT_RE.search(message)),
                risk_score=max((d.risk_score for d in deltas), default=0.0))
            ledger.insert_commit(connection, evidence); commits.append(evidence)
            if number % 100 == 0:
                connection.commit()
                print(json.dumps({'repository': spec['repository'], 'processed_commits': number}), flush=True)
        episodes = ledger.build_episodes(connection, commits, 21)
        connection.commit()
    finally:
        blobs.close(); connection.close()
    index = folder / 'cards.sqlite'
    stats = build_card_index(database, index)
    db = sqlite3.connect(index)
    db.execute('UPDATE cards SET migration_action=? || migration_action',
               ('Verify this historical transition against the exact target source; preserve behavior and never recreate removed upstream APIs. ',))
    db.commit(); db.close()
    for label, sha in [('old', old), ('new', new)]:
        target = folder / (label + '-source'); target.mkdir(exist_ok=True)
        archive = subprocess.check_output(['git', '-C', str(repo), 'archive', sha])
        with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
            for member in tar:
                if member.isfile() and (production_java(member.name) or (include_packaging and production_pom(member.name))):
                    path = Path(member.name)
                    if path.is_absolute() or '..' in path.parts:
                        raise ValueError('Unsafe upstream Git path')
                    output = target / path; output.parent.mkdir(parents=True, exist_ok=True)
                    output.write_bytes(tar.extractfile(member).read())
        with (folder / (label + '-api.txt')).open('w') as out:
            for source in sorted(target.rglob('*.java')):
                try: contracts = extract_contracts(source.read_text(errors='replace'))
                except ValueError: continue
                if contracts:
                    out.write('\n// ' + str(source.relative_to(target)) + '\n')
                    out.write('\n'.join(c['text'] for c in contracts) + '\n')
    write(folder / 'parse-failures.json', failures)
    write(manifest_path, {'versions': spec['versions'], 'spec': spec,
          'construction': 'upstream Git commits + Java AST declarations + original SyncBots ledger, build_episodes and build_card_index',
          'upstream_repository': spec['repository'], 'old_sha': old, 'new_sha': new,
          'source_id_kind': 'real upstream Git commit SHA', 'upstream_git': True,
          'downstream_inputs': [], 'candidate_commits': len(commits), 'episodes': episodes,
          'source_patterns': list(patterns), 'packaging_contracts': include_packaging,
          'commits_with_deltas': sum(bool(c.deltas) for c in commits), 'parse_failure_count': len(failures),
          'statistics': stats, 'index_sha256': digest(index.read_bytes()),
          'scripts_sha256': {str(p): digest(p.read_bytes()) for p in [Path(__file__), Path(ledger.__file__), PLATFORM/'scripts/migration_knowledge.py']},
          'limitations': 'production Java public/protected declarations; no merge-only deltas, no semantic behavior proof; inspect exact final target source'})
    return folder


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--spec', type=Path, required=True)
    parser.add_argument('--include-packaging', action='store_true')
    args = parser.parse_args()
    print(build(json.loads(args.spec.read_text()), args.include_packaging))
