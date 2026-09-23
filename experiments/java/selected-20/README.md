# Selected Java transfer outcomes

The paper's fixed 20-task BUMP cohort compares SyncBots with the historical
Byam o3-mini/P8 results. The two rows in Table XI are cumulative: a passing
test also counts as a valid build pass.

| Method | Valid build passes | Test passes |
| --- | ---: | ---: |
| Historical Byam | 9/20 | 5/20 |
| SyncBots | 10/20 | 6/20 |

SyncBots has 6 test passes, 4 valid test failures, and 10 compilation failures.
The historical Byam strata contain 5 build successes, 4 test failures, and
11 compilation failures. This is a historical system-level comparison, not a
controlled knowledge-only ablation.

`../run/` preserves all 20 original v4 outcomes. Two original deliveries were
invalid: `open-pdf-sign` violated the repair protocol and
`pitest-mutation-testing-elements-plugin` made no source changes. Each received
one fresh replacement attempt. Both replacements made valid source edits and
failed compilation. The selected 20-case report uses those replacements
regardless of outcome; it does not select the best of two attempts.

`selected-20-progress.json` is the merged progress record, and
`comparison-summary.json` gives the outcome, original status, selected status,
source hash, and build counts for every task. `retests/<commit>/` holds the two
replacement results, source patches, migration context, knowledge-call audit,
repair-round audit, and compressed model/validation traces. The historical
Byam outcomes are in `../byam-rq1-p8.csv`. Source hashes inside the comparison
record identify original private bytes; `SHA256SUMS.json` at the release root
identifies the path-sanitized public files.

`supplementary-open-pdf-sign-rerun.json` documents a later, outcome-selected
single-task rerun. It was protocol-invalid and is **excluded** from the fixed
20-case paper table. `python syncbots.py report` recomputes and checks the
selected outcomes against individual archived results and the Byam CSV.
