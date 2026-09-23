"""Source-only delivery gates and two repair phases around one host build."""
import json
from pathlib import Path
import time

from common import digest, write


def source_snapshot(repo):
    return {str(p.relative_to(repo)): digest(p.read_bytes())
            for p in sorted(repo.rglob('*.java'))
            if p.is_file() and not p.is_symlink()
            and not any(x in {'.git', 'target', '.agents'} for x in p.relative_to(repo).parts)}


def changed_sources(before, after):
    return sorted(p for p in before.keys() | after.keys() if before.get(p) != after.get(p))


def final_message(events):
    messages = []
    for line in events.splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            continue
        item = event.get('item', {})
        if event.get('type') == 'item.completed' and item.get('type') == 'agent_message':
            messages.append(item.get('text', ''))
    return '\n'.join(messages)


def knowledge_delivery(audit):
    records = []
    if audit and audit.exists():
        for line in audit.read_text().splitlines():
            try:
                row = json.loads(line)
            except ValueError:
                continue
            if (row.get('server') == 'java-migration-knowledge' and
                    row.get('tool') == 'get_migration_context' and 'cards_returned' in row):
                records.append(row)
    return {'calls': len(records), 'calls_with_cards': sum(r['cards_returned'] > 0 for r in records),
            'cards_returned': sum(r['cards_returned'] for r in records),
            'card_ids': sorted({c for r in records for c in r['card_ids'] if c})}


def run_two_rounds(repo, output, prompt, invoke, build, timeout, clock=time.monotonic,
                   knowledge_audit=None, knowledge_command=''):
    """invoke(prompt, remaining_seconds) edits only; build() is called once at most.

    Delivery retries receive only source-change checks and their own final response,
    never extra compiler feedback. They stay within the same repair round.
    """
    deadline = clock() + timeout
    initial = source_snapshot(repo)
    all_events, all_errors, calls = [], [], []
    report = {'rounds': [], 'intermediate_builds': 0, 'delivery_complete': False}
    feedback = ''
    previous_response = ''
    exit_code = 0
    for number in (1, 2):
        before = source_snapshot(repo)
        knowledge_start = knowledge_delivery(knowledge_audit)['calls']
        phase = {'round': number, 'invocations': 0, 'changed_sources': []}
        report['rounds'].append(phase)
        while clock() < deadline:
            remaining = max(1, int(deadline - clock()))
            instruction = (f'\nREPAIR ROUND {number} OF 2. Edit the real Java source files now. '
                           'Do not compile or run tests: the host owns all validation. '
                           'Before finishing inspect git diff and the changed source. '
                           'A saved patch file or a patch in your final response is not a delivery.\n')
            if number == 1:
                instruction += 'After a real source delivery, the host will build once and return its diagnostics if it fails.\n'
            else:
                instruction += ('The one intermediate build has been consumed. Use the feedback below to make your second repair. '
                                'There will be no further compiler feedback.\n' + feedback)
            if previous_response:
                instruction += ('\nYour previous final response is reproduced below for continuity. '
                                'The workspace is preserved; inspect what was actually applied.\n' + previous_response)
            if phase['invocations']:
                if not phase['changed_sources']:
                    instruction += ('\nDELIVERY REJECTED: no Java source content changed in this repair round. '
                                'Apply your intended edits using the source edit helper, native file editing, or Python. '
                                'This check did not run a build or consume a build. '
                                    'Do not make cosmetic edits merely to pass this check.\n')
                if knowledge_audit and knowledge_delivery(knowledge_audit)['calls'] <= knowledge_start:
                    instruction += ('\nMCP CALL REQUIRED: no real MCP tool response was recorded in this round. '
                                    'Starting java_mcp.py alone does not send a tools/call request. '
                                    'Run the following exact MCP client command and read its response before finishing. '
                                    'Zero relevant cards is an acceptable result; never fill the gap with unrelated cards. '
                                    'Existing source edits are preserved; no build has been added.\n' + knowledge_command + '\n')
            instruction += ('If you cannot make a safe repair, explicitly include UNRESOLVED_NO_SAFE_EDIT '
                            'in your final response with the reason; do not pretend to have applied changes.\n')
            call_number = len(calls) + 1
            phase['status'] = 'editing'
            write(output / 'repair-rounds.json', report)
            (output / f'round-{number}-call-{call_number}-prompt.txt').write_text(prompt + instruction)
            code, events, errors, runtime = invoke(prompt + instruction, remaining)
            all_events.append(events); all_errors.append(errors); calls.append(runtime)
            (output / f'round-{number}-call-{call_number}-events.jsonl').write_text(events)
            phase['invocations'] += 1
            phase['changed_sources'] = changed_sources(before, source_snapshot(repo))
            phase['knowledge'] = knowledge_delivery(knowledge_audit)
            knowledge_ok = (knowledge_audit is None or
                            phase['knowledge']['calls'] > knowledge_start)
            previous_response = final_message(events)
            phase['last_exit_code'] = code
            write(output / 'repair-rounds.json', report)
            if code != 0:
                phase['status'] = 'agent_error'
                exit_code = code
                break
            if phase['changed_sources'] and knowledge_ok:
                phase['status'] = 'source_changes_delivered'
                break
            if 'UNRESOLVED_NO_SAFE_EDIT' in previous_response:
                phase['status'] = 'explicitly_unresolved_without_edits'
                break
        else:
            phase['status'] = 'delivery_timeout'
            exit_code = -1
        if exit_code != 0 or phase.get('status') != 'source_changes_delivered':
            break
        if number == 1:
            result = build()
            report['intermediate_builds'] = 1
            report['intermediate_status'] = result['status']
            if result.get('passed'):
                report['delivery_complete'] = True
                break
            log = Path(result['log']).read_text(errors='replace') if result.get('log') else ''
            feedback = ('\nACTUAL INTERMEDIATE BUILD RESULT:\n' + json.dumps(result, ensure_ascii=False) +
                        '\nACTUAL INTERMEDIATE BUILD LOG:\n' + log + '\n')
            (output / 'round-2-feedback.txt').write_text(feedback)
        else:
            report['delivery_complete'] = True
    report['changed_sources'] = changed_sources(initial, source_snapshot(repo))
    write(output / 'repair-rounds.json', report)
    runtime = {'repair_invocations': len(calls), 'calls': calls,
               'build_attempts': report['intermediate_builds'],
               'validation_attempts': report['intermediate_builds'],
               'max_builds': 1, 'max_validations': 1}
    return exit_code, '\n'.join(all_events), '\n'.join(all_errors), runtime
