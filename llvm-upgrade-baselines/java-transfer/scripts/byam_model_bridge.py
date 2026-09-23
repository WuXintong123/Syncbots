#!/usr/bin/env python3
"""Native Byam PYTHON_SCRIPT hook: preserve P8, optionally append versioned cards."""
import argparse
import json
import os
from pathlib import Path
import sys

from common import ROOT, call_model, digest, record, write
from java_knowledge import augment


def main():
    if os.environ.get('MAX_ATTEMPT') != '1':
        raise ValueError('Native Byam must run with MAX_ATTEMPT=1 for this protocol')
    prompt_path = Path(sys.argv[1]).resolve()
    settings = json.loads(Path(os.environ['SYNCBOTS_JAVA_RUN_CONFIG']).read_text())
    row = record(settings['commit'])
    # One frozen file generation per native invocation; no repair feedback calls.
    prompt = prompt_path.read_text()
    coverage = {'status': 'baseline', 'card_ids': [], 'fallback': False}
    if settings['arm'] == 'knowledge':
        prompt, coverage = augment(row, prompt)
    elif settings['arm'] != 'baseline':
        raise ValueError('Unknown arm')
    folder = Path(settings['output']) / digest(str(prompt_path))[:20]
    folder.mkdir(parents=True, exist_ok=False)
    (folder / 'prompt.txt').write_text(prompt)
    write(folder / 'coverage.json', coverage)
    args = argparse.Namespace(config=Path(settings['config']), api_key_file=Path(settings['api_key_file']),
                              api_index=settings['api_index'])
    response = call_model(args, prompt, folder / 'model')
    print(response)


if __name__ == '__main__':
    main()
