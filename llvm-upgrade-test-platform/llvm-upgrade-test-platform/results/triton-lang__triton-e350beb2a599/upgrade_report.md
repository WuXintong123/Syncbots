# LLVM Upgrade Report
**Date:** 2026-03-22 11:02 UTC
**Target LLVM:**  (2619c2ed584c)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| triton-lang/triton | build_fail | FAIL | N/A | 0 |

**Overall: 0/1 repos upgraded successfully.**

## Modified Files: triton-lang/triton

- `bin/triton-llvm-opt.cpp`
- `cmake/llvm-hash.txt`
- `lib/Dialect/Triton/Transforms/ReorderBroadcast.cpp`
- `llvm-project/`

*4 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** MLIR pattern rewrite API split into match and rewrite methods
- **[mlir]** ConversionPattern rewrite API split into match and rewrite methods
- **[mlir]** NVGPU dialect split ops and types into separate TableGen files
- **[mlir]** NVGPU dialect header includes updated for split files
- **[mlir]** TOSA zero-point API changed from attributes to computed values
- **[mlir]** TOSA ConvOp zero-point API changed from attributes to computed values
- **[mlir]** TOSA ConstShapeOp helper function renamed
- **[mlir]** TOSA quantization multiplier/shift computation now returns bool
- **[mlir]** TOSA CastOp documentation updated for FP16/BF16 conversions
- **[mlir]** Affine MemRefRegion compute API extended with projection options
- **[mlir]** Affine getConstantBoundOnDimSize API changed return type and parameters
- **[mlir]** Affine getConstantBounds API changed return type and parameters
- **[mlir]** LLVM IR Analysis preserve/abandon API removed
- **[llvm]** Module TargetTriple changed from string to Triple type
- **[llvm]** CachedFileStream destructor now requires commit() call
- **[mlir]** LLVMIR call op now supports arg_attrs and res_attrs
- **[mlir]** GPU kernel outlining pass signature changed
- **[mlir]** Mesh ShardingInterface OpBuilder signature changed
- **[mlir]** TOSA Pad op signature changed
- **[mlir]** IR OpAsmSupport header created with alias result types
- **[llvm]** APFloat DoubleAPFloat destructor now inline
- **[mlir]** Conversion LLVMCommon Pattern API refactored with split match/rewrite
- **[mlir]** Transforms DialectConversion ConversionPattern API refactored

*Full analysis: see `analysis.md`*