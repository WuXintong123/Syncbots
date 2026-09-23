## Task

Repair the downstream repository so it builds and passes its tests with the
specified LLVM revision.

- Repository: `iree-org/iree`
- Working directory: `external/repos/iree`
- LLVM dependency: `submodule` at `third_party/llvm-project`
- Previous LLVM revision: `9c51ed38f1e25a5a9c3c766ed1b2b8198021b5dd`
- Target LLVM revision: `bb315b7e2953f02e1c8996b110752610e2187ce0`

The harness has already checked out the downstream parent and set the dependency
anchor to the target. Do not modify that anchor or perform another upgrade setup.

## Validation contract

Use the inherited environment and these complete scoring commands as written.
Do not change the compiler, dependency installation, build directory, test
selection, exclusions, or scoring commands.

Build/setup commands, in order:

```bash
cmake -G Ninja -B build -S . -DCMAKE_BUILD_TYPE=RelWithDebInfo -DIREE_ENABLE_ASSERTIONS=ON -DIREE_ENABLE_SPLIT_DWARF=ON -DIREE_ENABLE_THIN_ARCHIVES=ON -DCMAKE_C_COMPILER=clang -DCMAKE_CXX_COMPILER=clang++ -DIREE_ENABLE_LLD=ON
cmake --build build
cmake --build build --target iree-test-deps
```

Complete test commands:

```bash
./build_tools/cmake/ctest_all.sh build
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
