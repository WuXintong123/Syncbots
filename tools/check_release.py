#!/usr/bin/env python3
"""Validate portable release content and a final file checksum inventory."""
import argparse
import ast
import gzip
import hashlib
import json
import os
from pathlib import Path
import re
import sqlite3

ROOT=Path(__file__).resolve().parents[1]
SKIP={'.git','__pycache__','.pytest_cache','.venv','runs','external','work','workdir','results','old-source','new-source'}
MANIFEST='SHA256SUMS.json'


def files(root=ROOT):
    for current, directories, names in os.walk(root, followlinks=False):
        directories[:]=sorted(d for d in directories if d not in SKIP and not d.endswith('.egg-info'))
        for name in directories[:]:
            path=Path(current)/name
            if path.is_symlink():
                yield path
                directories.remove(name)
        for name in sorted(names):
            if name == MANIFEST or name.endswith(('.pyc','.sqlite-wal','.sqlite-shm')):continue
            yield Path(current)/name


def inventory(paths):
    return {str(p.relative_to(ROOT)): {'symlink':os.readlink(p)} if p.is_symlink() else {'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size} for p in paths}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write-manifest',action='store_true',help='Refresh the final publication inventory after intentional edits')
    args=parser.parse_args()
    paths=list(files()); errors=[]
    # Public upstream sources contain illustrative/CI paths; check the local exporter's home.
    personal_path=re.compile(re.escape(str(Path.home()).encode())+rb'/')
    credential=re.compile(rb'\bsk-[A-Za-z0-9_-]{20,}')
    for p in paths:
        name=str(p.relative_to(ROOT))
        if p.is_symlink():
            if not p.exists() or not p.resolve().is_relative_to(ROOT):errors.append('Invalid internal symlink: '+name)
            continue
        raw=p.read_bytes()
        if len(raw)>=100*1024*1024:errors.append('File exceeds GitHub 100 MiB limit: '+name)
        try:
            body=gzip.decompress(raw) if p.suffix=='.gz' else raw
        except (OSError,EOFError):
            errors.append('Invalid gzip: '+name);continue
        if personal_path.search(body):errors.append('Personal absolute path: '+name)
        if credential.search(body):errors.append('Potential credential: '+name)
        if p.name.lower().startswith('readme'):
            if re.search('[\u3400-\u9fff]',body.decode('utf-8')):errors.append('Non-English README: '+name)
        if p.suffix=='.py' and 'references' not in p.parts:
            try:ast.parse(raw.decode('utf-8'),filename=name)
            except SyntaxError as e:errors.append('Python syntax: '+name+': '+str(e))
        if p.suffix=='.sqlite':
            with sqlite3.connect(f'file:{p}?mode=ro',uri=True) as db:
                if db.execute('PRAGMA quick_check').fetchone()[0]!='ok':errors.append('SQLite integrity: '+name)
    current=inventory(paths)
    if args.write_manifest and not errors:
        (ROOT/MANIFEST).write_text(json.dumps({'format':1,'files':current},indent=2,sort_keys=True)+'\n')
    if not (ROOT/MANIFEST).exists():errors.append('Missing checksum inventory; run check --write-manifest')
    else:
        recorded=json.loads((ROOT/MANIFEST).read_text())['files']
        for name in sorted(recorded.keys()|current.keys()):
            if recorded.get(name)!=current.get(name):errors.append('Checksum/inventory mismatch: '+name)
    if errors:
        print('\n'.join(errors));return 1
    total=sum(r.get('bytes',0) for r in current.values())
    print(f'Release checks passed: {len(current)} entries, {total/1024/1024:.1f} MiB; internal links, English READMEs, portable paths, credential scan, Python syntax, SQLite, and checksums.')
    return 0


if __name__=='__main__':raise SystemExit(main())
