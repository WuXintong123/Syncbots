## Task

Repair the downstream repository so it builds and passes its tests with the
specified LLVM revision.

- Repository: `llvm/torch-mlir`
- Working directory: `external/repos/torch-mlir`
- LLVM dependency: `submodule` at `externals/llvm-project`
- Previous LLVM revision: `585523750e2bbe374d1cb3bf4ff9d53de29b9593`
- Target LLVM revision: `f9031f00f2c90bc0af274b45ec3e169b5250a688`

The harness has already checked out the downstream parent and set the dependency
anchor to the target. Do not modify that anchor or perform another upgrade setup.

## Validation contract

Use the inherited environment and these complete scoring commands as written.
Do not change the compiler, dependency installation, build directory, test
selection, exclusions, or scoring commands.

Build/setup commands, in order:

```bash
sed -i '/TorchMLIRPythonModules/d' test/CMakeLists.txt
sed -i 's/set(STABLEHLO_ENABLE_BINDINGS_PYTHON ON)/set(STABLEHLO_ENABLE_BINDINGS_PYTHON OFF)/' CMakeLists.txt
cmake -G Ninja -B build -S externals/llvm-project/llvm -DCMAKE_BUILD_TYPE=Release -DLLVM_ENABLE_PROJECTS=mlir -DLLVM_EXTERNAL_PROJECTS='torch-mlir' -DLLVM_EXTERNAL_TORCH_MLIR_SOURCE_DIR=external/repos/torch-mlir -DLLVM_ENABLE_ASSERTIONS=ON -DLLVM_TARGETS_TO_BUILD=host -DMLIR_ENABLE_BINDINGS_PYTHON=OFF -DTORCH_MLIR_ENABLE_PYTORCH_EXTENSIONS=OFF
cmake --build build
```

Complete test commands:

```bash
build/bin/llvm-lit -sv build/tools/torch-mlir/test --filter-out 'python/'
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
