#!/usr/bin/env python3
"""Single entry point for SyncBots, ablations, collection, MCP, and evidence."""
import argparse
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
PLATFORM = ROOT / 'llvm-upgrade-test-platform'
BASELINES = ROOT / 'llvm-upgrade-baselines'
DATASET = ROOT / 'experiments/datasets/qualified-dataset-iree70-v1-20260917'


def environment():
    env = dict(os.environ)
    env.setdefault('SYNCBOTS_ROOT', str(ROOT))
    env.setdefault('SYNCBOTS_WORKSPACE', str(ROOT))
    env.setdefault('SYNCBOTS_REPOS', str(ROOT / 'external/repos'))
    paths = [ROOT / 'SyncBots', PLATFORM, PLATFORM / 'scripts', ROOT / 'llvm-upgrade-collector']
    env['PYTHONPATH'] = os.pathsep.join(map(str, paths)) + os.pathsep + env.get('PYTHONPATH', '')
    env['PYTHONDONTWRITEBYTECODE'] = '1'
    return env


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    for name, help_text in {
        'run': 'Run SyncBots (native Codex; one instance unless --batch)',
        'ablation': 'Run category1 or category2 (--category required)',
        'baseline': 'F&K/Byam adapted executor: --action plan/preflight/run/batch/summarize',
        'cross-model': 'SyncBots through the controlled API executor',
        'collect': 'Collect LLVM dependency synchronization tasks',
        'ledger': 'Build upstream compatibility evidence',
        'knowledge': 'Build/query the migration-card index',
        'mcp': 'Start the read-only LLVM migration MCP server',
        'java': 'Java transfer tools: run/queue/prepare/knowledge/audit',
        'report': 'Recompute paper results offline from packaged evidence',
        'check': 'Check release integrity, portable paths, and English READMEs',
        'test': 'Run the offline regression suites',
    }.items():
        p = sub.add_parser(name, help=help_text, add_help=False)
        p.add_argument('args', nargs=argparse.REMAINDER)
    # Parse only the dispatch key; pass all flags unchanged to the selected tool.
    if len(sys.argv) < 2 or sys.argv[1] in ['-h', '--help']:
        parser.print_help(); return 0
    command = sys.argv[1]
    if command not in sub.choices:
        parser.error('Unknown command: ' + command)
    args = sys.argv[2:]
    if args[:1] == ['--']:
        args = args[1:]
    env = environment()
    cwd = ROOT
    if command in ['run', 'ablation']:
        category = 'syncbots'
        if command == 'ablation':
            if '--category' not in args:
                if args == ['--help']:
                    print('ablation --category category1|category2 [--batch] [runner options]'); return 0
                parser.error('ablation requires --category category1 or category2')
            idx = args.index('--category')
            if idx + 1 >= len(args) or args[idx + 1] not in ['category1', 'category2']:
                parser.error('Expected category1 or category2')
            category = args[idx + 1]; del args[idx:idx + 2]
        if any(a.split('=')[0] in ['--test-category', '--prompt-profile'] for a in args):
            parser.error('The unified entry fixes the method and paper prompt profile')
        batch = '--batch' in args
        if batch: args.remove('--batch')
        script = PLATFORM / 'scripts' / ('run_batch.py' if batch else 'run_instance.py')
        defaults = ['--test-category', category, '--data-dir', str(DATASET), '--config', str(PLATFORM / 'config/repos.yaml'),
                    '--results-dir', str(ROOT / 'runs' / category), '--max-builds', '3', '--max-validations', '4']
        if category == 'category2': defaults += ['--prompt-profile', 'minimal-no-skill-v1']
        if batch: defaults += ['--sample-size', '0']
        args = defaults + args
        cwd = ROOT
    elif command in ['baseline', 'cross-model']:
        script = BASELINES / 'scripts/run_baselines.py'
        if command == 'cross-model':
            script = PLATFORM / 'scripts/run_retrieval_pilot.py'
            args = ['related', '--method', 'syncbots', '--methods', 'syncbots', '--output', str(ROOT / 'runs/cross-model')] + args
    elif command in ['collect', 'ledger']:
        module = 'pipeline' if command == 'collect' else 'compatibility_ledger'
        return subprocess.call([sys.executable, '-m', 'llvm_upgrade_collector.' + module, *args], cwd=cwd, env=env)
    elif command == 'knowledge': script = ROOT / 'SyncBots/migration_knowledge.py'
    elif command == 'mcp': script = ROOT / 'SyncBots/codex_kb_runner/mcp_server.py'
    elif command == 'java':
        choices = {'run': 'run_codex_java.py', 'queue': 'run_failure_queue.py', 'prepare': '../../../tools/prepare_java.py',
                   'knowledge': 'java_git_knowledge.py', 'audit': 'audit_upstream_knowledge.py',
                   'qualify': 'qualify_local.py', 'export': 'export_bump.py'}
        if not args or args[0] in ['-h', '--help']:
            print('java <' + '|'.join(choices) + '> [options; use --help]'); return 0
        action = args.pop(0)
        if action not in choices: parser.error('Unknown Java action: ' + action)
        script = BASELINES / 'java-transfer/scripts' / choices[action]
    elif command in ['report', 'check']:
        script = ROOT / 'tools' / ('reproduce_results.py' if command == 'report' else 'check_release.py')
    elif command == 'test':
        suites = [ROOT / 'tests', PLATFORM / 'tests', BASELINES / 'tests',
                  BASELINES / 'java-transfer/tests', ROOT / 'llvm-upgrade-collector/tests']
        for suite in suites:
            rc = subprocess.call([sys.executable, '-m', 'unittest', 'discover', '-s', str(suite), '-v'], cwd=ROOT, env=env)
            if rc: return rc
        return 0
    return subprocess.call([sys.executable, str(script), *args], cwd=cwd, env=env)


if __name__ == '__main__':
    raise SystemExit(main())
