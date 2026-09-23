#!/usr/bin/env python3
"""Export only project and Maven-cache files from public BUMP OCI layers.

No Docker daemon, image execution, host root files, or root permission is used.
"""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import shutil
import tarfile
import urllib.request

from common import ROOT, digest, record, write

REPOSITORY = 'chains-project/breaking-updates'


def file_digest(path):
    result = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            result.update(block)
    return result.hexdigest()


class Registry:
    def __init__(self, cache):
        self.cache = cache
        cache.mkdir(parents=True, exist_ok=True)
        url = 'https://ghcr.io/token?service=ghcr.io&scope=repository:' + REPOSITORY + ':pull'
        self.token = json.load(urllib.request.urlopen(url, timeout=60))['token']

    def request(self, path):
        return urllib.request.Request('https://ghcr.io/v2/' + REPOSITORY + '/' + path,
            headers={'Authorization': 'Bearer ' + self.token,
                     'Accept': 'application/vnd.docker.distribution.manifest.v2+json, application/vnd.oci.image.manifest.v1+json'})

    def manifest(self, tag):
        with urllib.request.urlopen(self.request('manifests/' + tag), timeout=90) as response:
            payload = response.read()
            sha = response.headers.get('Docker-Content-Digest')
        if sha and sha != 'sha256:' + digest(payload):
            raise ValueError('Manifest digest mismatch')
        return json.loads(payload), sha

    def blob(self, sha):
        algorithm, value = sha.split(':')
        assert algorithm == 'sha256' and len(value) == 64
        path = self.cache / value
        if path.exists():
            if file_digest(path) != value:
                raise ValueError('Cached blob digest mismatch')
            return path
        temporary = path.with_suffix('.partial')
        with urllib.request.urlopen(self.request('blobs/' + sha), timeout=180) as response, temporary.open('wb') as out:
            shutil.copyfileobj(response, out)
        if file_digest(temporary) != value:
            raise ValueError('Downloaded blob digest mismatch')
        temporary.replace(path)
        return path


def destination(name, working_dir, output):
    path = PurePosixPath(name.removeprefix('./').lstrip('/'))
    if '..' in path.parts:
        raise ValueError('Unsafe layer path')
    for prefix, target in [(working_dir.strip('/'), 'project'), ('root/.m2', 'm2')]:
        parent = PurePosixPath(prefix)
        if path == parent or parent in path.parents:
            relative = path.relative_to(parent)
            return output / target / str(relative)
    return None


def apply_layer(layer, working_dir, output):
    with tarfile.open(layer) as tar:
        entries = [(item, destination(item.name, working_dir, output)) for item in tar.getmembers()]
        # Whiteouts delete lower-layer content before the current layer is applied.
        for item, target in entries:
            if target is None or not target.name.startswith('.wh.'):
                continue
            if target.name == '.wh..wh..opq':
                victims = list(target.parent.iterdir()) if target.parent.exists() else []
            else:
                victims = [target.with_name(target.name[4:])]
            for victim in victims:
                if victim.is_symlink() or victim.is_file():
                    victim.unlink()
                elif victim.is_dir():
                    shutil.rmtree(victim)
        for item, target in entries:
            if target is None or target.name.startswith('.wh.'):
                continue
            if item.isdir():
                target.mkdir(parents=True, exist_ok=True)
            elif item.isfile():
                target.parent.mkdir(parents=True, exist_ok=True)
                with tar.extractfile(item) as source, target.open('wb') as out:
                    shutil.copyfileobj(source, out)
                target.chmod(item.mode & 0o777)
            elif item.issym() or item.islnk():
                # Do not silently dereference a path outside the selected trees.
                raise ValueError('Link in selected OCI data requires explicit handling: ' + item.name)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--commit', required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--cache', type=Path, default=ROOT / 'work/oci-blobs')
    args = parser.parse_args()
    row = record(args.commit)
    registry = Registry(args.cache)
    args.output.mkdir(parents=True, exist_ok=False)
    provenance = {'commit': args.commit, 'method': 'OCI data export; no image execution', 'images': {}}
    for phase in ['pre', 'breaking']:
        tag = args.commit + '-' + phase
        manifest, manifest_digest = registry.manifest(tag)
        config = json.loads(registry.blob(manifest['config']['digest']).read_text())
        workdir = config['config']['WorkingDir']
        if not workdir or workdir == '/':
            raise ValueError('Unexpected image working directory')
        output = args.output / phase
        output.mkdir()
        for i, layer in enumerate(manifest['layers']):
            print(json.dumps({'phase': phase, 'layer': i, 'bytes': layer['size']}), flush=True)
            apply_layer(registry.blob(layer['digest']), workdir, output)
        if not (output / 'project/pom.xml').exists():
            raise ValueError('Exported project has no root pom.xml')
        provenance['images'][phase] = {'tag': tag, 'manifest_digest': manifest_digest,
                'working_dir': workdir, 'command': config['config'].get('Cmd'),
                'config_digest': manifest['config']['digest'], 'layers': manifest['layers']}
        write(args.output / 'provenance.json', provenance)


if __name__ == '__main__':
    main()
