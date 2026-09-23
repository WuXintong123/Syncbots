#!/usr/bin/env python3
"""Report partial compilation evidence separately from full tests and API errors."""
import json
from pathlib import Path
import re

from common import ROOT, record, write
from run_development import CASES


def main():
    rows = []
    cases = [('cdi', '4bba3fb6147e72946f64724fe55eee5d15ff6206', None, 'git', '')] + CASES
    for name, commit, qualification_name, _, _ in cases:
        folder = ROOT / 'results' / ('dev-' + name + '-terra-v1')
        qualification = ROOT / 'results' / str(qualification_name) / 'qualification.json' if qualification_name else ROOT / 'data/qualification-cdi.json'
        q = json.loads(qualification.read_text()) if qualification.exists() else {}
        row = {'task': name, 'commit': commit, 'scope': q.get('validation_scope', 'compile_and_test'),
               'qualified': q.get('pre_passed', False) and q.get('breaking_status') == 'compilation_failure', 'arms': {}}
        for arm in ['baseline', 'knowledge']:
            result_file = folder / arm / 'result.json'
            if not result_file.exists():
                row['arms'][arm] = {'status': 'pending'}; continue
            result = json.loads(result_file.read_text())
            files = []
            for item in sorted((folder / arm / 'files').glob('*/input.json')):
                inp = json.loads(item.read_text()); relative = Path(inp['file'])
                source = folder / arm / 'checkout' / relative
                code = source.read_text()
                package = re.search(r'^\s*package\s+([\w.]+)\s*;', code, re.M)
                parts = relative.parts
                class_path = None
                for index in range(len(parts) - 2):
                    if parts[index] == 'src' and parts[index + 1] in ['main', 'test'] and parts[index + 2] == 'java':
                        module = Path(*parts[:index])
                        output_kind = 'classes' if parts[index + 1] == 'main' else 'test-classes'
                        class_path = folder / arm / 'checkout' / module / 'target' / output_kind
                        if package:
                            class_path /= package.group(1).replace('.', '/')
                        class_path /= relative.stem + '.class'
                        break
                files.append({'file': str(relative), 'class_emitted': bool(class_path and class_path.exists()),
                              'class_path': str(class_path) if class_path else None,
                              'knowledge_cards': inp['coverage']['card_ids'],
                              'semantic_correctness': 'not established by compilation'})
            row['arms'][arm] = {'status': result['status'], 'validation_passed': result.get('passed', False),
                               'initial_files': len(files), 'initial_files_with_class_output': sum(f['class_emitted'] for f in files),
                               'files': files, 'requests': result.get('requests')}
        rows.append(row)
    write(ROOT / 'results/development-summary.json', {'scope': 'development only; mixed validation scopes must not be pooled as full-build success', 'tasks': rows})
    for r in rows:
        print(r['task'], r['scope'], {a: (v['status'], v.get('initial_files_with_class_output'), v.get('initial_files')) for a, v in r['arms'].items()})


if __name__ == '__main__':
    main()
