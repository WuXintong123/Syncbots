## Task

Repair the downstream repository so it builds and passes its tests with the
specified LLVM revision.

- Repository: `{repo_name}`
- Working directory: `{repo_path}`
- LLVM dependency: `{llvm_dep_type}` at `{llvm_dep_path}`
- Previous LLVM revision: `{llvm_before}`
- Target LLVM revision: `{llvm_after}`

The harness has already checked out the downstream parent and set the dependency
anchor to the target. Do not modify that anchor or perform another upgrade setup.

## Validation contract

Use the inherited environment and these complete scoring commands as written.
Do not change the compiler, dependency installation, build directory, test
selection, exclusions, or scoring commands.

Build/setup commands, in order:

```bash
{build_commands}
```

Complete test commands:

```bash
{test_commands}
```

Compiler and test diagnostics are available during this session. The harness
enforces at most {max_builds} complete builds and {max_validations} complete
validations shared between builds and tests, plus its repeated-failure stop rule.
This is a single session. Afterwards the harness performs one independent complete
build and, if it succeeds, one complete test for scoring, without returning that
feedback to you or starting another session.

## Boundaries

Modify only necessary downstream source, build, or test files. Do not modify
vendored LLVM, generated files, or unrelated third-party code. Do not skip tests,
weaken assertions, change input semantics or reduce coverage merely to pass tests.

No migration knowledge or expert upgrade procedure is supplied. Do not read
upgrade Skills, repair playbooks, benchmark datasets, expected patches, previous
evaluation artifacts, migration cards or the knowledge database. Do not inspect
upstream Git history or generate an API diff. Repository inspection, exact target
source inspection, and normal compiler/test feedback remain available.
