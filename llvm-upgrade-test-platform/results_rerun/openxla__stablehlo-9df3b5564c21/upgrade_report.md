# LLVM Upgrade Report
**Date:** 2026-03-26 07:19 UTC
**Target LLVM:**  (7a3356951053)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| openxla/stablehlo | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: openxla/stablehlo

- `build_tools/llvm_version.txt`
- `stablehlo/conversions/linalg/transforms/LegalizeToLinalgUtils.cpp`
- `stablehlo/conversions/linalg/transforms/MapStablehloToScalarOp.h`
- `stablehlo/dialect/StablehloOps.cpp`

*4 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** std::nullopt replaced with {} in ArrayRef/TypeRange/ValueRange/RegionRange default arguments
- **[mlir]** Affine min/max operations now support optional composeAffineMin parameter
- **[mlir]** AMDGPU pattern population functions now accept PatternBenefit parameter
- **[mlir]** Bufferization API changed from BaseMemRefType to BufferLikeType
- **[mlir]** Bufferization type interface verification now uses BufferLikeType
- **[mlir]** Control flow branch weights now use DenseI32ArrayAttr instead of operand ranges
- **[mlir]** EmitC dialect replaced traits with interfaces
- **[mlir]** LLVM function call utilities now require SymbolTableCollection parameter
- **[mlir]** Assert to LLVM conversion pattern signature changed
- **[mlir]** Print call helper now requires SymbolTableCollection parameter
- **[mlir]** Linalg utils padding parameter renamed from pad to padding
- **[mlir]** PDL op builder default argument changed from std::nullopt to {}
- **[mlir]** Vector dialect deprecated getRes() in favor of getResult()
- **[mlir]** XeGPU layout propagation analysis renamed from subgroup map propagation
- **[mlir]** Block creation now uses {} instead of std::nullopt for default arguments
- **[mlir]** BuiltinAttributes default argument changed from std::nullopt to {}
- **[mlir]** MemRefType getStridesAndOffset now const
- **[mlir]** UnrankedMemRefType getShape now returns empty ArrayRef instead of std::nullopt
- **[mlir]** PatternMatch mergeBlocks now accepts ValueRange for argument values
- **[mlir]** RegionRange default argument changed from std::nullopt to {}
- **[mlir]** TypeRange default argument changed from std::nullopt to {}
- **[mlir]** ValueRange default argument changed from std::nullopt to {}
- **[mlir]** ValueBoundsOpInterface Variable constructor and comparison methods changed
- **[mlir]** FrozenRewritePatternSet default arguments changed from std::nullopt to {}
- **[mlir]** PDLL TupleType default argument changed from std::nullopt to {}
- **[mlir]** DialectConversion replaceUsesOfBlockArgument now accepts ValueRange
- **[mlir]** Transforms passes default arguments changed from std::nullopt to {}
- **[llvm]** IntrinsicInst accessor methods no longer use const_cast
- **[llvm]** IntrinsicInst getNameValue and getTargetValue now use stripPointerCasts and cast
- **[llvm]** IntrinsicInst getMCDCCondBitmapAddr now uses cast
- **[llvm]** RuntimeLibcalls now requires CodeGen.h and accepts FloatABI/EABI parameters
- **[mlir]** Mesh simplifications now use cast<ShapedType> for type safety
- **[mlir]** Linalg interfaces now reorder indexing map access in generated code
- **[cmake]** ASAN Windows linking changed to use dynamic runtime for all configurations
- **[cmake]** MLIR Python extension nanobind target detection simplified

*Full analysis: see `analysis.md`*