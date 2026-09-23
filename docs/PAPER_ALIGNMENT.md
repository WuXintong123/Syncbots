# Alignment with the English paper

The reference is the supplied `paper_en.pdf`, pinned by SHA256 in
`experiments/paper/reference-paper.json`. This release does not alter the paper
or original observations. `python syncbots.py report` regenerates derived
outcomes and checks the following frozen results.

| Paper result | Reproduced value |
| --- | --- |
| Main SyncBots | 115/132, 87.1% |
| No knowledge guidance | 102/132, 77.3% |
| No compilation feedback | 89/132, 67.4% |
| SyncBots Pass@1/2/3/final counts | 8 / 76 / 111 / 115 |
| No-knowledge Pass@1/2/3/final counts | 16 / 77 / 100 / 102 |
| Mean validation rounds | 315/132 = 2.39 |
| Estimated model cost per task | $463.0427908 / 132 = $3.51 |
| Mean amortized cost per repository/day | $0.193 |
| Same 20 tasks: Sol without knowledge | 16/20 |
| Same 20 tasks: Sol / DeepSeek / Terra with knowledge | 19/20 / 17/20 / 13/20 |
| Java test passes: cards + Codex / historical Byam | 6/20 / 5/20 |
| Java valid build passes | 10/20 / 9/20 |

The Java rows match Table XI's two cumulative metrics. They use one fresh
replacement attempt for each of two invalid original deliveries, independent
of the replacement outcome. Both replacements are valid source edits with
compilation failures. The frozen original and selected progress files, each
replacement result and patch, and the per-case comparison are archived in
`experiments/java/`. A later supplementary single-case rerun is recorded but
does not change the selected 20-case table.

The paper also discusses Java documentation as complementary to upstream-Git
cards, using the Hazelcast manual as a concrete example. Its LLVM repository
inventory indicates sparse release-oriented MLIR migration records in the
audited window. The combined documentation-plus-card configuration and extra
Java feedback rounds are proposed extensions, not measured results here.

The RQ1 cost is a uniform historical token-price estimate and retains 73
missing-usage requests as missing. RQ3 uses its separately archived cost basis;
DeepSeek/Terra totals were supplied by the user in the original experiment,
not independently reconstructed billing data. Daily cost averages the five
repository rates: IREE uses 365 days, the others 730 days.

Category2 contains 121 raw final passes. Twenty-two runs exceed at least one
budget cap, including nineteen raw passes. The reported count is therefore
102, keeping every task in the denominator. Both the raw outcome and the
budget-filtered outcome are exported. No counter is clipped to three/four,
and no raw success is relabeled as an observed failure.

The paper's original command classification and build-pipeline grouping are
retained. The release reconstructs composite validation pairing from the saved
completion events and intervening edits and checks it against the frozen audit
for all 396 cases. Original trace hashes identify the private unredacted bytes;
the release inventory identifies the public sanitized bytes.

Patch-size/LCS and simulated review data, card-review evidence, and upstream
repository inventory are retained in `experiments/paper/`. The 20 patch reviews
are model-simulated reviews, not independent human reviews. The cross-model
executors and the historical Java comparison have protocol differences explained
in `PROTOCOL.md`; the package does not present them as isolated causal effects.
