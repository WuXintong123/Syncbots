import json
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import java_git_knowledge as knowledge
import audit_upstream_knowledge as provenance


class JavaGitKnowledge(unittest.TestCase):
    def test_private_implementation_does_not_create_contract_delta(self):
        a = 'package p; public class A { public int value(){return 1;} private int hidden(){return 2;} }'
        b = a.replace('return 1;', 'return 3;').replace('hidden()', 'changed()')
        self.assertEqual(knowledge.deltas_for_file(a, b, 'A.java'), [])

    def test_package_move_and_interface_implicit_public(self):
        a = 'package javax.foo; public interface Api { int call(); private int hidden(){return 1;} }'
        b = a.replace('javax.foo', 'jakarta.foo').replace('int call()', 'long call()')
        changes = knowledge.deltas_for_file(a, b, 'Api.java')
        self.assertEqual(len(changes), 2)
        self.assertTrue(any(d.old_text == 'package javax.foo;' for d in changes))
        self.assertTrue(any('long call()' in d.new_text for d in changes))

    def test_actual_git_commits_feed_original_episode_builder(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); repo = root / 'origin'; repo.mkdir()
            def git(*args):
                return subprocess.check_output(['git', '-C', str(repo), *args], text=True).strip()
            git('init', '-q'); git('config', 'user.email', 'test@example.com'); git('config', 'user.name', 'Test')
            source = repo / 'src/main/java/p/Api.java'; source.parent.mkdir(parents=True)
            source.write_text('package p; public class Api { public void oldName() {} }')
            git('add', '.'); git('commit', '-qm', 'base'); git('tag', 'v1')
            source.write_text('package p; public class Api { public void newName() {} }')
            git('commit', '-qam', 'Rename API (#12)'); first = git('rev-parse', 'HEAD')
            source.write_text('package p; public class Api { public void finalName() {} }')
            git('commit', '-qam', 'Finish API rename (#12)'); last = git('rev-parse', 'HEAD'); git('tag', 'v2')
            spec = {'repository': str(repo), 'old_ref': 'v1', 'new_ref': 'v2',
                    'versions': {'dependencyGroupID':'p', 'dependencyArtifactID':'api','previousVersion':'1','newVersion':'2'}}
            with patch.object(knowledge, 'ROOT', root):
                output = knowledge.build(spec)
            data = json.loads((output / 'manifest.json').read_text())
            self.assertEqual(data['episodes'], 1)
            self.assertEqual(data['candidate_commits'], 2)
            db = sqlite3.connect(output / 'ledger.sqlite')
            self.assertEqual({r[0] for r in db.execute('SELECT sha FROM commits')}, {first,last})
            self.assertEqual(db.execute('SELECT count(*) FROM deltas').fetchone()[0], 2)
            db.close()
            self.assertTrue(data['upstream_git'])
            self.assertEqual(data['downstream_inputs'], [])
            (root / 'data/selection.json').write_text(json.dumps({'records': [{'breakingCommit': 'a' * 40}]}))
            with patch.object(provenance, 'ROOT', root):
                self.assertTrue(provenance.audit(output)['passed'])
                db = sqlite3.connect(output / 'cards.sqlite')
                db.execute("UPDATE cards SET summary='BUILD_SUCCESS'")
                db.commit(); db.close()
                data['index_sha256'] = knowledge.digest((output / 'cards.sqlite').read_bytes())
                (output / 'manifest.json').write_text(json.dumps(data))
                report = provenance.audit(output)
                self.assertFalse(report['passed'])
                self.assertTrue(any('Benchmark identifier/outcome' in e for e in report['errors']))


if __name__ == '__main__': unittest.main()
