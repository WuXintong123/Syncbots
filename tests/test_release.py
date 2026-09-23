"""Cross-component checks for the relocated publication package."""
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT/'tools'))
from syncbots import environment
from reproduce_results import compute


class ReleaseTests(unittest.TestCase):
    def test_report_keeps_over_budget_observations(self):
        summary, rows = compute()
        stats = summary['llvm']['No knowledge guidance']['overall']
        self.assertEqual((stats['raw_final_passed'], stats['budget_passed'], stats['over_budget_tasks']), (121,102,22))
        self.assertEqual(len(rows), 396)
        row=next(r for r in rows if r['historical_category']=='category2' and r['instance_id']=='iree-org__iree-c6c633dce9a0')
        self.assertEqual(row['build_rounds'],4)
        self.assertFalse(row['budget_pass'])

    def test_plan_from_another_directory_matches_frozen_cohort(self):
        frozen=json.loads((ROOT/'experiments/paper/rq3_cross_model.json').read_text())
        for command in ['baseline','cross-model']:
            result=subprocess.check_output([sys.executable,str(ROOT/'syncbots.py'),command,'--action','plan'],cwd='/tmp',env=environment(),text=True)
            plan=json.loads(result)
            self.assertEqual({t['instance_id'] for t in plan['tasks']},set(frozen['selected_ids']))
            if command=='cross-model':self.assertEqual(plan['runs'],20)

    def test_builtin_build_commands_load_without_external_agent_framework(self):
        script='''
import run_instance
from pathlib import Path
conf=run_instance.load_config(str(Path(__import__('os').environ['SYNCBOTS_ROOT'])/'llvm-upgrade-test-platform/config/repos.yaml'))
for repo, settings in conf['repos'].items():
    build,test,env=run_instance.get_build_test_commands(repo,settings['local_path'],conf['syncbots_path'])
    assert build and test, repo
    assert '${SYNCBOTS_' not in settings['local_path']
from repository_commands import get_build_test_commands
'''
        subprocess.run([sys.executable,'-c',script],cwd='/tmp',env=environment(),check=True,capture_output=True)

    def test_renamed_method_is_owned_by_syncbots(self):
        from codex_kb_runner.integration import CATEGORY_PROFILES
        self.assertIn('syncbots',CATEGORY_PROFILES)
        self.assertNotIn('category3',CATEGORY_PROFILES)
        self.assertEqual((ROOT/'llvm-upgrade-test-platform/codex_kb_runner').resolve(),ROOT/'SyncBots/codex_kb_runner')
        self.assertEqual((ROOT/'llvm-upgrade-test-platform/scripts/run_retrieval_pilot.py').resolve(),ROOT/'SyncBots/run_api.py')

    def test_java_prepare_is_a_read_only_plan_by_default(self):
        result=subprocess.check_output([sys.executable,str(ROOT/'syncbots.py'),'java','prepare'],cwd='/tmp',env=environment(),text=True)
        self.assertEqual(len(json.loads(result)['tasks']),20)


if __name__=='__main__':unittest.main()
