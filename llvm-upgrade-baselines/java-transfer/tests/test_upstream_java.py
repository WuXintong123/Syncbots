import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from upstream_java import contract_changes, parse_javap, java_retrieve, shared
from java_validation import run, fingerprint
from run_pair import validate


class UpstreamContracts(unittest.TestCase):
    def test_public_api_and_package_move(self):
        old = parse_javap('public interface javax.annotation.Priority extends java.lang.annotation.Annotation {\n  public abstract int value();\n}\nclass Internal {\n public void irrelevant();\n}\n')
        new = parse_javap('public interface jakarta.annotation.Priority extends java.lang.annotation.Annotation {\n  public abstract int value();\n}\n')
        changes = contract_changes(old, new)
        self.assertEqual(len(changes), 1)
        self.assertEqual(changes[0]['new_class'], 'jakarta.annotation.Priority')
        self.assertNotIn('Internal', old)
        self.assertIn('Priority', changes[0]['symbols'])

    def test_additions_do_not_become_required_repairs(self):
        self.assertEqual(contract_changes({'A': ['public class A {', 'public void old();']},
                                         {'A': ['public class A {', 'public void old();', 'public void newMethod();']}), [])

    def test_ambiguous_package_move_is_not_invented(self):
        changes = contract_changes({'a.Foo': ['public class a.Foo {']},
                                   {'b.Foo': ['public class b.Foo {'], 'c.Foo': ['public class c.Foo {']})
        self.assertIsNone(changes[0]['new_class'])

    def test_java_query_keeps_pascal_case_identifiers(self):
        with patch.object(shared, 'retrieve_context', return_value={}) as retrieve:
            java_retrieve(Path('/index'), Path('/repo'), 'javax.annotation.Priority')
            self.assertIn('Priority', retrieve.call_args.kwargs['query_identifiers'])


class Budget(unittest.TestCase):
    def test_nested_build_tools_use_qualified_java_and_maven(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); java = root / 'jdk'; maven = root / 'maven/bin/mvn'
            (java / 'bin').mkdir(parents=True); maven.parent.mkdir(parents=True)
            executable = java / 'bin/java'
            executable.write_text('#!/bin/sh\necho qualified-java\n'); executable.chmod(0o755)
            maven.write_text('#!' + sys.executable + '\nimport sys,subprocess\n'
                             'if len(sys.argv)>1: print("qualified-maven")\n'
                             'else:\n'
                             ' assert subprocess.check_output(["java"],text=True).strip()=="qualified-java"\n'
                             ' assert subprocess.check_output(["mvn","nested"],text=True).strip()=="qualified-maven"\n')
            maven.chmod(0o755)
            self.assertTrue(validate([str(maven)], root, root / 'build.log', java, 10)['passed'])

    def test_failed_builds_are_counted_and_fourth_is_not_executed(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); repo = root / 'repo'; repo.mkdir()
            config = root / 'config.json'
            config.write_text(json.dumps({'output': str(root), 'repo': str(repo), 'command': ['unused'], 'java_home': tmp}))
            with patch('java_validation.validate', return_value={'passed': False, 'status': 'compilation_failure'}) as validator:
                for _ in range(3):
                    run(config)
                self.assertEqual(run(config)['status'], 'budget_exhausted')
                self.assertEqual(validator.call_count, 3)

    def test_pass_is_reused_only_for_unchanged_candidate(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); repo = root / 'repo'; repo.mkdir()
            source = repo / 'A.java'; source.write_text('class A {}')
            config = root / 'config.json'
            config.write_text(json.dumps({'output': str(root), 'repo': str(repo), 'command': ['unused'], 'java_home': tmp}))
            with patch('java_validation.validate', return_value={'passed': True, 'status': 'passed'}) as validator:
                run(config); run(config)
                self.assertEqual(validator.call_count, 1)
                source.write_text('class A { int x; }')
                run(config)
                self.assertEqual(validator.call_count, 2)


if __name__ == '__main__':
    unittest.main()
