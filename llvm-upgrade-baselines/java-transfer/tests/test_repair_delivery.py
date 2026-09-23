import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch, Mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from repair_delivery import source_snapshot, changed_sources, run_two_rounds, knowledge_delivery
from java_source_edit import apply_edits
from java_validation import run


def response(message):
    return json.dumps({'type': 'item.completed', 'item': {'type': 'agent_message', 'text': message}})


class Delivery(unittest.TestCase):
    def test_source_change_without_mcp_cards_cannot_trigger_build(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); (root / 'A.java').write_text('class A {}')
            audit = root / 'knowledge.jsonl'; prompts = []
            def invoke(prompt, remaining):
                prompts.append(prompt)
                if len(prompts) == 1:
                    (root / 'A.java').write_text('class A { int x; }')
                else:
                    with audit.open('a') as f:
                        f.write(json.dumps({'server': 'java-migration-knowledge',
                            'tool': 'get_migration_context', 'cards_returned': 1, 'card_ids': ['card-a']}) + '\n')
                return 0, response('done'), '', {}
            def build():
                self.assertEqual(len(prompts), 2)
                self.assertEqual(knowledge_delivery(audit)['cards_returned'], 1)
                return {'status': 'build_success', 'passed': True}
            compiler = Mock(side_effect=build)
            run_two_rounds(root, root, '', invoke, compiler, 60,
                           knowledge_audit=audit, knowledge_command='exact-mcp-client')
            compiler.assert_called_once()
            self.assertIn('MCP CALL REQUIRED', prompts[1])
            self.assertIn('exact-mcp-client', prompts[1])

    def test_zero_relevant_cards_is_a_valid_mcp_delivery(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); (root / 'A.java').write_text('class A {}')
            audit = root / 'knowledge.jsonl'
            def invoke(prompt, remaining):
                (root / 'A.java').write_text('class A { int x; }')
                audit.write_text(json.dumps({'server': 'java-migration-knowledge',
                    'tool': 'get_migration_context', 'cards_returned': 0, 'card_ids': []}) + '\n')
                return 0, response('No relevant cards; inspected upstream source'), '', {}
            build = Mock(return_value={'status': 'build_success', 'passed': True})
            run_two_rounds(root, root, '', invoke, build, 60, knowledge_audit=audit)
            build.assert_called_once()
            self.assertEqual(knowledge_delivery(audit)['calls'], 1)
            self.assertEqual(knowledge_delivery(audit)['cards_returned'], 0)

    def test_patch_text_retries_stay_in_round_without_extra_builds(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); repo = root / 'repo'; repo.mkdir()
            source = repo / 'A.java'; source.write_text('class A { Old x; }')
            initial = source_snapshot(repo)
            prompts = []
            def invoke(prompt, remaining):
                prompts.append(prompt)
                n = len(prompts)
                if n == 1:
                    (repo / 'patch.diff').write_text('*** Begin Patch\ntext only')
                elif n == 2:
                    apply_edits(repo, [{'path': 'A.java', 'old': 'Old', 'new': 'Wrong'}])
                elif n == 4:
                    apply_edits(repo, [{'path': 'A.java', 'old': 'Wrong', 'new': 'String'}])
                return 0, response('patch proposal'), '', {}
            log = root / 'build.log'; log.write_text('[ERROR] Wrong cannot be found')
            def build():
                self.assertIn('Wrong', source.read_text())
                return {'status': 'compilation_failure', 'passed': False, 'log': str(log)}
            compiler = Mock(side_effect=build)
            code, _, _, runtime = run_two_rounds(repo, root, 'initial inputs', invoke, compiler, 60)
            self.assertEqual(code, 0)
            self.assertEqual(compiler.call_count, 1)
            self.assertEqual(runtime['repair_invocations'], 4)
            self.assertIn('DELIVERY REJECTED', prompts[1])
            self.assertIn('[ERROR] Wrong cannot be found', prompts[2])
            self.assertIn('DELIVERY REJECTED', prompts[3])
            self.assertEqual(changed_sources(initial, source_snapshot(repo)), ['A.java'])
            result = json.loads((root / 'repair-rounds.json').read_text())
            self.assertTrue(result['delivery_complete'])
            self.assertEqual([r['invocations'] for r in result['rounds']], [2, 2])

    def test_passing_first_build_skips_second_round(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); (root / 'A.java').write_text('class A {}')
            def invoke(prompt, remaining):
                (root / 'A.java').write_text('class A { int x; }')
                return 0, response('done'), '', {}
            run_two_rounds(root, root, '', invoke, lambda: {'status': 'build_success', 'passed': True}, 60)
            result = json.loads((root / 'repair-rounds.json').read_text())
            self.assertEqual(len(result['rounds']), 1)
            self.assertTrue(result['delivery_complete'])

    def test_explicit_inability_is_recorded_without_fake_patch_or_build(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); (root / 'A.java').write_text('class A {}')
            def invoke(prompt, remaining):
                return 0, response('UNRESOLVED_NO_SAFE_EDIT: cannot safely repair'), '', {}
            build = Mock()
            run_two_rounds(root, root, '', invoke, build, 60)
            build.assert_not_called()
            result = json.loads((root / 'repair-rounds.json').read_text())
            self.assertFalse(result['delivery_complete'])
            self.assertEqual(result['changed_sources'], [])

    def test_edit_batch_validates_before_writing(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); source = root / 'A.java'; source.write_text('class A { Old x; }')
            with self.assertRaises(ValueError):
                apply_edits(root, [{'path': 'A.java', 'old': 'Old', 'new': 'String'},
                                  {'path': 'A.java', 'old': 'missing', 'new': 'X'}])
            self.assertEqual(source.read_text(), 'class A { Old x; }')
            for path in ('../A.java', '/tmp/A.java', 'pom.xml'):
                with self.assertRaises(ValueError):
                    apply_edits(root, [{'path': path, 'old': 'Old', 'new': 'String'}])

    def test_agent_cannot_invoke_host_build_and_no_edit_consumes_no_budget(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); repo = root / 'repo'; repo.mkdir()
            source = repo / 'A.java'; source.write_text('class A {}')
            config = root / 'config.json'
            config.write_text(json.dumps({'repo': str(repo), 'output': str(root), 'command': ['unused'],
                'java_home': tmp, 'max_builds': 1, 'host_only': True, 'initial_sources': source_snapshot(repo)}))
            with patch('java_validation.validate', return_value={'status': 'compilation_failure', 'passed': False}) as build:
                self.assertEqual(run(config)['status'], 'host_owned_validation_only')
                self.assertEqual(run(config, host=True)['status'], 'no_source_changes')
                self.assertFalse((root / 'validation-state.json').exists())
                (repo / 'patch.diff').write_text('proposed edit')
                self.assertEqual(run(config, host=True)['status'], 'no_source_changes')
                source.write_text('class A { int x; }')
                self.assertEqual(run(config, host=True)['status'], 'compilation_failure')
                self.assertEqual(run(config, host=True)['status'], 'budget_exhausted')
                self.assertEqual(build.call_count, 1)


if __name__ == '__main__':
    unittest.main()
