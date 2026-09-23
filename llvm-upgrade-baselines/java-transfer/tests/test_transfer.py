import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from prepare_dataset import group, select
from java_knowledge import augment, changes, focus_evidence, retrieve, validate_cards
from export_bump import apply_layer, destination
from run_pair import parse_java


class TransferTests(unittest.TestCase):
    def test_oci_export_is_scoped_and_whiteouts_applied(self):
        import io
        import tarfile
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.assertIsNone(destination('etc/shadow', '/project', root))
            with self.assertRaises(ValueError):
                destination('project/../../outside', '/project', root)
            target = root / 'out/project'
            target.mkdir(parents=True)
            (target / 'old.java').write_text('old')
            layer = root / 'layer.tar'
            with tarfile.open(layer, 'w') as archive:
                for name, data in [('project/.wh.old.java', b''), ('project/New.java', b'new')]:
                    info = tarfile.TarInfo(name); info.size = len(data); archive.addfile(info, io.BytesIO(data))
            apply_layer(layer, '/project', root / 'out')
            self.assertFalse((target / 'old.java').exists())
            self.assertEqual((target / 'New.java').read_text(), 'new')

    def test_focus_one_public_signature_hop(self):
        evidence = [{'old_path': None, 'new_path': name + '.java', 'old_text': '', 'new_text': text}
                    for name, text in [('ClientApi', 'public NextApi configure() { Internal impl; }'),
                                       ('NextApi', 'public FarAway next() { }'), ('Internal', ''), ('FarAway', '')]]
        selected = focus_evidence(evidence, 'import pkg.ClientApi;')
        self.assertEqual([e['new_path'] for e in selected], ['ClientApi.java', 'NextApi.java'])

    def test_selection_groups_disjoint_and_outcome_independent(self):
        rows = []
        for i in range(40):
            for j in range(2):
                rows.append({'breakingCommit': f'{i:03}-{j}', 'projectOrganisation': 'org', 'project': f'p{i}-{j}',
                    'updatedDependency': dict(dependencyGroupID='g', dependencyArtifactID=f'a{i}', previousVersion='1', newVersion='2')})
        first = select(rows)
        for row in rows:
            row['passed'] = True
        self.assertEqual(first, select(list(reversed(rows))))
        dev, evaluation, _ = first
        self.assertFalse({group(r) for r in rows if r['breakingCommit'] in dev} &
                         {group(r) for r in rows if r['breakingCommit'] in evaluation})

    def test_package_move_has_both_source_sides(self):
        result = changes({'javax/annotation/Priority.java': 'package javax.annotation;'},
                         {'jakarta/annotation/Priority.java': 'package jakarta.annotation;'})
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]['new_path'], 'jakarta/annotation/Priority.java')

    def test_unsubstantiated_contract_rejected(self):
        e = [{'id': 'a', 'old_text': 'old()', 'new_text': 'new(int i)'}]
        c = {'title': 'change', 'summary': 'observed', 'migration_action': 'adapt', 'symbols': ['old'],
             'evidence_ids': ['a'], 'examples': [{'old_text': 'old()', 'new_text': 'new()'}]}
        accepted, rejected = validate_cards([c], e)
        self.assertFalse(accepted)
        self.assertEqual(len(rejected), 1)

    def test_fallback_is_byte_identical(self):
        prompt = 'original\nP8 prompt\n'
        with tempfile.TemporaryDirectory() as tmp, patch('java_knowledge.knowledge_dir', return_value=Path(tmp)):
            output, coverage = augment({}, prompt)
            self.assertEqual(output, prompt)
            self.assertTrue(coverage['fallback'])

    def test_version_mismatch_fails_and_api_diff_is_not_client_usage(self):
        row = {'updatedDependency': dict(dependencyGroupID='g', dependencyArtifactID='a', previousVersion='1', newVersion='2')}
        card = {'id': 'x', 'symbols': ['OnlyInApiDiff'], 'examples': [{'old_text': 'old()', 'new_text': 'new()'}]}
        prompt = 'the following client code fails:\n```java\nclass C {}\n```\nOnlyInApiDiff'
        with tempfile.TemporaryDirectory() as tmp, patch('java_knowledge.knowledge_dir', return_value=Path(tmp)):
            p = Path(tmp) / 'cards.json'
            p.write_text(json.dumps({'version_key': row['updatedDependency'], 'cards': [card]}))
            self.assertEqual(retrieve(row, prompt)[0], [])
            data = json.loads(p.read_text()); data['version_key']['newVersion'] = '3'; p.write_text(json.dumps(data))
            with self.assertRaises(ValueError):
                retrieve(row, prompt)

    def test_truncated_code_not_applied(self):
        with self.assertRaises(ValueError):
            parse_java('```java\nclass C {')
        self.assertEqual(parse_java('```java\nclass C {}\n```').strip(), 'class C {}')


if __name__ == '__main__':
    unittest.main()
