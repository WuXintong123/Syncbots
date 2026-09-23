$upgrade-llvm-dependencies

Use the installed `upgrade-llvm-dependencies` Skill for its LLVM/MLIR repository discovery and
downstream compatibility-repair guidance.

## Upgrade task

- Downstream repository: `openxla/stablehlo`
- Working tree: `external/repos/stablehlo`
- LLVM dependency: `hash_file` at `build_tools/llvm_version.txt`
- LLVM interval: `0078cf79adc2f24a168bc774cba1f39dda5e3752` to `c60f24dca96dad44afc60df3fcb80997737b6306`
- Evaluation category: `knowledge_no_compile_driver`

## Supplied LLVM migration knowledge

A required read-only MCP server `llvm_migration_knowledge` is configured for this session. Call its `get_migration_context` tool before making edits. Make an additional focused call after each independent compiler/linker/test failure, passing the diagnostic, failing file, and symbols as arguments.

It contains repository-matched migration cards retrieved from the interval-wide LLVM knowledge base. Treat cards as hypotheses, comparing their proposed repair to downstream uses and the current diagnostic. Do not make broad or speculative edits based on a title, shared generic symbol, or card count. Delivery priority 0 means a downstream contract-token match, 1 means a downstream symbol match, and 2 is an unverified exploratory lead. These are relevance signals, not proof of target API correctness. At most two unverified cards are supplied per call; when space permits, one slot is reserved for them even if higher-priority cards fill the limit. Do not validate every returned card. Unverified cards may guide a focused inspection or candidate repair, but check the intended change with local contracts, diagnostics or a focused probe; a card alone is not proof. The knowledge base is supplementary and may be incomplete or inapplicable. No matching card does not imply that no repair is needed. Diagnose and repair using the downstream repository, exact target source and generated headers, and compiler/test output even when retrieval returns nothing. Target-version contracts and reproducible diagnostics take precedence over cards. Fix the first independent failure with the smallest change set, then rebuild/test before addressing another failure. Avoid editing LLVM submodules or unrelated components unless the diagnostic proves it is required. Do not inspect LLVM Git history, generate an API diff, or search for the source dataset or full knowledge database.

Search the downstream repository for affected uses and make the smallest semantic
compatibility edits. When migration cards are supplied, confirm each proposed
change against an actual downstream use rather than applying every retrieved card.

## No compilation driver

- Do not run CMake, Ninja, Make, build scripts, tests, or LLVM dependency setup during this Codex session.
- Finish after the compatibility edits. The harness will run a separate one-shot final validation that will not be returned to Codex.

## Test-platform mode (overrides the Skill's normal end-to-end procedure)

- The harness has already checked out the downstream parent and moved the LLVM
  anchor to the exact target revision. Treat that anchor-only change as expected.
- Do not update, revert, stage, or otherwise modify `build_tools/llvm_version.txt`.
- Do not run the Skill preflight script. The harness has already resolved the
  anchor, target, validation commands, and output location.
- This is the only Codex session. Do not ask the harness for another turn or
  expect external failure feedback.
- Modify only downstream source, build, or test files required for compatibility.
  Never edit vendored LLVM, generated files, or unrelated third-party code.
- After this session, the harness independently validates the resulting
  checkout for scoring. Those validation results are not returned to Codex.
