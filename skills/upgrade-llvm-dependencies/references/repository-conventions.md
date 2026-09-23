# Repository LLVM upgrade conventions

Derive the contract from the target repository; do not require an external
configuration project.

## Discovery order

- Anchor: LLVM entries in `.gitmodules`, project-owned revision files, the
  conventions below, then exact searches for `LLVM_COMMIT`, `LLVM_VERSION`,
  `llvm-hash`, `llvm_version`, and `llvm-project`.
- Upstream: submodule remotes, build scripts, CI checkout URLs, then project
  documentation. Preserve configured forks and release branches.
- Validation: configured build trees, presets and project scripts,
  documentation, then CI, Ninja, CTest, and lit metadata. Require at least one
  real build command and one real test command.

## Known projects

| Repository | Anchor | Validation outline |
|---|---|---|
| buddy-mlir | submodule `llvm`; preserve configured RuyiAI-Stack fork/branch | Build LLVM/MLIR and Buddy; run `check-buddy` |
| CIRCT | submodule `llvm` | LLVM external-project build; run CIRCT lit tests |
| IREE | submodule `third_party/llvm-project` | CMake/Ninja build and project tests |
| StableHLO | `build_tools/llvm_version.txt` | Build MLIR and StableHLO; run StableHLO tests |
| torch-mlir | submodule `externals/llvm-project` | LLVM external-project build; run configured tests |
| Triton | `cmake/llvm-hash.txt` | Use project LLVM tooling; run lit and C++ tests |

For submodules, distinguish the parent commit's gitlink from the checked-out
revision and require them to agree before upgrading. For revision files, change
only the owning field, preserve its format, and verify the commit upstream.
