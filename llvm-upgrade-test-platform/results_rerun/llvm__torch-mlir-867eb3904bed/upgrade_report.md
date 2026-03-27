# LLVM Upgrade Report
**Date:** 2026-03-25 18:32 UTC
**Target LLVM:**  (e56384ff540e)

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

- **[llvm-ir]** Remove const_cast from IntrinsicInst accessor methods
- **[llvm-ir]** Update RuntimeLibcalls.def to use LIBCALL_NO_NAME instead of nullptr
- **[llvm-ir]** RuntimeLibcallsInfo constructor signature changed to include FloatABI and EABI parameters
- **[mlir-affine]** Add composeAffineMin parameter to affine min/max builder functions
- **[mlir-bufferization]** Replace BaseMemRefType with BufferLikeType in getBufferType return type
- **[mlir-controlflow]** Add branch_weights attribute to cf.cond_br operation
- **[mlir-emitc]** Replace EmitCTraits.h with EmitCInterfaces.h and interface-based side effect tracking
- **[mlir-llvm]** Add SymbolTableCollection parameter to LLVM function call utility functions
- **[mlir-vector]** Deprecate getRes() in favor of getResult() in vector ops
- **[mlir-core]** Replace std::nullopt with {} in ArrayRef/TypeRange/ValueRange/RegionRange default arguments
- **[mlir-core]** Update PatternMatch.h mergeBlocks signature to include ValueRange parameter
- **[mlir-transforms]** Change replaceUsesOfBlockArgument to accept ValueRange instead of single Value
- **[mlir-conversion]** Add SymbolTableCollection parameter to assert-to-LLVM conversion pattern
- **[mlir-amdgpu]** Add PatternBenefit parameter to AMDGPU pattern population functions
- **[mlir-valuebounds]** Add strongCompare and strongComparePos methods to ValueBoundsOpInterface
- **[cmake]** Add BINARY_DIR parameter to add_lit_testsuites CMake macro

*Full analysis: see `analysis.md`*