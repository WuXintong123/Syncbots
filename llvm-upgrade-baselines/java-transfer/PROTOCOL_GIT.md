# Upstream-Git Java protocol (paper release)

The current paper protocol is v4: fixed 20-task cohort, upstream-only Git card
construction, diagnostic relevance and release endpoint checks, real MCP calls
with zero-card results allowed, two source-edit opportunities around one
intermediate feedback build, then independent final scoring.

The upstream construction interface takes only the dependency coordinate,
old/new versions, upstream repository, and version refs. It extracts public
Java contracts and production Maven shading/relocation changes, then reuses the
shared compatibility ledger, episode grouping, and migration-card index.
The provenance audit checks Git blobs, commit intervals, ledger/card alignment,
and absence of downstream task identifiers or baseline outcome labels in cards.

The fixed cohort, version specifications, source archives, original audits,
index hashes, and v4 outcomes are under `experiments/java/` at the release root.
Historical task metadata is host-only. Initial failing source and diagnostics
are repair inputs; reference repairs and baseline outcomes are not.

The final result counts 6/20 test passes and 10/20 valid build passes, compared
with Byam's historical 5/20 and 9/20. The six successes cover four upstream
libraries and five version pairs. A protocol violation and a no-source-edit
case are invalid, not build successes. This comparison does not isolate cards
from differences in agent, feedback, environment, or execution time.

See [README.md](README.md) for fresh-machine preparation and execution. Earlier
artifact-only, failure-only, v1/v2/v3, and iterative-three-build experiments are
superseded for paper reporting and must not be pooled into these results.
