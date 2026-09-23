$upgrade-llvm-dependencies

Use the installed `upgrade-llvm-dependencies` Skill for its LLVM/MLIR repository discovery and
downstream compatibility-repair guidance.

## Upgrade task

- Downstream repository: `llvm/torch-mlir`
- Working tree: `external/repos/torch-mlir`
- LLVM dependency: `submodule` at `externals/llvm-project`
- LLVM interval: `6c64c8a6f3f77c30745c751d4163ff6bf2fc323b` to `813f7c3820d00349fe23bfc6ba26159764541540`
- Evaluation category: `knowledge_compile_driver`

## Supplied LLVM migration knowledge

A required read-only MCP server `llvm_migration_knowledge` is configured for this session. Call its `get_migration_context` tool before making edits. Make an additional focused call after each independent compiler/linker/test failure, passing the diagnostic, failing file, and symbols as arguments.

It contains repository-matched migration cards retrieved from the interval-wide LLVM knowledge base. Treat cards as hypotheses, comparing their proposed repair to downstream uses and the current diagnostic. Do not make broad or speculative edits based on a title, shared generic symbol, or card count. Delivery priority 0 means a downstream contract-token match, 1 means a downstream symbol match, and 2 is an unverified exploratory lead. These are relevance signals, not proof of target API correctness. At most two unverified cards are supplied per call; when space permits, one slot is reserved for them even if higher-priority cards fill the limit. Do not validate every returned card. Unverified cards may guide a focused inspection or candidate repair, but check the intended change with local contracts, diagnostics or a focused probe; a card alone is not proof. The knowledge base is supplementary and may be incomplete or inapplicable. No matching card does not imply that no repair is needed. Diagnose and repair using the downstream repository, exact target source and generated headers, and compiler/test output even when retrieval returns nothing. Target-version contracts and reproducible diagnostics take precedence over cards. Fix the first independent failure with the smallest change set, then rebuild/test before addressing another failure. Avoid editing LLVM submodules or unrelated components unless the diagnostic proves it is required. Do not inspect LLVM Git history, generate an API diff, or search for the source dataset or full knowledge database.

Search the downstream repository for affected uses and make the smallest semantic
compatibility edits. When migration cards are supplied, confirm each proposed
change against an actual downstream use rather than applying every retrieved card.

## Compilation driver

Use the following harness-resolved commands from the working tree. These are also the final scoring commands and override Skill command discovery. Use the inherited environment. Do not select another build directory, compiler, LLVM installation, or a reduced test suite. An existing cache is not evidence that it matches the target. Run the configure/setup commands first, then build and test; after repairs use the same configured tree incrementally. Do not stop at compilation success: test diagnostics are repair inputs too.

Build/setup commands (in order):

```bash
sed -i '/TorchMLIRPythonModules/d' test/CMakeLists.txt
sed -i 's/set(STABLEHLO_ENABLE_BINDINGS_PYTHON ON)/set(STABLEHLO_ENABLE_BINDINGS_PYTHON OFF)/' CMakeLists.txt
cmake -G Ninja -B build -S externals/llvm-project/llvm -DCMAKE_BUILD_TYPE=Release -DLLVM_ENABLE_PROJECTS=mlir -DLLVM_EXTERNAL_PROJECTS='torch-mlir' -DLLVM_EXTERNAL_TORCH_MLIR_SOURCE_DIR=external/repos/torch-mlir -DLLVM_ENABLE_ASSERTIONS=ON -DLLVM_TARGETS_TO_BUILD=host -DMLIR_ENABLE_BINDINGS_PYTHON=OFF -DTORCH_MLIR_ENABLE_PYTORCH_EXTENSIONS=OFF
cmake --build build
```

Test commands (in order):

```bash
build/bin/llvm-lit -sv build/tools/torch-mlir/test --filter-out 'python/'
```

The harness controls the validation budget externally. Complete builds: at most 3; complete validations: at most 4.

## Test-platform mode (overrides the Skill's normal end-to-end procedure)

- The harness has already checked out the downstream parent and moved the LLVM
  anchor to the exact target revision. Treat that anchor-only change as expected.
- Do not update, revert, stage, or otherwise modify `externals/llvm-project`.
- Do not run the Skill preflight script. The harness has already resolved the
  anchor, target, validation commands, and output location.
- This is the only Codex session. Do not ask the harness for another turn or
  expect external failure feedback.
- Modify only downstream source, build, or test files required for compatibility.
  Never edit vendored LLVM, generated files, or unrelated third-party code.
- After this session, the harness independently validates the resulting
  checkout for scoring. Those validation results are not returned to Codex.

## Knowledge-guided repair gate (category3, policy 1-3-4-v1)

1. Diagnostic-driven retrieval: use the initial bounded KB result only as background, not as an edit list. After every independent compiler, linker, verifier, or test failure, call the supplied read-only MCP tool before repair. Use query, file, and symbols arguments (CLI: --query, --file, --symbols). The query must contain the exact diagnostic's relevant technical fragment, error category, target LLVM revision from this task, component path, and old/new signature types when known. Do not invent a new signature or include whole logs/test inputs. Group cascading diagnostics by root cause. If no returned card matches the exact symbol and failure contract, report 'no reliable card' and diagnose locally; never force a generic card onto the failure.

3. Target-contract gate: assess only the card-guided repair you intend to make, not every returned card. Prefer reading the target declaration in the actual LLVM/MLIR checkout or generated headers, not another installed version. If the full card cannot be verified, keep it as an exploratory lead rather than discarding it solely for missing evidence. Use implementations, downstream uses, reproducible diagnostics or a focused probe to test a minimal candidate repair. Check relevant types, overloads, construction and semantic preconditions. Search all downstream call sites and equivalent wrappers, excluding vendored/build files. In a brief visible progress message beginning KB_REPAIR_EVIDENCE, record the candidate card IDs, priority, use-as-lead/accept/reject decision, known evidence locations, unresolved assumptions, affected downstream locations, and planned focused validation. This record must precede the edit, not exist only in private reasoning. Reject cards contradicted by target evidence and continue with local diagnosis. Do not reproduce card bodies or test inputs.

4. Test-contract gate: do not make a first repair that changes both a test fixture and its CHECK expectations, or combines source, fixture and CHECK changes. Never alter input semantics, remove coverage, weaken assertions or skip failing tests merely to satisfy FileCheck. For verifier/invalid-type errors, fix the source/type contract first; changing CHECK cannot fix invalid IR. If target evidence proves the old fixture is illegal, emit TEST_CONTRACT_EVIDENCE before editing: failing file, target contract location, reason for invalidity, semantic equivalence and focused validation command. Validate the corrected fixture's IR before updating CHECK in a separate repair step. For a CHECK-only change, record why the target contract changes the expected output; a mismatch alone is not justification. Use focused tests between steps, then the unchanged complete scoring commands. These gates do not grant extra complete-build or validation attempts.
