# LLVM Upgrade Report
**Date:** 2026-03-26 07:54 UTC
**Target LLVM:**  (c60f24dca96d)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| openxla/stablehlo | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: openxla/stablehlo

- `build_tools/llvm_version.txt`
- `stablehlo/conversions/linalg/transforms/TypeConversion.cpp`
- `stablehlo/dialect/VhloAttrs.td`
- `stablehlo/dialect/VhloTypes.cpp`
- `stablehlo/transforms/conversions/TypeConversion.cpp`

*5 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** OneToNTypeConversion header removed and merged into DialectConversion
- **[mlir]** MemRefToLLVM AllocLikeConversion header removed and helpers moved to implementation
- **[mlir]** LLVM FunctionCallUtils functions now require OpBuilder parameter
- **[mlir]** Intrinsics getAttributes signature changed to include FunctionType parameter
- **[mlir]** AArch64 intrinsic class names changed from SME2 to SVE2 for vector operations
- **[mlir]** DataFlow analysis framework renamed ProgramPoint to LatticeAnchor
- **[mlir]** DialectConversion removed argumentMaterializations API and added allowPatternRollback flag
- **[mlir]** LLVM intrinsic round operations extended to support vector types
- **[mlir]** Vector utils readShape parameter renamed to inputVectorSizes
- **[mlir]** XeGPU dpas operation type constraints changed
- **[mlir]** SMT dialect smt.declare operation renamed to smt.declare_fun
- **[mlir]** IR builder tryFold method signature changed to include materializedConstants parameter
- **[llvm]** CachedFileStream virtual destructor changed to call commit method
- **[llvm]** ELFAttributes header removed StringRef Name member
- **[llvm]** ErrorOr compareThisIfSameType parameters changed to unnamed
- **[llvm]** UnicodeCharRanges contains method implementation changed
- **[llvm]** AMDGPU intrinsic class signatures changed for preload register operations

*Full analysis: see `analysis.md`*