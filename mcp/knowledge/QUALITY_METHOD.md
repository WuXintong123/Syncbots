# Evidence-Calibrated LLVM Migration Retrieval

This knowledge-base version uses an evidence-calibrated retrieval layer. The
goal is to improve downstream repair accuracy while keeping every delivered
claim traceable to an upstream contract change. The method is deliberately
deterministic, so a paper experiment can regenerate the same index from the
same LLVM interval without sending the source dataset to a model.

## Method

Each migration card is an episode-level aggregation of normalized upstream
contract deltas. Retrieval is a two-stage ranking problem:

1. **Candidate generation.** Downstream source, build files, TableGen files,
   and MLIR tests are scanned for exact includes, qualified names, identifiers,
   and commands. Symbol matches use inverse document frequency, so a symbol
   shared by many cards contributes less than a symbol unique to one card.
2. **Evidence calibration.** A card must have either an exact contract token in
   the downstream checkout or a high-specificity symbol match. Matches based
   only on generic framework names are removed from the initial context. The
   same cards remain available to an explicit compiler-diagnostic query, where
   recall is more important than initial precision.
3. **Quality scoring.** Each card receives a deterministic evidence score
   `q(c) in [0, 1]`:

   `q = clip(0.05 S + 0.08 E + 0.12 M + 0.08 B + 0.025 D + 0.08 K, 0, 1)`.

   `S` is the number of strong symbols, `E` the number of concrete old/new
   examples, `M` and `B` are migration/breaking hints, `D` is documentation
   level, and `K` indicates a contract-like change kind. Cards are labeled
   low/medium/high at `q < 0.30`, `0.30 <= q < 0.60`, and `q >= 0.60`.
   Quality affects ranking only after downstream evidence has been established,
   so a high-risk but unrelated change cannot outrank an exact target contract.
4. **Temporal and graph consistency.** Cards are restricted to the LLVM
   endpoint interval and, when the local history is resolvable, to commits
   reachable from the target endpoint but not the base endpoint. Exact inverse
   contract pairs are canceled to suppress reverted changes.
5. **Diagnostic refinement.** Follow-up MCP queries use the complete index and
   the new compiler/test diagnostic. This avoids treating the initial top-five
   cards as a recall ceiling and allows a previously unseen exact contract to be
   retrieved after the first build failure.

The delivered context records `strong_symbol_matches`, `contract_tokens`,
`evidence_quality`, and `quality_tier` under `match_reasons`. These fields make
retrieval decisions auditable without exposing the source dataset or the full
upstream database. MCP audit logs store only card IDs and a diagnostic hash;
diagnostic text is never persisted.

## Reproducibility and evaluation

The method is deterministic for a fixed checkout, LLVM endpoints, and index.
Report retrieval precision as the fraction of initial cards with a confirmed
downstream use, and report diagnostic recall as the fraction of known failure
contracts retrieved by a focused query. Also report card compression, evidence
completeness, strong-symbol rate, normalization ratio, inverse-contract count,
and the median/90th-percentile `q`. Report repair outcomes separately using the
fixed three-way ablation: no knowledge, knowledge with compilation, and the
same knowledge with evidence calibration. Build/test pass rate is the primary
task metric; card count and MCP delivery rate are diagnostic metrics only.

`scripts/evaluate_retrieval_quality.py` emits these aggregate metrics and never
prints card text, repository names, instance IDs, or query text. A negative
category-3 minus category-2 difference is retained as an honest result rather
than being interpreted as evidence of improvement; additional paired runs are
required before claiming a task-level gain.

The calibration layer is implemented in
`scripts/migration_knowledge.py` and is covered by the migration and MCP unit
tests. It does not alter evaluation inputs and does not send dataset rows to
the model.
