# LLVM migration knowledge pipeline

## Coverage and raw evidence

The upstream knowledge window is `2024-08-07T18:21:27Z` through
`2026-08-07T10:13:15Z`. The deterministic collector scans non-merge commits in
LLVM, MLIR, Clang, Flang, and LLD public include trees, their CMake modules, and
all `CMakeLists.txt` files. The latter is required to capture downstream link
target and generated-target compatibility changes.

The complete evidence is retained for audit and regeneration:

- `llvm-upstream-2024-08-07-to-2026-08-07.sqlite`: canonical ledger.
- `llvm-upstream-2024-08-07-to-2026-08-07.jsonl`: non-added contract export.
- `llvm-upstream-2024-08-07-to-2026-08-07-stats.json`: aggregate statistics.
- `llvm-upstream-2024-08-07-to-2026-08-07-report.md`: human-readable report.

These full artifacts are not supplied to the upgrade agent.

## Migration-card index

`llvm-migration-cards.sqlite` groups evidence by change episode, kind, and
component. It deduplicates identical contracts, aggregates symbols, paths, and
commits, creates an FTS5 index, and stores concise evidence-grounded migration
actions. The deterministic filtering stage removes ABI-annotation-only changes
and public-header implementation statements that are not downstream contracts.

`scripts/refine_migration_cards.py` can perform resumable offline Codex review
of high-signal cards. It classifies each card as `actionable`, `noise`, or
`ambiguous` and rewrites its summary/action under a strict JSON schema. The
prompt contains public upstream evidence only. Claims must remain grounded in
the stored old/new text and commits; cards classified as noise are excluded at
retrieval time.

Example offline refinement:

```bash
python scripts/refine_migration_cards.py \
  --index knowledge/llvm-migration-cards.sqlite \
  --max-cards 100 --batch-size 8
```

## Runtime retrieval

For category1 and category3, `scripts/run_instance.py` scans Git-tracked downstream
source, CMake, TableGen, and MLIR test files, excluding generated build directories
and submodule contents. It then:

1. extracts includes, qualified APIs, identifiers, CMake commands, and
   TableGen records;
2. matches them against the card symbol index and FTS5 contract text;
3. applies inverse-frequency weighting so generic symbols contribute less;
4. filters by the LLVM endpoint times and commits reachable from the target but
   not the base, when both commits are locally resolvable; exact inverse contract
   pairs are canceled, while partial overlaps still require target verification;
5. ranks by symbol/component match, risk, documentation, migration hints, and
   AI relevance;
6. the test-platform adapter initially delivers at most 5 cards with concrete
   downstream symbol locations and three contract examples per card. A symbol
   location is evidence of use, not proof that the complete migration applies;
7. a required, read-only STDIO MCP Server exposes only
   `get_migration_context`. Diagnostic queries search the full read-only index
   again instead of only reranking the initial pool. Empty matches remain empty.
   Internal backend paths are stripped from responses; audit logs include card IDs.

The Prompt contains neither the context path nor card contents. Codex obtains
the compact JSON payload only by calling the MCP tool. This retrieval is a
query against the interval-wide knowledge base, not a newly generated
before/after API diff. Category2 does not register the MCP Server and receives
neither migration knowledge nor an API diff.
Category1 disables compilation inside the Codex session, while category3 uses
the same knowledge with the compilation driver enabled.

## Reproduction

Build the ledger with the collector entry point, including the default public
surfaces and `:(glob)**/CMakeLists.txt`, then rebuild the exports and card index:

```bash
PYTHONPATH=${SYNCBOTS_WORKSPACE}/llvm-upgrade-collector \
python -m llvm_upgrade_collector.compatibility_ledger build \
  --repo-path ${SYNCBOTS_WORKSPACE}/llvm-project \
  --revision 20e75d44d9c03855b1a1adff9fb9f53c86213fce \
  --database knowledge/llvm-upstream-2024-08-07-to-2026-08-07.sqlite \
  --report knowledge/llvm-upstream-2024-08-07-to-2026-08-07-report.md \
  --stats-json knowledge/llvm-upstream-2024-08-07-to-2026-08-07-stats.json \
  --since 2024-08-07T18:21:27+00:00 \
  --until 2026-08-07T10:13:15+00:00 \
  --surface llvm/include --surface mlir/include --surface clang/include \
  --surface flang/include --surface lld/include \
  --surface llvm/cmake/modules --surface mlir/cmake/modules \
  --surface clang/cmake/modules --surface cmake \
  --surface ':(glob)**/CMakeLists.txt' --force

python scripts/export_interval_knowledge.py \
  --database knowledge/llvm-upstream-2024-08-07-to-2026-08-07.sqlite \
  --output knowledge/llvm-upstream-2024-08-07-to-2026-08-07.jsonl

python scripts/migration_knowledge.py build \
  --ledger knowledge/llvm-upstream-2024-08-07-to-2026-08-07.sqlite \
  --output knowledge/llvm-migration-cards.sqlite
```
