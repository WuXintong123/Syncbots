#!/usr/bin/env python3
"""Resume a failed snapshot copy after agent completion, without rerunning the agent."""
import argparse
import json
from pathlib import Path
import subprocess
from types import SimpleNamespace
from common import digest, lock, record, write
from java_validation import fingerprint
from run_codex_java import finalize_delivery


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--state-root', type=Path, required=True)
    p.add_argument('--commit', required=True)
    args = p.parse_args()
    root = args.state_root.resolve(); output = root / 'o3' / args.commit
    task = json.loads((root / 'tasks' / (args.commit + '.json')).read_text())
    manifest = json.loads((output / 'manifest.json').read_text())
    if manifest['protocol'] != 'java-one-feedback-platform-final-v1':
        raise ValueError('Unexpected protocol')
    if (output / 'result.json').exists() or (output / 'platform-final').exists():
        raise ValueError('Refusing to repeat platform validation')
    events = [json.loads(line) for line in (output / 'codex-events.jsonl').read_text().splitlines() if line.strip()]
    if not events or events[-1]['type'] != 'turn.completed':
        raise ValueError('No successful agent completion event')
    row = record(args.commit)
    with lock(digest('java:' + row['projectOrganisation'] + '/' + row['project'])[:24] + '.lock'):
        checkout = output / 'checkout'
        completion = output / 'agent-completion.json'
        if completion.exists():
            saved = json.loads(completion.read_text())
            if saved['exit_code'] != 0 or saved['submitted_fingerprint'] != fingerprint(checkout):
                raise ValueError('Submission changed after agent completion')
        else:
            # Legacy run failed before completion checkpoints were introduced.
            # Its delivery-copy branch is entered only after call_ai_tool returns 0.
            initial = subprocess.check_output(['git', '-C', str(checkout), 'rev-list', '--max-parents=0', 'HEAD'], text=True).splitlines()
            if len(initial) != 1:
                raise ValueError('Ambiguous initial checkout commit')
            files = subprocess.check_output(['git', '-C', str(checkout), 'ls-tree', '-r', '--name-only', initial[0]], text=True).splitlines()
            poms = {f: digest(subprocess.check_output(['git', '-C', str(checkout), 'show', initial[0] + ':' + f]))
                    for f in files if Path(f).name == 'pom.xml'}
            state = output / 'validation-state.json'
            builds = len(json.loads(state.read_text())['attempts']) if state.exists() else 0
            saved = {'exit_code': 0, 'initial_commit': initial[0], 'initial_files': files, 'initial_poms': poms,
                     'submitted_fingerprint': fingerprint(checkout),
                     'runtime': {'max_builds': 1, 'max_validations': 1, 'validation_attempts': builds,
                                 'build_attempts': builds, 'reconstructed_from_persisted_validation_state': True},
                     'recovery_evidence': 'turn.completed event and failed host delivery-copy branch; no agent rerun'}
            write(completion, saved)
        if (output / 'delivery').exists():
            (output / 'delivery').rename(output / 'delivery-copy-error')
        write(output / 'delivery-recovery.json', {'reason': 'Preserve original dangling symlink during snapshot copy',
              'new_model_requests': 0, 'new_agent_builds': 0, 'platform_builds_before_recovery': 0})
        finalize_delivery(SimpleNamespace(output=output, repair_protocol='one-feedback'), checkout,
                          Path(task['knowledge']), manifest['qualification'], 0, saved['runtime'],
                          set(saved['initial_files']), saved['initial_poms'], saved['initial_commit'],
                          output / 'validation-config.json')


if __name__ == '__main__':
    main()
