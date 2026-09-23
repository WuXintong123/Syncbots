#!/usr/bin/env python3
"""Java adapter around the existing SyncBots read-only MCP implementation."""
from pathlib import Path
import json
import sys
import shlex
from common import PLATFORM
sys.path.insert(0, str(PLATFORM))
from codex_kb_runner import mcp_server as server
from codex_kb_runner.integration import compact_migration_context
from upstream_java import java_retrieve
from java_card_relevance import diagnostic_anchors, filter_cards

original_definition = server._tool_definition
original_handle = server.handle_request
received_requests = 0


def definition():
    result = original_definition()
    result['title'] = 'Get Java migration context'
    result['description'] = result['description'].replace('LLVM', 'Java upstream')
    return result


def focused(context, arguments):
    backend = context['java_backend']
    query = ' '.join(str(arguments.get(k, '')) for k in ['query', 'diagnostic', 'file'])
    query += ' ' + ' '.join(arguments.get('symbols', []))
    scope = backend.get('repair_scope')
    if not scope:
        # Never fall back to broad repository suggestions in the repair service.
        return []
    diagnostic_path = Path(scope['initial_diagnostic'])
    feedback_path = Path(scope['build_feedback'])
    if feedback_path.exists():
        diagnostic_path = feedback_path
    diagnostic = diagnostic_path.read_text(errors='replace')
    anchors = diagnostic_anchors(Path(backend['repo']), diagnostic)
    focused_query = ' '.join(sorted(anchors['symbols'])) + ' ' + query.strip()
    result = java_retrieve(Path(backend['index']), Path(backend['repo']), focused_query, 128)
    candidates = compact_migration_context(result)['cards']
    selected = filter_cards(candidates, anchors, Path(backend['index']).parent)
    return selected[:int(arguments.get('limit') or 8)]


def handle(request, context, audit):
    global received_requests
    received_requests += 1
    response = original_handle(request, context, audit)
    if response and request.get('method') == 'tools/call':
        for item in response.get('result', {}).get('content', []):
            if item.get('type') == 'text':
                payload = json.loads(item['text'])
                payload.pop('java_backend', None)
                item['text'] = json.dumps(payload, ensure_ascii=False)
    return response


server.SERVER_NAME = 'java-migration-knowledge'
server.SERVER_INSTRUCTIONS = server.SERVER_INSTRUCTIONS.replace('LLVM', 'Java upstream')
server._tool_definition = definition
server._focused_cards = focused
server.handle_request = handle

if __name__ == '__main__':
    server.main()
    if not received_requests:
        client = shlex.join([sys.executable, str(PLATFORM / 'codex_kb_runner/mcp_client.py'),
                            '--server', str(Path(__file__).resolve()), *sys.argv[1:]])
        print('No MCP JSON-RPC request was received; no migration cards were delivered. '
              'Invoke the real MCP client instead:\n' + client, file=sys.stderr)
        raise SystemExit(2)
