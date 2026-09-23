#!/usr/bin/env python3
"""Offline, non-generative retrieval check against a pristine pilot checkout."""
import json
import hashlib
from pathlib import Path
from migration_knowledge import retrieve_context, write_context

ROOT = Path(__file__).resolve().parents[1]
repo = ROOT / "workdir/retrieval-v3-iree-C"
output = ROOT / "results/retrieval-v3-pilot/offline"
output.mkdir(parents=True, exist_ok=True)
common = dict(index_path=ROOT / "knowledge/llvm-migration-cards.sqlite", repo_path=repo,
              llvm_repo=repo / "third_party/llvm-project",
              llvm_before="04082f21dde6f5722520d253d0d99f55b4834b7c",
              llvm_after="3833fdcdb01b69c2815db08388e0e092a79cbc58",
              limit=5, excluded_paths=("third_party/llvm-project",))
initial = retrieve_context(**common)
write_context(initial, output / "initial_context.json")
old = json.loads((ROOT / "results/dual-api-category23-five/iree/three-way-mcp-v2/syncbots/iree-org__iree-8cf207726908/llvm_migration_context.json").read_text())
report = {
    "scope": "retrieval-only; no inference about end-to-end pass rate",
    "old_initial_cards": len(old["cards"]), "new_initial_cards": len(initial["cards"]),
    "revision_graph_filter": initial["revision_graph_filter"],
    "queries": [],
}
for query in ["concatAffineMaps", "bufferization.to_tensor expected to", "MissingSpecificAPI"]:
    result = retrieve_context(**common, query=query)
    report["queries"].append({
        "query_sha256": hashlib.sha256(query.encode("utf-8")).hexdigest(),
        "query_token_count": len(query.split()),
        "cards_returned": len(result["cards"]),
    })
(output / "report.json").write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps(report, indent=2))
