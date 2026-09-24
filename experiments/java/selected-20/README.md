# Selected Java transfer outcomes

The paper's fixed 20-task BUMP cohort compares SyncBots with the historical
Byam o3-mini/P8 results. The two rows in the Java comparison table are
cumulative: a passing test also counts as a build pass. Build pass means final
compilation succeeds, regardless of repair-protocol validity.

| Method | Build passes | Test passes |
| --- | ---: | ---: |
| Historical Byam | 9/20 | 5/20 |
| SyncBots | 11/20 | 6/20 |

SyncBots has 6 test passes, 5 raw test failures, and 9 compilation failures.
One of the test-failing deliveries violates the repair protocol; its final
compilation still succeeds, so it counts toward the paper's build-pass metric.
If protocol validity is required, SyncBots has 10/20 valid build passes.
The historical Byam strata contain 5 build successes, 4 test failures, and
11 compilation failures. This is a historical system-level comparison, not a
controlled knowledge-only ablation.

`../run/` preserves all 20 original v4 outcomes. Two original deliveries were
invalid: `open-pdf-sign` violated the repair protocol and
`pitest-mutation-testing-elements-plugin` made no source changes. Each received
one fresh replacement attempt, both of which made valid source edits but failed
compilation. A subsequent user-requested rerun of `open-pdf-sign` compiled
successfully, failed tests, and reintroduced an upstream-owned type into
downstream source. Its selected outcome is therefore `protocol_violation` with
raw validation status `test_failure`. The previous selection and all attempts
remain archived; the current paper table uses this latest outcome.

`selected-20-progress.json` is the merged progress record, and
`comparison-summary.json` gives the outcome, original status, selected status,
source hash, and build counts for every task. `retests/<commit>/` holds the two
replacement results, source patches, migration context, knowledge-call audit,
repair-round audit, and compressed model/validation traces. The later
`open-pdf-sign` attempt is in `additional-retry/<commit>/`, and the previous
selected 20-case report is in `previous-selection/`. The historical
Byam outcomes are in `../byam-rq1-p8.csv`. Source hashes inside the comparison
record identify original private bytes; `SHA256SUMS.json` at the release root
identifies the path-sanitized public files.

`python syncbots.py report` recomputes and checks the selected outcomes against
individual archived results and the Byam CSV, reporting raw build success and
protocol-valid build success separately.
