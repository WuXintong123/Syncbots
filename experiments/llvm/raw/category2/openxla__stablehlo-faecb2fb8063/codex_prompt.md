## Task

Repair the downstream repository so it builds and passes its tests with the
specified LLVM revision.

- Repository: `openxla/stablehlo`
- Working directory: `external/repos/stablehlo`
- LLVM dependency: `hash_file` at `build_tools/llvm_version.txt`
- Previous LLVM revision: `1053047a4be7d1fece3adaf5e7597f838058c947`
- Target LLVM revision: `e30aa40aa677ea967db9d2d20e43b64902070e56`

The harness has already checked out the downstream parent and set the dependency
anchor to the target. Do not modify that anchor or perform another upgrade setup.

## Validation contract

Use the inherited environment and these complete scoring commands as written.
Do not change the compiler, dependency installation, build directory, test
selection, exclusions, or scoring commands.

Build/setup commands, in order:

```bash
hash="$(cat ./build_tools/llvm_version.txt)" && cd llvm-project && git fetch origin "$hash" && git checkout "$hash"
MLIR_ENABLE_BINDINGS_PYTHON=OFF build_tools/build_mlir.sh external/repos/stablehlo/llvm-project/ external/repos/stablehlo/llvm-build
cmake -GNinja -B build -DCMAKE_BUILD_TYPE=Release -DLLVM_ENABLE_ASSERTIONS=ON -DSTABLEHLO_ENABLE_BINDINGS_PYTHON=OFF -DMLIR_DIR=external/repos/stablehlo/llvm-build/lib/cmake/mlir
cmake --build build
```

Complete test commands:

```bash
external/repos/stablehlo/llvm-build/bin/llvm-lit -sv external/repos/stablehlo/build/stablehlo/tests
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
