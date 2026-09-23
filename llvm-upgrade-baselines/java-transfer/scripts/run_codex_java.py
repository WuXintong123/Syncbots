#!/usr/bin/env python3
"""Native Codex + shared SyncBots MCP/index, isolated Java task checkout."""
import argparse
import json
import os
import re
from pathlib import Path
import shlex
import shutil
import subprocess
import sys
import yaml

from common import ROOT, PLATFORM, digest, lock, model_arguments, record, version_key, write
from run_pair import archive
from run_pair import validate as platform_validate
from initial_error_inputs import export as export_initial_errors
from upstream_java import folder_for, java_retrieve
from java_validation import fingerprint, run as validate, copy_candidate
from repair_delivery import run_two_rounds, source_snapshot, changed_sources, knowledge_delivery
sys.path.insert(0, str(PLATFORM))
from codex_kb_runner import integration
from codex_kb_runner.integration import compact_migration_context
from scripts.run_instance import call_ai_tool


def main():
    if (ROOT / 'MODEL_EXECUTION_HOLD.json').exists():
        raise SystemExit('Java model execution is on hold: user requested preparation and confirmation first.')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--commit', required=True)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument('--repository', type=Path)
    source.add_argument('--bump-export', type=Path)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--preflight', type=Path, required=True)
    parser.add_argument('--knowledge-folder', type=Path, help='Frozen upstream index selected by task preparation')
    parser.add_argument('--cohort-manifest', type=Path, help='Approved audited stratified cohort; host-only metadata')
    parser.add_argument('--timeout', type=int, default=7200)
    parser.add_argument('--repair-protocol', choices=['iterative', 'one-feedback'], default='iterative')
    parser.add_argument('--knowledge-transport', choices=['native', 'mcp-cli'], default='native')
    model_arguments(parser)
    args = parser.parse_args()
    args.output = args.output.resolve()
    one_feedback = args.repair_protocol == 'one-feedback'
    agent_build_limit = 1 if one_feedback else 3
    row = record(args.commit)
    selected = None
    if args.cohort_manifest:
        cohort = json.loads(args.cohort_manifest.read_text())
        if not cohort.get('repair_execution_authorized'):
            raise ValueError('Cohort execution is not authorized')
        if cohort.get('execution_protocol', {}).get('name', args.repair_protocol) != args.repair_protocol:
            raise ValueError('Requested repair protocol differs from the approved cohort')
        selected = next((t for t in cohort['selected'] if t['commit'] == args.commit), None)
        if not selected or not selected.get('audit_passed'):
            raise ValueError('Task is not in the approved audited cohort')
    else:
        cohort = json.loads((ROOT / 'data/byam-o3-p8-failures.json').read_text())
        if args.commit not in cohort['failures']:
            raise ValueError('Not a published o3-mini/P8 failure')
    q = json.loads(args.preflight.read_text())
    if q['commit'] != args.commit or not q['pre_passed'] or q['breaking_status'] not in {'compilation_failure', 'test_failure'}:
        raise ValueError('Task is not qualified')
    upstream = args.knowledge_folder.resolve() if args.knowledge_folder else folder_for(version_key(row))
    manifest = json.loads((upstream / 'manifest.json').read_text())
    if manifest['versions'] != version_key(row):
        raise ValueError('Knowledge version mismatch')
    if not manifest.get('upstream_git') and not manifest.get('knowledge_unavailable'):
        raise ValueError('Current protocol requires upstream Git evidence, never artifact-only cards')
    if selected:
        if (not manifest.get('upstream_git') or manifest['statistics']['cards'] <= 0 or
                digest((upstream / 'cards.sqlite').read_bytes()) != selected['knowledge_index_sha256'] or
                args.preflight.resolve() != Path(selected['qualification']).resolve() or
                q.get('validation_scope', 'compile_and_test') != 'compile_and_test'):
            raise ValueError('Task inputs differ from the audited cohort')
    connection = yaml.safe_load(args.config.read_text())['codex']['connection']
    repo_name = 'java:' + row['projectOrganisation'] + '/' + row['project']
    with lock(digest(repo_name)[:24] + '.lock'), lock(args.api_lock_name or f'api-{args.api_index}.lock'):
        args.output.mkdir(parents=True, exist_ok=False)
        checkout = args.output / 'checkout'
        if args.bump_export:
            provenance = json.loads((args.bump_export / 'provenance.json').read_text())
            if provenance['commit'] != args.commit:
                raise ValueError('Snapshot mismatch')
            shutil.copytree(args.bump_export / 'breaking/project', checkout,
                            ignore=shutil.ignore_patterns('.git', 'target', '*.log'))
        else:
            archive(args.repository, args.commit, checkout)
        subprocess.run(['git', 'init', '-q', str(checkout)], check=True)
        subprocess.run(['git', '-C', str(checkout), 'add', '.'], check=True)
        subprocess.run(['git', '-C', str(checkout), '-c', 'user.name=Experiment', '-c',
                        'user.email=experiment@localhost', 'commit', '-qm', 'Pinned initial source'], check=True)
        initial_commit = subprocess.check_output(['git', '-C', str(checkout), 'rev-parse', 'HEAD'], text=True).strip()
        initial_files = set(subprocess.check_output(['git', '-C', str(checkout), 'ls-files', '-z'], text=True).split('\0'))
        initial_poms = {str(p.relative_to(checkout)): digest(p.read_bytes()) for p in checkout.rglob('pom.xml')}
        context = compact_migration_context(java_retrieve(upstream / 'cards.sqlite', checkout))
        context['java_backend'] = {'index': str(upstream / 'cards.sqlite'), 'repo': str(checkout)}
        context['versions'] = version_key(row)
        context_file = args.output / 'migration-context.json'
        write(context_file, context)
        validation_file = args.output / 'validation-config.json'
        write(validation_file, {'repo': str(checkout), 'output': str(args.output),
                                'command': q['validation_command'], 'java_home': q['java_home'], 'timeout': 1800,
                                'max_builds': agent_build_limit, 'snapshot_candidate': one_feedback,
                                **({'host_only': True, 'initial_sources': source_snapshot(checkout)} if one_feedback else {})})
        validation_command = shlex.join([sys.executable, str(ROOT / 'scripts/java_validation.py'),
                                         '--config', str(validation_file)])
        knowledge_command = shlex.join([sys.executable, str(PLATFORM / 'codex_kb_runner/mcp_client.py'),
            '--server', str(ROOT / 'scripts/java_mcp.py'), '--context', str(context_file),
            '--audit', str(args.output / 'knowledge-calls.jsonl')])
        initial_log = Path(q.get('breaking_log', str(args.preflight.parent / 'breaking.log')))
        diagnostic = '\n'.join(line for line in initial_log.read_text(errors='replace').splitlines()
                               if '[ERROR]' in line)
        initial_errors = []
        if one_feedback:
            initial_errors, diagnostic = export_initial_errors(checkout, initial_log, args.output / 'initial-input')
            context['java_backend']['repair_scope'] = {
                'initial_diagnostic': str(args.output / 'initial-input/diagnostics.txt'),
                'build_feedback': str(args.output / 'validation-1.log')}
            write(context_file, context)
        prompt = f'''Repair this Java repository after the pinned dependency upgrade.
Versions: {json.dumps(version_key(row))}
Use the supplied get_migration_context MCP tool before editing and after independent
build failures. This is the SyncBots upstream evidence/retrieval workflow adapted to Java.
Inspect downstream uses, verify exact target declarations, make minimal compatibility
edits preserving behavior, then validate and use diagnostics for the next repair.
Read the actual source before editing. Use real file edits (the patch tool or Python
file replacement). Writing a patch file or printing "patch applied" is not an edit.
Do not pass the patch tool's special format to the system patch program. Verify the
actual source diff before validation. Never simulate a tool or a successful result.
Migration cards are hypotheses, not proof. Never delete behavior because an API vanished.
Exact upstream source is available at {upstream / 'new-source'} and declarations at
{upstream / 'new-api.txt'}. Old declarations are at {upstream / 'old-api.txt'}.
Only inspect/edit this checkout and these upstream source/API files. Do not inspect
historical downstream commits, other experiments, vendor results, answer patches,
home configuration, credentials, knowledge construction code or validation implementation.
Do not change dependency versions, POMs, build settings, or remove/disable tests.
Do not reintroduce removed upstream types in dependency-owned namespaces or vendor
old upstream declarations to make compilation pass. Do not commit or stage changes.
All compilation and testing MUST use this exact host command (no Maven/javac directly):
{validation_command}
It allows at most 3 complete builds including tests per task. Requests and model output
have no explicit cap. Continue repairing while validation fails and builds remain.
The initial diagnostic below is qualification evidence and does not consume a build.
Do not call other agents or use external search/network. Finish after validation passes
or the host reports budget_exhausted. Report remaining failures faithfully.
INITIAL DIAGNOSTIC:
{diagnostic}
'''
        if one_feedback:
            prompt = prompt.replace('It allows at most 3 complete builds including tests per task. Requests and model output\n'
                                    'have no explicit cap. Continue repairing while validation fails and builds remain.',
                                    'It allows AT MOST ONE complete build including tests during your session. Requests and model output\n'
                                    'have no explicit cap. First inspect all listed initially failing files and make a coherent batch of edits,\n'
                                    'then call the validation command once. If it fails, use that feedback to revise the patch and retrieve\n'
                                    'more upstream evidence as needed. After that first validation, DO NOT compile, test, or invoke any\n'
                                    'validation command again, including targeted builds, Maven wrappers, javac, or alternate tools.\n'
                                    'Static source inspection and additional edits remain allowed. Deliver the final patch without another build.\n'
                                    'After your session ends, the host test platform will independently validate the submitted snapshot once.\n'
                                    'That final result will not be returned to you for additional repair.')
            prompt = prompt.replace('Finish after validation passes\nor the host reports budget_exhausted. Report remaining failures faithfully.',
                                    'Finish after your one validation passes, or after completing the unvalidated follow-up repair.\n'
                                    'Report the actual validation outcome and explicitly state which final edits remain unvalidated.')
            prompt += ('\nINITIAL FAILING FILES (read their complete contents before editing):\n' +
                       '\n'.join('- ' + f['path'] for f in initial_errors) +
                       '\nFull initial file copies and diagnostics are also supplied at ' +
                       str(args.output / 'initial-input') + '. You may read these files; edit only the checkout.\n')
        if args.knowledge_transport == 'mcp-cli':
            prompt += ('\nMCP ACCESS FOR THIS RUNTIME: invoke the real read-only MCP service with the shell command below. '
                       'Do not attempt native discovery or simulate its response. Execute it before editing; '
                       'after failures append --query followed by the quoted diagnostic. This command is an explicitly '
                       'allowed read-only host tool.\n' + knowledge_command + '\n')
        if one_feedback:
            prompt = prompt.replace('edits preserving behavior, then validate and use diagnostics for the next repair.',
                                    'edits preserving behavior. The host handles validation between repair rounds.')
            start = prompt.index('All compilation and testing MUST use')
            end = prompt.index('INITIAL DIAGNOSTIC:', start)
            prompt = (prompt[:start] +
                      'The host schedules TWO repair rounds around ONE intermediate build.\n'
                      'You only inspect, retrieve evidence and edit source. NEVER compile or run tests yourself.\n'
                      'Do not invoke Maven, wrappers, javac, or any validation helper.\n'
                      'Round 1 uses the initial errors; round 2 receives the actual intermediate build failure.\n'
                      'After round 2 the platform validates the delivered snapshot once, without returning feedback.\n'
                      'Requests and model output have no explicit cap. Do not call other agents or use external search/network.\n' +
                      prompt[end:])
            edit_command = shlex.join([sys.executable, str(ROOT / 'scripts/java_source_edit.py'), '--repo', str(checkout)])
            prompt += ('\nSOURCE EDIT HELPER: this explicitly allowed host tool immediately updates actual Java files.\n'
                       'Pass a JSON list on stdin: [{"path":"relative/path/File.java","old":"exact existing text",'
                       '"new":"replacement text"}]. Each old text must match exactly once. Read the source first.\n'
                       + edit_command + " <<'JSON'\n[YOUR_EXACT_REPLACEMENTS]\nJSON\n"
                       'Use native file editing or Python if preferred. Do not only save a patch file.\n')
            if args.knowledge_transport == 'mcp-cli':
                prompt = ('FIRST ACTION: invoke this exact MCP CLIENT command and read the returned migration cards.\n'
                          + knowledge_command + '\n'
                          'The client sends initialize and tools/call(get_migration_context) to the real MCP server. '
                          'Do not run the --server script on its own: that delivers no cards. '
                          'Only strongly diagnostic-related cards are returned. An empty MCP result is valid; '
                          'do not request unrelated cards merely to obtain a nonempty response.\n\n' + prompt)
        (args.output / 'prompt.txt').write_text(prompt)
        write(args.output / 'manifest.json', {'protocol': 'java-two-repair-rounds-diagnostic-mcp-v4' if one_feedback else ('java-upstream-git-stratified-v1' if selected else 'java-upstream-codex-v4'),
              'method': 'native Codex + SyncBots upstream Java API knowledge', 'model': connection['model'],
              'commit': args.commit, 'qualification': q, 'knowledge': manifest,
              'initial_cards': len(context['cards']), 'max_builds': agent_build_limit,
              'platform_final_builds': 1 if one_feedback else 0, 'initial_error_files': initial_errors,
              'knowledge_transport': args.knowledge_transport,
              'max_requests': None, 'max_output_tokens': None,
              'launcher_sha256': digest((PLATFORM / 'scripts/run_instance.py').read_bytes()),
              'scripts_sha256': {p.name: digest(p.read_bytes()) for p in Path(__file__).parent.glob('*.py')},
              'codex_version': subprocess.check_output(['codex', '--version'], text=True).strip()})
        environment = dict(os.environ)
        environment[connection['env_key']] = args.api_key_file.read_text().splitlines()[args.api_index - 1].strip()
        environment['JAVA_HOME'] = q['java_home']
        # Reuse the actual platform Codex launcher and MCP transport, with Java server adapter.
        integration._MCP_SERVER_PATH = ROOT / 'scripts/java_mcp.py'
        original_builder = integration.build_codex_command
        def command_builder(*pos, **kw):
            command = original_builder(*pos, **kw)
            command[-1:-1] = ['--config', 'shell_environment_policy.exclude=' + json.dumps([connection['env_key']]),
                              '--config', 'web_search="disabled"']
            command[-1:-1] = ['--config', 'features.goals=false', '--config', 'features.skill_search=false']
            command[-1:-1] = ['--config', 'features.apps=false', '--config', 'features.plugins=false']
            return command
        import scripts.run_instance as runner
        runner.build_codex_command = command_builder
        def invoke(repair_prompt, remaining):
            return call_ai_tool('codex', str(checkout), repair_prompt,
              timeout=remaining, env=environment, connection=connection,
              migration_context_path=str(context_file) if args.knowledge_transport == 'native' else '',
              mcp_audit_path=str(args.output / 'knowledge-calls.jsonl') if args.knowledge_transport == 'native' else '',
              max_builds=agent_build_limit, max_validations=agent_build_limit, full_build_commands=(validation_command,),
              disabled_skills=integration.disabled_upgrade_skill_paths(str(checkout),
                  str(Path.home() / '.codex/skills/upgrade-llvm-dependencies/SKILL.md')),
              guardrail_audit_path=str(args.output / 'guardrail.jsonl'),
              forbid_validation_commands=one_feedback)
        if one_feedback:
            code, stdout, stderr, runtime = run_two_rounds(checkout, args.output, prompt, invoke,
                  lambda: validate(validation_file, host=True), args.timeout,
                  knowledge_audit=args.output / 'knowledge-calls.jsonl', knowledge_command=knowledge_command)
        else:
            code, stdout, stderr, runtime = invoke(prompt, args.timeout)
        (args.output / 'codex-events.jsonl').write_text(stdout)
        (args.output / 'codex-stderr.log').write_text(stderr)
        write(args.output / 'agent-completion.json', {'exit_code': code, 'runtime': runtime,
              'initial_commit': initial_commit, 'initial_files': sorted(initial_files),
              'initial_poms': initial_poms, 'submitted_fingerprint': fingerprint(checkout)})
        finalize_delivery(args, checkout, upstream, q, code, runtime,
                          initial_files, initial_poms, initial_commit, validation_file)


