# LLVM Upgrade Report
**Date:** 2026-03-18 18:30 UTC
**Target LLVM:**  (c2ddaaa4255c)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/circt | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: llvm/circt

- `CMakeLists.txt`
- `lib/Dialect/FIRRTL/Transforms/ResolvePaths.cpp`
- `llvm`

*3 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** Added new C API function for inferring contraction dimensions from affine maps
- **[mlir]** Removed template specialization for lattice meet method in sparse analysis
- **[mlir]** Replaced std::transform with llvm::transform in constraint analysis
- **[llvm]** Added LLVM_ABI annotation to APFloat getExactInverse method
- **[llvm]** Removed memory header include from ArrayRef
- **[llvm]** Removed utility header include from BitmaskEnum
- **[llvm]** Removed type_traits header include from ConcurrentHashtable
- **[cmake]** Added support for ALIAS targets in export_executable_symbols
- **[cmake]** Added default_gtest target support in add_unittest

*Full analysis: see `analysis.md`*