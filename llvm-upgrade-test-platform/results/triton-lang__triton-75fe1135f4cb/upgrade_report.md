# LLVM Upgrade Report
**Date:** 2026-03-22 09:43 UTC
**Target LLVM:**  (e12cbd8339b8)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| triton-lang/triton | build_fail | FAIL | N/A | 0 |

**Overall: 0/1 repos upgraded successfully.**

## Modified Files: triton-lang/triton

- `cmake/llvm-hash.txt`
- `lib/Conversion/TritonGPUToLLVM/ConvertLayoutOpToLLVM.cpp`
- `lib/Conversion/TritonGPUToLLVM/Utility.cpp`
- `lib/Dialect/Triton/Transforms/LoopAwareCSE.cpp`
- `third_party/nvidia/lib/TritonNVIDIAGPUToLLVM/MemoryOpToLLVM.cpp`
- `third_party/nvidia/lib/TritonNVIDIAGPUToLLVM/TargetInfo.cpp`

*6 file(s) changed*

## Key Breaking Changes Detected

- **[llvm]** APFloat and APInt now require LLVM_ABI annotations for ABI stability
- **[llvm]** APFixedPoint API now requires LLVM_ABI annotations
- **[llvm]** APSInt constructor signature changed to require FixedPointSemantics parameter
- **[llvm]** IEEEFloat arithmetic operations removed from public API
- **[llvm]** IEEEFloat conversion methods now require LLVM_ABI
- **[llvm]** APInt constructors now require LLVM_ABI annotations
- **[llvm]** APInt arithmetic operations now require LLVM_ABI
- **[llvm]** APInt bit manipulation methods now require LLVM_ABI
- **[llvm]** APInt slow-case helper methods now require LLVM_ABI
- **[llvm]** APInt static helper methods now require LLVM_ABI
- **[llvm]** APInt utility functions now require LLVM_ABI
- **[llvm]** APInt comparison methods now require LLVM_ABI
- **[llvm]** APInt abds/abdu functions return type changed from const to non-const
- **[llvm]** APInt saturation arithmetic methods now require LLVM_ABI
- **[llvm]** APInt concatSlowCase method removed
- **[llvm]** APSInt constructor now requires LLVM_ABI
- **[llvm]** APSInt Profile method now requires LLVM_ABI
- **[llvm]** DeltaAlgorithm and DAGDeltaAlgorithm classes now require LLVM_ABI
- **[llvm]** DeltaTree constructors and methods now require LLVM_ABI
- **[llvm]** DenseMap now has keys() and values() methods
- **[llvm]** DynamicAPInt now requires LLVM_ABI
- **[llvm]** FloatingPointMode functions removed or changed
- **[llvm]** FoldingSetBase now requires LLVM_ABI and has move constructor
- **[llvm]** FoldingSetNodeID methods now require LLVM_ABI
- **[llvm]** ImmutableSet bitfield types changed to LLVM_PREFERRED_TYPE
- **[llvm]** IntEqClasses methods now require LLVM_ABI
- **[llvm]** IntervalMap methods now require LLVM_ABI
- **[llvm]** RewriteBuffer methods now require LLVM_ABI
- **[llvm]** RewriteRope methods now require LLVM_ABI
- **[llvm]** SlowDynamicAPInt now requires LLVM_ABI
- **[llvm]** SmallPtrSetImplBase now requires LLVM_ABI
- **[llvm]** SmallVector now has DenseMapInfo specialization
- **[llvm]** SmallVector grow functions now require LLVM_ABI
- **[llvm]** Statistic functions now require LLVM_ABI
- **[llvm]** StringExtras functions now require LLVM_ABI
- **[llvm]** StringMap methods now require LLVM_ABI
- **[llvm]** StringRef methods now require LLVM_ABI
- **[llvm]** TrieRawHashMap methods now require LLVM_ABI
- **[llvm]** Twine methods now require LLVM_ABI
- **[llvm]** bit.h now includes __managarm__ in platform checks
- **[llvm]** DataLayout StructLayout changed from public to private TrailingObjects
- **[llvm]** DebugInfo processVariable signature changed
- **[llvm]** GCStrategy now declares CollectorMetadataAnalysis as friend
- **[llvm]** IRBuilder removed TBAATag parameters from memory intrinsic methods
- **[llvm]** IntrinsicInst MemSetPatternIntrinsic renamed to MemSetPatternInst
- **[llvm]** Intrinsics.td reordered objc intrinsic definitions
- **[llvm]** IntrinsicsNVVM.td significantly refactored intrinsic definitions
- **[llvm]** Metadata bitfield types changed to LLVM_PREFERRED_TYPE
- **[llvm]** ModuleSummaryIndex now includes MemProfCommon header
- **[llvm]** PassManagerImpl changed AnalysisResults insertion to try_emplace
- **[llvm]** PatternMatch match methods now const
- **[llvm]** Use destructor removed
- **[llvm]** User bitfield types changed to LLVM_PREFERRED_TYPE
- **[llvm]** Value.def reordered constant definitions
- **[llvm]** Value added hasUseList method and changed use_empty behavior
- **[llvm]** Support headers now require LLVM_ABI annotations
- **[mlir]** LLVMCommon Pattern getStridedElementPtr signature changed

*Full analysis: see `analysis.md`*