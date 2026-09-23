"""Conservative diagnostic-to-contract matching; never pads an empty result."""
from pathlib import Path
from functools import lru_cache
import re


GENERIC = {'get', 'set', 'message', 'value', 'name', 'size', 'length', 'equals',
           'hashCode', 'toString', 'String', 'Object', 'Class', 'List', 'Map', 'Set',
           'Collection', 'Optional', 'T', 'E', 'R', 'public', 'private', 'static',
           'final', 'return', 'new', 'this', 'class', 'void', 'int', 'boolean',
           'package', 'import', 'java', 'javax', 'jakarta', 'org', 'com'}


def diagnostic_anchors(repo, diagnostic):
    symbols = set()
    source_symbols = set()
    packages = set(re.findall(r'(?:package|cannot access|class file for)\s+([A-Za-z_$][\w.$]*)', diagnostic))
    symbols.update(re.findall(r'symbol:\s*(?:class|variable|method|interface)\s+([\w$]+)', diagnostic))
    for package in packages:
        symbols.add(package.rsplit('.', 1)[-1])
    # Read only the exact compiler-reported source lines, not all repository symbols.
    source_files = None
    lines = re.findall(r'(\S+\.java):\[(\d+)(?:,\d+)?\]', diagnostic)
    for name, number in lines:
        path = Path(name)
        if not path.is_absolute():
            path = repo / path
        if not path.is_file() or not path.resolve().is_relative_to(repo.resolve()):
            if source_files is None:
                source_files = list(repo.rglob('*.java'))
            candidates = [p for p in source_files if name.endswith(str(p.relative_to(repo)))]
            if not candidates:
                continue
            path = max(candidates, key=lambda p: len(str(p.relative_to(repo))))
        text = path.read_text(errors='replace')
        source_symbols.update(re.findall(r'\b[A-Za-z_$][\w$]*\b', text))
        source = text.splitlines()
        if 1 <= int(number) <= len(source):
            symbols.update(re.findall(r'\b[A-Za-z_$][\w$]*\b', source[int(number)-1]))
    return {'symbols': symbols - GENERIC, 'packages': packages,
            'source_symbols': source_symbols - GENERIC}


def relevance(card, anchors):
    reasons = []
    wanted = anchors['symbols']
    for evidence in card.get('contract_evidence', []):
        old = evidence.get('old_text', '')
        new = evidence.get('new_text', '')
        symbols = set(evidence.get('symbols', []))
        simple = {s.rsplit('.', 1)[-1] for s in symbols} - GENERIC
        owner = Path(evidence.get('path', '')).stem
        if Path(evidence.get('path', '')).name == 'pom.xml':
            namespaces = re.findall(r'<(?:pattern|shadedPattern)>\s*([^<]+?)\s*</(?:pattern|shadedPattern)>', old)
            matched = [namespace for namespace in namespaces if any(
                package == namespace or package.startswith(namespace + '.')
                for package in anchors.get('packages', set()))]
            if matched:
                reasons.append({'kind': 'diagnostic_namespace_relocation', 'namespaces': matched,
                                'upstream_path': evidence['path']})
            continue
        # A changed member must itself appear in an error/erroneous line. A broad
        # owner import (e.g. Assertions) alone does not justify all its methods.
        member = re.findall(r'\b([A-Za-z_$][\w$]*)\s*\(', old)
        is_package = old.lstrip().startswith('package ')
        is_type = bool(re.search(r'\b(?:class|interface|enum|record)\s+' + re.escape(owner) + r'\b', old))
        if is_package or is_type:
            matches = {owner} & wanted
        elif member:
            # Last call-like token can be an annotation default; intersect with
            # collector symbols to retain only the declared API member name.
            members = set(member) & simple
            matches = members & wanted if owner in anchors.get('source_symbols', wanted) else set()
        else:
            matches = simple & wanted if owner in anchors.get('source_symbols', wanted) else set()
        if matches:
            reasons.append({'kind': 'diagnostic_api_symbol', 'symbols': sorted(matches),
                            'upstream_path': evidence.get('path')})
    return reasons


def filter_cards(cards, anchors, upstream_folder=None):
    @lru_cache(maxsize=None)
    def sources(side, path):
        root = upstream_folder / (side + '-source')
        exact = root / path
        paths = [exact] if exact.is_file() else list(root.rglob(Path(path).name))
        return [p.read_text(errors='replace') for p in paths if p.is_file()]

    def endpoint_valid(evidence):
        if upstream_folder is None:
            return True
        path = evidence.get('path', '')
        if (not (path.endswith('.java') or Path(path).name == 'pom.xml')
                or '..' in Path(path).parts or Path(path).is_absolute()):
            return False
        before, after = sources('old', path), sources('new', path)
        old, new = evidence.get('old_text', ''), evidence.get('new_text', '')
        return (bool(old) and any(old in text for text in before) and
                (any(new in text for text in after) if new else not any(old in text for text in after)))

    selected = []
    for card in cards:
        evidence = [e for e in card.get('contract_evidence', [])
                    if relevance({'contract_evidence': [e]}, anchors) and endpoint_valid(e)]
        reasons = relevance({'contract_evidence': evidence}, anchors)
        if reasons:
            pairs = {(e.get('old_text'), e.get('new_text')) for e in evidence}
            selected.append({**card, 'contract_evidence': evidence,
                             'examples': [e for e in card.get('examples', [])
                                          if (e.get('old_text'), e.get('new_text')) in pairs],
                             'diagnostic_relevance': reasons,
                             'release_endpoint_checked': upstream_folder is not None})
    return selected
