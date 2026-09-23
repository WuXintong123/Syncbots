#!/usr/bin/env python3
"""Finish preparation with missing-artifact fallback after the initial worker."""
import argparse
from pathlib import Path
import subprocess
import sys
import time
from common import ROOT, write

p = argparse.ArgumentParser()
p.add_argument('--initial-pid', type=int, required=True)
args = p.parse_args()
while True:
    try:
        state = Path(f'/proc/{args.initial_pid}/stat').read_text().split()[2]
        if state == 'Z':
            break
    except FileNotFoundError:
        break
    time.sleep(10)
code = subprocess.call([sys.executable, str(ROOT / 'scripts/prepare_failure_tasks.py')])
write(ROOT / 'results/failure-experiment-v4/preparation-final.json', {'exit_code': code, 'finished_at': time.time()})
