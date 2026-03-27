# LLVM Upgrade Report
**Date:** 2026-03-18 20:02 UTC
**Target LLVM:**  (bb1f220d534b)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/torch-mlir | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: llvm/torch-mlir

- `CMakeLists.txt`
- `externals/llvm-project`
- `test/CMakeLists.txt`

*3 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** AMDGPU dialect adds new TDM type APIs to C interface
- **[mlir]** Complex dialect C API added with type creation functions
- **[mlir]** DataFlow analysis replaces make_scope_exit with CTAD scope_exit
- **[mlir]** LivenessAnalysis removes unused argumentNotOperand variable
- **[cmake]** FindGRPC preserves PACKAGE_VERSION to avoid c-ares conflicts
- **[llvm]** New ABI Types system with TypeKind enum and Type base class
- **[cmake]** CMake compile flags refactored with separate C and CXX handling
- **[cmake]** Config.guess adds support for e2k architecture

*Full analysis: see `analysis.md`*