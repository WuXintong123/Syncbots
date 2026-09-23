from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from java_card_relevance import diagnostic_anchors, filter_cards


def card(owner, old, new, symbols=None):
    return {'card_id': owner, 'contract_evidence': [{'path': owner + '.java', 'old_text': old,
            'new_text': new, 'symbols': symbols or [owner]}], 'examples': []}


class CardRelevance(unittest.TestCase):
    def test_removed_shading_requires_matching_diagnostic_namespace(self):
        from java_git_knowledge import deltas_for_pom
        old = '<project><relocation><pattern>net.buddy</pattern><shadedPattern>lib.internal.buddy</shadedPattern></relocation></project>'
        deltas = deltas_for_pom(old, '<project/>', 'pom.xml')
        self.assertEqual(len(deltas), 1)
        d = deltas[0]
        c = {'card_id': 'shading', 'contract_evidence': [{'path': d.path, 'old_text': d.old_text,
             'new_text': d.new_text, 'symbols': d.symbols}]}
        self.assertEqual(len(filter_cards([c], {'symbols': set(), 'packages': {'lib.internal.buddy.TypeCache'}})), 1)
        self.assertEqual(filter_cards([c], {'symbols': {'buddy'}, 'packages': {'unrelated.buddy'}}), [])
        self.assertEqual(deltas_for_pom(old, old, 'pom.xml'), [])

    def test_same_callback_on_unrelated_owner_is_rejected(self):
        anchors = {'symbols': {'memberAdded'}, 'source_symbols': {'MembershipListener'}, 'packages': set()}
        cards = [card('MembershipListener', 'public void memberAdded(Event e)', 'public void memberAdded(NewEvent e)',
                      ['MembershipListener', 'memberAdded']),
                 card('ManagementCenterService', 'public void memberAdded(Event e)', 'public void memberAdded(NewEvent e)',
                      ['ManagementCenterService', 'memberAdded'])]
        self.assertEqual([c['card_id'] for c in filter_cards(cards, anchors)], ['MembershipListener'])

    def test_common_message_name_does_not_select_unrelated_annotation(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp); (repo / 'A.java').write_text('import javax.validation.constraints.NotBlank;\n')
            anchors = diagnostic_anchors(repo, '[ERROR] A.java:[1,10] package javax.validation.constraints does not exist')
            candidates = [card('NotBlank', 'package javax.validation.constraints;', 'package jakarta.validation.constraints;'),
                          card('AssertFalse', 'String message();', 'String message() default "x";', ['AssertFalse', 'message'])]
            self.assertEqual([c['card_id'] for c in filter_cards(candidates, anchors)], ['NotBlank'])

    def test_owner_import_does_not_make_unrelated_method_change_relevant(self):
        anchors = {'symbols': {'Assertions', 'TypeCache'}, 'packages': set()}
        candidates = [card('Assertions', 'public T assertThatComparable(T v)', 'public R assertThatComparable(T v)',
                           ['Assertions', 'assertThatComparable'])]
        self.assertEqual(filter_cards(candidates, anchors), [])

    def test_intermediate_transition_absent_from_release_endpoint_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for side, package in [('old', 'a'), ('new', 'c')]:
                (root / (side + '-source')).mkdir()
                (root / (side + '-source') / 'A.java').write_text('package ' + package + ';\nclass A {}')
            anchors = {'symbols': {'A'}, 'packages': set()}
            self.assertEqual(filter_cards([card('A', 'package a;', 'package b;')], anchors, root), [])
            selected = filter_cards([card('A', 'package a;', 'package c;')], anchors, root)
            self.assertEqual(len(selected), 1)
            self.assertTrue(selected[0]['release_endpoint_checked'])

    def test_empty_diagnostic_does_not_fall_back_to_repository_cards(self):
        self.assertEqual(filter_cards([card('A', 'package a;', 'package b;')],
                                    {'symbols': set(), 'packages': set()}), [])


if __name__ == '__main__':
    unittest.main()