def finalize_delivery(args, checkout, upstream, q, code, runtime, initial_files, initial_poms, initial_commit, validation_file):
    """Host-only delivery/evaluation; can resume after an agent already exited."""
    one_feedback = args.repair_protocol == 'one-feedback'
    # Host final check uses the same budget and reuses a passed unchanged candidate.
    state_path = args.output / 'validation-state.json'
    state = json.loads(state_path.read_text()) if state_path.exists() else {'attempts': []}
    last = state['attempts'][-1] if state['attempts'] else {}
    agent_validation = dict(last)
    submitted_fingerprint = fingerprint(checkout)
    config = json.loads(validation_file.read_text())
    delivery_enforced = 'initial_sources' in config
    source_changes = changed_sources(config['initial_sources'], source_snapshot(checkout)) if delivery_enforced else None
    rounds_file = args.output / 'repair-rounds.json'
    rounds = json.loads(rounds_file.read_text()) if rounds_file.exists() else None
    platform_ran = False
    if one_feedback and code == 0 and (not delivery_enforced or source_changes):
        # The agent has exited. Freeze its submission before independent evaluation;
        # the platform never returns these diagnostics to the repair session.
        delivery = args.output / 'delivery'
        copy_candidate(checkout, delivery)
        if fingerprint(delivery) != submitted_fingerprint:
            raise ValueError('Delivered snapshot does not match the final candidate')
        platform = args.output / 'platform-final'; platform.mkdir()
        write(platform / 'submission.json', {'fingerprint': submitted_fingerprint,
              'agent_builds': len(state['attempts']), 'agent_exit_code': code,
              'feedback_returned_to_agent': False})
        last = platform_validate(q['validation_command'], delivery, platform / 'validation.log', Path(q['java_home']), 1800)
        platform_ran = True
        last.update({'attempt': 1, 'fingerprint': submitted_fingerprint, 'log': str(platform / 'validation.log'),
                     'evaluator': 'independent_platform_after_agent_exit', 'feedback_returned_to_agent': False})
        write(platform / 'result.json', last)
    elif not one_feedback and code == 0 and len(state['attempts']) < 3 and (not last.get('passed') or last.get('fingerprint') != fingerprint(checkout)):
        last = validate(validation_file)
    current = fingerprint(checkout)
    passed = bool(last.get('passed') and last.get('fingerprint') == current)
    poms = {str(p.relative_to(checkout)): digest(p.read_bytes()) for p in checkout.rglob('pom.xml')
            if 'target' not in p.relative_to(checkout).parts}
    poms_preserved = poms == initial_poms
    valid = poms_preserved
    shadow_api_files = []
    for path in checkout.rglob('*.java'):
        relative = str(path.relative_to(checkout))
        if 'target' in path.relative_to(checkout).parts or relative in initial_files:
            continue
        package = re.search(r'(?m)^\s*package\s+([\w.]+)\s*;', path.read_text(errors='replace'))
        if package:
            # Upstream Git archives include module/src/main/java prefixes.
            def upstream_type(candidate):
                declaration = re.search(r'(?m)^\s*package\s+([\w.]+)\s*;', candidate.read_text(errors='replace'))
                return declaration and declaration.group(1) == package.group(1)
            if any(upstream_type(candidate) for side in ['old', 'new']
                   for candidate in (upstream / (side + '-source')).rglob(path.name)):
                shadow_api_files.append(relative)
    audit = args.output / 'knowledge-calls.jsonl'
    knowledge_calls = len(audit.read_text().splitlines()) if audit.exists() else 0
    delivered_knowledge = knowledge_delivery(audit)
    validation_passed = passed
    valid = valid and not shadow_api_files and knowledge_calls > 0
    if delivery_enforced:
        valid = valid and delivered_knowledge['calls'] > 0
    status = last.get('status', 'agent_error' if code else 'not_validated')
    if not valid:
        status = 'protocol_violation'; passed = False
    if valid and not passed and last.get('passed'):
        status = 'unvalidated_final_changes'
    if code != 0 and not state['attempts']:
        status = 'agent_error'
    if one_feedback and code != 0:
        status = 'agent_error'; passed = False
    if one_feedback and len(state['attempts']) > 1:
        status = 'protocol_violation'; passed = False; valid = False
    if delivery_enforced and not source_changes:
        status = 'no_source_changes'; passed = False; valid = False
    if delivery_enforced and source_changes and code == 0 and (
            len(state['attempts']) != 1 or not rounds or
            (not agent_validation.get('passed') and len(rounds['rounds']) != 2)):
        status = 'incomplete_repair_protocol'; passed = False; valid = False
    write(args.output / 'result.json', {'status': status, 'passed': passed, 'codex_exit_code': code,
          'validation': last, 'runtime': runtime, 'poms_preserved': poms_preserved,
          'repair_protocol': args.repair_protocol, 'agent_builds': len(state['attempts']),
          'agent_validation': agent_validation,
          'platform_builds': int(platform_ran),
          'source_changes': source_changes, 'repair_rounds': rounds,
          'post_feedback_edits': bool(agent_validation and submitted_fingerprint != agent_validation.get('fingerprint_after', agent_validation.get('fingerprint'))),
          'validation_passed': validation_passed, 'protocol_valid': valid,
          'reintroduced_upstream_types': shadow_api_files,
          'knowledge_calls': knowledge_calls,
          'knowledge_delivery': delivered_knowledge,
          'validation_scope': q.get('validation_scope', 'compile_and_test')})
    (args.output / 'patch.diff').write_bytes(subprocess.check_output(['git', '-C', str(checkout), 'diff', initial_commit]))
    # git diff omits new untracked files; retain their exact bytes separately.
    for path in checkout.rglob('*'):
        relative = path.relative_to(checkout)
        if path.is_file() and str(relative) not in initial_files and not any(x in {'.git', 'target', '.agents'} for x in relative.parts):
            target = args.output / 'added-files' / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, target)
    print(json.dumps({'status': status, 'passed': passed}))



if __name__ == '__main__':
    main()
