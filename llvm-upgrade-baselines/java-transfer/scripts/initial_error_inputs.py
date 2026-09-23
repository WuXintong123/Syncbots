"""Export initial failing files and diagnostics, never reference repairs or outcomes."""
import json
from pathlib import Path
import re
import shutil
from common import digest, write


def error_paths(log_text):
    return sorted(set(re.findall(r'^\[ERROR\]\s+(.+?\.java):(?:\[\d+,\d+\]|\d+:)', log_text, re.M)))


def resolve_files(log_text, relative_files):
    resolved = {}
    for path in error_paths(log_text):
        matches = [r for r in relative_files if path == r or path.endswith('/' + r)]
        if not matches:
            raise ValueError('Initial diagnostic file is missing from pinned source: ' + path)
        resolved[path] = max(matches, key=len)
    if not resolved:
        raise ValueError('No initial Java diagnostic files found')
    return resolved


def export(checkout, log_path, output):
    raw = log_path.read_text(errors='replace')
    resolved = resolve_files(raw, [str(p.relative_to(checkout)) for p in checkout.rglob('*.java')
                                   if 'target' not in p.relative_to(checkout).parts])
    files = []
    for relative in sorted(set(resolved.values())):
        source = checkout / relative
        target = output / 'files' / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)
        files.append({'path': relative, 'sha256': digest(source.read_bytes())})
    diagnostic = '\n'.join(line for line in raw.splitlines() if '[ERROR]' in line)
    for original, relative in sorted(resolved.items(), key=lambda item: -len(item[0])):
        diagnostic = diagnostic.replace(original, relative)
    # Remove qualification workspace locations from Maven's auxiliary log pointers.
    diagnostic = diagnostic.replace(str(log_path.parent), '<initial-environment>')
    output.mkdir(parents=True, exist_ok=True)
    (output / 'diagnostics.txt').write_text(diagnostic + '\n')
    write(output / 'files.json', {'source': 'unrepaired pinned checkout and initial qualification diagnostics',
                                'reference_repairs_used': False, 'files': files})
    return files, diagnostic
