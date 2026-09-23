import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SERVER = ROOT / "codex_kb_runner" / "mcp_server.py"
sys.path.insert(0, str(ROOT))
from codex_kb_runner import mcp_server  # noqa: E402
from codex_kb_runner.mcp_client import query_context


class MigrationKnowledgeMcpTest(unittest.TestCase):
    def test_cli_client_uses_same_server_and_audit(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            context = root / "context.json"
            audit = root / "audit.jsonl"
            context.write_text(json.dumps({"cards": [{"card_id": "one", "title": "AnyVector"}]}))
            initial = query_context(context, audit, {})
            self.assertEqual(initial["cards"][0]["card_id"], "one")
            focused = query_context(context, audit, {"query": "MissingSpecificAPI"})
            self.assertEqual(focused["cards"], [])
            records = [json.loads(line) for line in audit.read_text().splitlines()]
            self.assertEqual([r["cards_returned"] for r in records], [1, 0])

    def test_stdio_handshake_tool_call_and_audit(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            context_path = root / "context.json"
            audit_path = root / "audit.jsonl"
            context = {
                "retrieval": {"delivered_cards": 1},
                "cards": [{"card_id": "card-1", "summary": "Use NewAPI"}],
            }
            context_path.write_text(json.dumps(context), encoding="utf-8")
            requests = [
                {
                    "jsonrpc": "2.0", "id": 1, "method": "initialize",
                    "params": {
                        "protocolVersion": "2025-06-18",
                        "capabilities": {},
                        "clientInfo": {"name": "test", "version": "1"},
                    },
                },
                {"jsonrpc": "2.0", "method": "notifications/initialized"},
                {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
                {
                    "jsonrpc": "2.0", "id": 3, "method": "tools/call",
                    "params": {
                        "name": "get_migration_context", "arguments": {},
                    },
                },
            ]
            completed = subprocess.run(
                [
                    sys.executable, str(SERVER), "--context", str(context_path),
                    "--audit", str(audit_path),
                ],
                input="".join(json.dumps(request) + "\n" for request in requests),
                capture_output=True,
                text=True,
                timeout=10,
            )

            self.assertEqual(completed.returncode, 0, completed.stderr)
            responses = [json.loads(line) for line in completed.stdout.splitlines()]
            self.assertEqual([response["id"] for response in responses], [1, 2, 3])
            self.assertIn("call get_migration_context", responses[0]["result"]["instructions"])
            tool = responses[1]["result"]["tools"][0]
            self.assertEqual(tool["name"], "get_migration_context")
            self.assertTrue(tool["annotations"]["readOnlyHint"])
            payload = json.loads(responses[2]["result"]["content"][0]["text"])
            self.assertEqual(payload["cards"][0]["card_id"], context["cards"][0]["card_id"])
            self.assertEqual(payload["retrieval"]["delivered_cards"], 1)
            self.assertEqual(payload["retrieval"]["delivery_policy"], "priority-with-exploration-v1")
            self.assertEqual(payload["retrieval"]["delivery_priority_counts"]["unverified"], 1)
            audit = json.loads(audit_path.read_text(encoding="utf-8"))
            self.assertEqual(audit["tool"], "get_migration_context")
            self.assertEqual(audit["cards_returned"], 1)
            self.assertNotIn("query", audit)
            self.assertIn("query_sha256", audit)

    def test_diagnostic_query_returns_focused_cards(self):
        context = {
            "retrieval": {"delivered_cards": 2},
            "cards": [{"card_id": "generic", "summary": "generic"}],
            "card_pool": [
                {"card_id": "opaque", "title": "Opaque properties",
                 "contract_evidence": [{"old_text": "OpaqueProperties", "new_text": "PropertyRef"}]},
                {"card_id": "tombstone", "title": "DenseMap tombstone",
                 "contract_evidence": [{"old_text": "getTombstoneKey", "new_text": "getEmptyKey"}]},
            ],
        }
        focused = mcp_server._focused_cards(
            context, {"diagnostic": "error: OpaqueProperties has not been declared"}
        )
        self.assertEqual([card["card_id"] for card in focused], ["opaque"])

    def test_validate_rejects_dataset_reference(self):
        with tempfile.TemporaryDirectory() as temp:
            context_path = Path(temp) / "context.json"
            context_path.write_text(
                json.dumps({"cards": [], "source_dataset": "out-v2"}),
                encoding="utf-8",
            )
            completed = subprocess.run(
                [sys.executable, str(SERVER), "--context", str(context_path), "--validate"],
                capture_output=True,
                text=True,
                timeout=10,
            )

            self.assertNotEqual(completed.returncode, 0)
            self.assertIn("forbidden dataset reference", completed.stderr)

    def test_no_match_does_not_recycle_initial_cards(self):
        context = {"cards": [{"card_id": "wrong", "title": "OpenMP WrapperTrait"}]}
        self.assertEqual(mcp_server._focused_cards(context, {"symbols": ["MissingSpecificAPI"]}), [])

    def test_initial_delivery_keeps_only_a_small_unverified_tail(self):
        context = {"cards": [
            {"card_id": f"card-{index}", "title": "same"}
            for index in range(5)
        ]}
        cards = mcp_server._focused_cards(context, {})
        self.assertEqual(len(cards), 2)
        self.assertEqual(sum(card["delivery_priority"] == 2 for card in cards), 2)

    def test_initial_and_focused_queries_share_priority_audit_and_exploration(self):
        cards = [
            {"card_id": f"exact-{index}", "title": "RareLookup", "applicability": "confirmed_exact_contract_use"}
            for index in range(6)
        ] + [{"card_id": "lead", "title": "RareLookup"}]
        context = {"cards": [], "card_pool": cards}
        original = json.dumps(context, sort_keys=True)
        with tempfile.TemporaryDirectory() as temporary:
            audit = Path(temporary) / "audit.jsonl"
            for arguments in ({"limit": 5}, {"query": "RareLookup", "limit": 5}):
                response = mcp_server.handle_request({
                    "id": 1, "method": "tools/call", "params": {
                        "name": mcp_server.TOOL_NAME, "arguments": arguments,
                    },
                }, context, audit)
                payload = json.loads(response["result"]["content"][0]["text"])
                self.assertEqual(payload["cards"][-1]["card_id"], "lead")
                self.assertEqual(payload["retrieval"]["delivery_priority_counts"], {
                    "exact_contract_use": 4, "symbol_use": 0, "unverified": 1,
                })
                self.assertEqual(payload["retrieval"]["selected_cards"], 5)
                self.assertEqual(payload["retrieval"]["delivered_cards"], 5)
                self.assertTrue(all(not card["verification"]["target_contract_verified"] for card in payload["cards"]))
                self.assertNotIn("card_pool", payload)
            records = [json.loads(line) for line in audit.read_text().splitlines()]
            self.assertTrue(all(row["card_priority_counts"]["unverified"] == 1 for row in records))
            self.assertNotIn("RareLookup", audit.read_text())
        self.assertEqual(json.dumps(context, sort_keys=True), original)

    def test_invalid_limit_is_rejected_without_server_import_or_audit_errors(self):
        for limit in (True, 0, -1, 21, "5", None):
            response = mcp_server.handle_request({
                "id": 1, "method": "tools/call", "params": {
                    "name": mcp_server.TOOL_NAME, "arguments": {"limit": limit},
                },
            }, {"cards": []}, None)
            self.assertEqual(response["error"]["code"], -32602)

    def test_explicit_zero_initial_limit_preserves_no_initial_card_mode(self):
        context = {"cards": [], "card_pool": [{"card_id": "lead"}], "retrieval": {"limit": 0}}
        self.assertEqual(mcp_server._focused_cards(context, {}), [])

    def test_private_backend_is_not_delivered(self):
        result = mcp_server.handle_request(
            {"id": 1, "method": "tools/call", "params": {
                "name": "get_migration_context", "arguments": {}}},
            {"cards": [], "_retrieval_backend": {"index_path": "/private/index.sqlite"}}, None,
        )
        self.assertNotIn("/private", json.dumps(result))

    def test_followup_can_retrieve_card_outside_initial_pool(self):
        with tempfile.TemporaryDirectory() as temp:
            repo = Path(temp)
            (repo / "use.cpp").write_text("void use() { concatAffineMaps(maps); }\n")
            context = {"cards": [], "card_pool": [], "_retrieval_backend": {
                "index_path": str(ROOT / "knowledge" / "llvm-migration-cards.sqlite"),
                "repo_path": temp, "llvm_before": "", "llvm_after": "",
            }}
            cards = mcp_server._focused_cards(context, {"symbols": ["concatAffineMaps"]})
            self.assertTrue(cards)
            self.assertTrue(any("concatAffineMaps" in json.dumps(card) for card in cards))

    def test_standalone_stdio_followup_resolves_backend_imports(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            context_path = root / "context.json"
            context_path.write_text(json.dumps({"cards": [], "_retrieval_backend": {
                "index_path": str(ROOT / "knowledge" / "llvm-migration-cards.sqlite"),
                "repo_path": temp, "llvm_before": "", "llvm_after": "",
            }}))
            request = {"id": 1, "method": "tools/call", "params": {
                "name": "get_migration_context", "arguments": {"symbols": ["concatAffineMaps"]}}}
            completed = subprocess.run(
                [sys.executable, str(SERVER), "--context", str(context_path)],
                input=json.dumps(request) + "\n", capture_output=True, text=True,
                cwd=temp, timeout=30,
            )
            self.assertEqual(completed.returncode, 0, completed.stderr)
            response = json.loads(completed.stdout)
            self.assertNotIn("error", response)
            payload = json.loads(response["result"]["content"][0]["text"])
            self.assertTrue(payload["cards"])
            self.assertNotIn("_retrieval_backend", payload)


if __name__ == "__main__":
    unittest.main()
