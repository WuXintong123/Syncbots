${skill_name}

Use the installed `{skill_name}` Skill for its LLVM/MLIR repository discovery and
downstream compatibility-repair guidance.

## Upgrade task

- Downstream repository: `{repo_name}`
- Working tree: `{repo_path}`
- LLVM dependency: `{llvm_dep_type}` at `{llvm_dep_path}`
- LLVM interval: `{llvm_before}` to `{llvm_after}`
- Evaluation category: `{category_label}`

{source_block}

Search the downstream repository for affected uses and make the smallest semantic
compatibility edits. When migration cards are supplied, confirm each proposed
change against an actual downstream use rather than applying every retrieved card.

{driver_block}

## Test-platform mode (overrides the Skill's normal end-to-end procedure)

- The harness has already checked out the downstream parent and moved the LLVM
  anchor to the exact target revision. Treat that anchor-only change as expected.
- Do not update, revert, stage, or otherwise modify `{llvm_dep_path}`.
- Do not run the Skill preflight script. The harness has already resolved the
  anchor, target, validation commands, and output location.
- This is the only Codex session. Do not ask the harness for another turn or
  expect external failure feedback.
- Modify only downstream source, build, or test files required for compatibility.
  Never edit vendored LLVM, generated files, or unrelated third-party code.
- After this session, the harness independently validates the resulting
  checkout for scoring. Those validation results are not returned to Codex.
