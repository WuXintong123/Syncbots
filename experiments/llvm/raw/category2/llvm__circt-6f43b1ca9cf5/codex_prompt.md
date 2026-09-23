## Task

Repair the downstream repository so it builds and passes its tests with the
specified LLVM revision.

- Repository: `llvm/circt`
- Working directory: `external/repos/circt`
- LLVM dependency: `submodule` at `llvm`
- Previous LLVM revision: `fb8243f32c955690ebdfdd32eb9aaaf0c391b648`
- Target LLVM revision: `b7152ff7026a05282b6ae91ccf150ede0217b08a`

The harness has already checked out the downstream parent and set the dependency
anchor to the target. Do not modify that anchor or perform another upgrade setup.

## Validation contract

Use the inherited environment and these complete scoring commands as written.
Do not change the compiler, dependency installation, build directory, test
selection, exclusions, or scoring commands.

Build/setup commands, in order:

```bash
cmake -G Ninja llvm/llvm -B build -DCMAKE_BUILD_TYPE=RelWithDebInfo -DLLVM_ENABLE_ASSERTIONS=ON -DLLVM_TARGETS_TO_BUILD=host -DLLVM_ENABLE_PROJECTS=mlir -DLLVM_EXTERNAL_PROJECTS=circt -DLLVM_EXTERNAL_CIRCT_SOURCE_DIR=external/repos/circt -DLLVM_ENABLE_LLD=ON
ninja -C build
```

Complete test commands:

```bash
ninja -C build check-circt
```

Compiler and test diagnostics are available during this session. The harness
enforces at most 3 complete builds and 4 complete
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
