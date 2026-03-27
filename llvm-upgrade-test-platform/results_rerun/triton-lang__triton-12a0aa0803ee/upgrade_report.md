# LLVM Upgrade Report
**Date:** 2026-03-26 10:13 UTC
**Target LLVM:**  (0a83e96f6616)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| triton-lang/triton | build_fail | FAIL | N/A | 0 |

**Overall: 0/1 repos upgraded successfully.**

## Modified Files: triton-lang/triton

- `cmake/llvm-hash.txt`

*1 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** CopyOpInterface removed from MLIR
- **[mlir]** CMake macro rename for dialect tablegen targets
- **[mlir]** CMake macro rename for generic tablegen targets
- **[mlir]** XeGPU LayoutAttr renamed to DistributeLayoutAttr
- **[mlir]** XeGPU layout query methods return SmallVector instead of optional
- **[mlir]** XeGPU layout predicate methods renamed
- **[mlir]** XeGPU utility function renames
- **[mlir]** GPU dialect GpuOpsToROCDLOps pass interface refactored
- **[mlir]** Linalg pattern function renames
- **[mlir]** Math dialect expansion patterns consolidated
- **[mlir]** Vector dialect alignment attribute constraint changed
- **[mlir]** Vector load/store index operand name changed
- **[mlir]** SPIRV memory ops alignment attribute constraint changed
- **[mlir]** NVVM intrinsic ID and args API refactored
- **[mlir]** NVVM PtxBuilder insertValue return type changed
- **[mlir]** NVVM PtxBuilder constructor signature changed
- **[mlir]** NVVM Tcgen05GroupKind renamed to CTAGroupKind
- **[mlir]** Ptr dialect MemorySpaceInterfaces enum types changed
- **[mlir]** Ptr dialect attributes header reorganized
- **[mlir]** Affine dialect init function signature changed
- **[mlir]** GPU promote shuffle patterns function signature changed
- **[mlir]** XeVM to LLVM conversion pattern signature changed
- **[mlir]** OpenACC op documentation updated for bounds and regions
- **[mlir]** IR BuiltinTypes FunctionType refactored
- **[mlir]** IR PatternMatch replaceAllUsesWith made virtual
- **[mlir]** IR Operation operator<< signature changed
- **[mlir]** IR Block end iterator usage changed
- **[mlir]** Transforms DialectConversion type conversion callback signature changed
- **[mlir]** Transforms DialectConversion replaceUsesOfBlockArgument renamed
- **[llvm]** APFloat convertFromSignExtendedInteger and convertFromZeroExtendedInteger removed
- **[llvm]** APFloat getExactInverse parameter renamed
- **[llvm]** BitVector find_prev_unset made const
- **[llvm]** DenseMap iterator implementation refactored
- **[llvm]** DenseMap find implementation simplified
- **[llvm]** DenseMap end() implementation changed
- **[llvm]** DenseMapInfo integer specializations consolidated
- **[llvm]** DenseMapInfo tuple helpers simplified
- **[llvm]** DenseSet iterator refactored
- **[llvm]** DenseSet contains marked nodiscard
- **[llvm]** Hashing get_hashable_data template simplified
- **[llvm]** MapVector try_emplace_impl refactored
- **[llvm]** PointerSumType NumTagBits calculation simplified
- **[llvm]** PointerUnion CastInfo refactored
- **[llvm]** PriorityWorklist TestAndEraseFromMap removed
- **[llvm]** STLExtras TypesAreDistinct simplified
- **[llvm]** STLExtras fwd_or_bidi_tag simplified
- **[llvm]** SetVector contains marked nodiscard
- **[llvm]** SetVector TestAndEraseFromSet removed
- **[llvm]** SmallSetVector constructors simplified
- **[llvm]** SmallSet pointer specialization spacing fixed
- **[llvm]** StringMap iterator refactored
- **[llvm]** StringMap begin/end signature changed
- **[llvm]** StringMap find uses move semantics
- **[llvm]** StringSet contains uses Base::contains
- **[llvm]** Twine class formatting improved
- **[llvm]** Support Debug isCurrentDebugType marked LLVM_ABI
- **[llvm]** Support Debug setCurrentDebugType marked LLVM_ABI
- **[llvm]** Support Debug setCurrentDebugTypes marked LLVM_ABI
- **[llvm]** Support DebugLog LDBG_FUNC_CHOOSER macro updated
- **[llvm]** Support DebugLog raw_ldbg_ostream refactored
- **[llvm]** Support FileSystem lockFile signature changed

*Full analysis: see `analysis.md`*