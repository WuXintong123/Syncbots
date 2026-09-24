# Experiment protocols

## Main LLVM experiment and ablations

The frozen benchmark has 132 tasks: IREE 70, StableHLO 19, CIRCT 7,
Torch-MLIR 18, and Triton 18. Qualification requires a passing original
revision, a failure after changing only the LLVM dependency, and a passing
historical repaired revision. Reference repairs are evaluation evidence, not
intended repair inputs.

| Entry | Migration cards and Skill | Agent-visible build/test feedback |
| --- | --- | --- |
| `run` (SyncBots) | Yes | Yes |
| `ablation --category category2` | No | Yes |
| `ablation --category category1` | Yes | No |

Category2 uses `minimal-no-skill-v1`; the historical `standard` category2 prompt
is a different experiment and must not be silently mixed into this ablation.
Each native Codex experiment has one repair session followed by independent
final scoring. Final scoring does not feed diagnostics back to the agent.

Paper budget: at most **three completed build rounds** and **four composite
validation rounds**. A build and the following test of the same candidate count
as one round, even if launched by separate commands. A later test after an edit
is another round. Triton's paired dependency/downstream installation commands
form one build pipeline. Incomplete intercepted commands and independent final
scoring are excluded from the historical round audit. Failed completed builds
count. Targeted probes are classified separately in the original audit.

The original native runtime monitor counted command events differently from the
post-run audit and did not prevent all over-budget sessions. Published results
therefore apply the audited budget filter. Do not claim all raw runs obeyed a
hard runtime cap or that changing a runner recreates historical model behavior.
The controlled API executor has explicit build/validation accounting; its fourth
round permits only test-input changes with unchanged compiled sources.

## Knowledge and evidence

LLVM cards come from an upstream-only compatibility ledger over the fixed
2024-08-07 to 2026-08-07 interval. The MCP service provides compact migration
context and focused diagnostic retrieval. Card delivery is supplementary evidence;
target API contracts and executable validation determine applicability.
Knowledge construction does not take downstream reference fixes as input.
Some historical native traces include reference-repair access; the paper
records this attribution limit, especially for the no-feedback arm.

## RQ3

The 20 LLVM tasks are selected by repository/time strata and a fixed hash using
task metadata. Sol reuses matching main-experiment native Codex results.
DeepSeek and Terra use the API tool executor. They are not identical executors;
model totals alone do not isolate a knowledge effect. The matched Sol ablation
is 16/20 versus 19/20 with cards and Skill. Costs use the archived source and
pricing definition for each experiment, not a newly guessed provider price.

F&K-inspired-MLIR and Byam-P8(-Iter)-MLIR are adaptations, not direct executions
of the Java tools. Their implementation checks are not paper repair results.

Java uses the fixed 20-task BUMP subset with historical Byam strata 5 build
successes, 4 test failures, and 11 compilation failures. The current v4 protocol
has one intermediate feedback build, a second edit opportunity if necessary,
and one independent final validation. A real MCP request is required, but zero
returned cards is valid. Retrieval checks diagnostic/API relevance and release
endpoints. Two original invalid deliveries received one fresh attempt each. The
initially selected result used those replacement outcomes even though both failed
compilation; there was no best-of-two selection. A later user-requested rerun of
`open-pdf-sign` compiled successfully but failed tests and violated the repair
protocol by reintroducing an upstream-owned type. The current paper counts its
final compilation as a build pass, without a protocol-validity filter, while
retaining the `protocol_violation` outcome. The original outcomes remain in
`experiments/java/run/`, and the selected summary and replacement evidence are
in `experiments/java/selected-20/`. The selected raw validation outcomes are
6 test passes, 5 test failures, and 9 compilation failures. Build passes are
11/20, while protocol-valid build passes are 10/20. These distinct metrics
must not be interchanged.
The Byam comparison uses published outcomes and is not a same-protocol causal
ablation. Earlier Java development batches are not pooled into the v4 totals.
