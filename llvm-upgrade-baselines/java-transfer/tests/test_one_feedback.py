import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from initial_error_inputs import export, resolve_files
from java_validation import run, copy_candidate, fingerprint


class OneFeedback(unittest.TestCase):
    def test_delivery_preserves_optional_broken_symlinks(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); repo = root / 'repo'; (repo / 'scala').mkdir(parents=True)
            (repo / 'A.java').write_text('class A {}')
            (repo / 'scala/build.sbt').symlink_to('build-2.12.tpl')
            copy_candidate(repo, root / 'delivery')
            link = root / 'delivery/scala/build.sbt'
            self.assertTrue(link.is_symlink())
            self.assertEqual(str(link.readlink()), 'build-2.12.tpl')
            self.assertEqual(fingerprint(repo), fingerprint(root / 'delivery'))

    def test_feedback_edits_allowed_but_second_build_blocked(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); repo = root / 'repo'; repo.mkdir()
            source = repo / 'A.java'; source.write_text('class A { Missing x; }')
            config = root / 'config.json'
            config.write_text(json.dumps({'repo': str(repo), 'output': str(root), 'command': ['unused'],
                                          'java_home': tmp, 'max_builds': 1, 'snapshot_candidate': True}))
            with patch('java_validation.validate', return_value={'passed': False, 'status': 'compilation_failure'}) as build:
                self.assertEqual(run(config)['status'], 'compilation_failure')
                source.write_text('class A { String x; }')
                self.assertEqual(run(config)['status'], 'budget_exhausted')
                self.assertEqual(build.call_count, 1)
                self.assertEqual((root / 'validation-1-candidate/A.java').read_text(), 'class A { Missing x; }')
                self.assertEqual(source.read_text(), 'class A { String x; }')

    def test_initial_files_are_unrepaired_source_and_diagnostic_paths_are_local(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); repo = root / 'repo'; path = repo / 'module/src/main/java/p/A.java'
            path.parent.mkdir(parents=True); path.write_text('package p; class A { Missing x; }')
            log = root / 'breaking.log'
            log.write_text('[ERROR] /private/dataset/task/breaking/module/src/main/java/p/A.java:[1,22] cannot find symbol\n')
            files, diagnostic = export(repo, log, root / 'input')
            self.assertEqual(files[0]['path'], 'module/src/main/java/p/A.java')
            self.assertNotIn('/private/dataset', diagnostic)
            self.assertEqual((root / 'input/files/module/src/main/java/p/A.java').read_text(), path.read_text())

    def test_missing_initial_file_is_not_silently_omitted(self):
        with self.assertRaises(ValueError):
            resolve_files('[ERROR] /old/src/A.java:[2,3] missing', ['src/B.java'])


if __name__ == '__main__':
    unittest.main()
