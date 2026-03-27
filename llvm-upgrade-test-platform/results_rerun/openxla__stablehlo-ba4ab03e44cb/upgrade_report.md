# LLVM Upgrade Report
**Date:** 2026-03-26 07:28 UTC
**Target LLVM:**  (2b8bff6f66fd)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| openxla/stablehlo | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: openxla/stablehlo

- `build_tools/llvm_version.txt`
- `stablehlo/tests/transforms/stablehlo_convert_to_signless.mlir`

*2 file(s) changed*

## Key Breaking Changes Detected

- **[llvm]** APFloat and APInt constructors and methods marked with LLVM_ABI
- **[llvm]** APInt arithmetic operations marked with LLVM_ABI
- **[llvm]** StringRef utility functions marked with LLVM_ABI
- **[llvm]** CommandLine parser functions marked with LLVM_ABI
- **[llvm]** BinaryStream reader/writer functions marked with LLVM_ABI
- **[llvm]** FoldingSet operations marked with LLVM_ABI
- **[llvm]** SmallVector and SmallPtrSet marked with LLVM_ABI
- **[llvm]** Statistic registration functions marked with LLVM_ABI
- **[llvm]** Compression functions marked with LLVM_ABI
- **[llvm]** APFixedPoint conversion methods now require FixedPointSemantics parameter
- **[llvm]** APFloat friend functions marked with LLVM_ABI_FRIEND
- **[llvm]** Value.def constant ordering changed
- **[llvm]** DataLayout StructLayout changed from public to private TrailingObjects
- **[llvm]** IRBuilder memory operation TBAA parameters removed
- **[llvm]** Intrinsics.td objc claim autorelease intrinsics reordered
- **[llvm]** User class bit fields marked with LLVM_PREFERRED_TYPE
- **[llvm]** Metadata bit fields marked with LLVM_PREFERRED_TYPE
- **[llvm]** ModuleSummaryIndex bit fields marked with LLVM_PREFERRED_TYPE
- **[llvm]** ImmutableSet bit fields marked with LLVM_PREFERRED_TYPE
- **[llvm]** Support headers marked with LLVM_ABI for AArch64, ARM, CSKY attributes
- **[llvm]** ARMWinEH SavedRegisterMask marked with LLVM_ABI
- **[llvm]** Allocator printBumpPtrAllocatorStats marked with LLVM_ABI
- **[llvm]** BalancedPartitioning marked with LLVM_ABI
- **[llvm]** Base64 decoding marked with LLVM_ABI
- **[llvm]** BinaryStreamError marked with LLVM_ABI
- **[llvm]** BlockFrequency printRelativeBlockFreq marked with LLVM_ABI
- **[llvm]** BranchProbability constructor and methods marked with LLVM_ABI
- **[llvm]** BuryPointer marked with LLVM_ABI
- **[llvm]** COM initialization marked with LLVM_ABI
- **[llvm]** CRC functions marked with LLVM_ABI
- **[llvm]** CachePruning functions marked with LLVM_ABI
- **[llvm]** Caching localCache marked with LLVM_ABI
- **[llvm]** Chrono format functions marked with LLVM_ABI
- **[llvm]** Chrono unit specializations marked with LLVM_ABI
- **[llvm]** CommandLine classes and functions marked with LLVM_ABI and LLVM_TEMPLATE_ABI
- **[mlir]** getBackwardSlice now returns LogicalResult instead of void
- **[mlir]** getStridedElementPtr signature changed to include ConversionPatternRewriter
- **[mlir]** foldToMemrefToTensorPair renamed to foldToBufferToTensorPair
- **[mlir]** Polynomial dialect removed from CMakeLists
- **[mlir]** Func pass declaration macro changed
- **[mlir]** LLVM legalize for export pass macro changed
- **[mlir]** NVVM optimize for target pass moved to LLVM namespace
- **[mlir]** LLVM request C wrappers pass macro changed
- **[mlir]** ROCDL vector type definitions refactored
- **[mlir]** ROCDL scale and convert operations documentation updated
- **[mlir]** OpenACC privatization recipe attributes renamed
- **[mlir]** StaticValueUtils isZeroIndex renamed to isZeroInteger
- **[mlir]** Vector getDpsInitsMutable changed from getSourceMutable to getBaseMutable
- **[mlir]** X86Vector intrinsic operands method signature changed
- **[mlir]** XeGPU lane layout and data types changed to int32_t

*Full analysis: see `analysis.md`*