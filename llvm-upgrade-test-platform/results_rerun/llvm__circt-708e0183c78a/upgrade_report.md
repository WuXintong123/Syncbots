# LLVM Upgrade Report
**Date:** 2026-03-25 17:09 UTC
**Target LLVM:**  (681ecae9133b)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/circt | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: llvm/circt

- `llvm`

*1 file(s) changed*

## Key Breaking Changes Detected

- **[llvm-ir]** IRBuilder lifetime intrinsic methods signature changed
- **[llvm-ir]** Instruction::dropUBImplyingAttrsAndMetadata signature changed
- **[llvm-ir]** Intrinsics::getDeclaration deprecated in favor of getOrInsertDeclaration
- **[llvm-adt]** DenseMap refactored with iterator_range bucket accessors
- **[llvm-adt]** SmallPtrSet refactored with NumEntries replacing NumNonEmpty
- **[llvm-adt]** SmallPtrSet::reserve parameter renamed
- **[llvm-ir]** BasicBlock Number field initialization changed
- **[llvm-ir]** DebugInfo assignment marker API removed
- **[llvm-ir]** DebugInfoMetadata getAtomGroup/getAtomRank inlined
- **[llvm-ir]** IRBuilder CreateVectorInterleave marked LLVM_ABI
- **[llvm-ir]** RuntimeLibcalls API refactored with lookup functions
- **[llvm-ir]** RuntimeLibcalls setTargetRuntimeLibcallSets signature extended
- **[llvm-support]** Atomic.h functions marked LLVM_ABI
- **[llvm-support]** DebugLog macro refactored for file name handling
- **[llvm-support]** GraphWriter refactored with base class pattern
- **[llvm-support]** SwapByteOrder IsLittleEndianHost changed to constexpr
- **[mlir-llvm-common]** MemRefBuilder computeSizes refactored to computeSize
- **[mlir-llvm-common]** TypeConverter packFunctionResults signature extended
- **[mlir-llvm-common]** TypeConverter convertCallingConventionType refactored
- **[mlir-llvm-common]** TypeConverter promoteBarePtrsToDescriptors replaced with promoteOperands
- **[mlir-commonfolders]** CommonFolders template parameters extended with result types
- **[mlir-gpu]** GPU ops kernelFunc/kernelModule attributes renamed
- **[mlir-llvmir]** LLVM_LifetimeBaseOp intrinsic operand count changed
- **[mlir-nvvm]** NVVM ldmatrix intrinsic signature extended
- **[mlir-rocdl]** ROCDL intrinsic adds requiresArgAndResultAttrs parameter
- **[mlir-linalg]** Linalg namespace syntax changed
- **[mlir-openmp]** OpenMP DeclareTargetAttr adds automap field
- **[mlir-spirv]** SPIRV builtin attribute renamed
- **[mlir-vector]** VectorUtils scalableDims parameter renamed
- **[mlir-xegpu]** XeGPU PrefetchOp refactored with getMixedOffsets
- **[mlir-xegpu]** XeGPU LoadNdOp refactored with getMixedOffsets
- **[mlir-xegpu]** XeGPU StoreNdOp refactored with getMixedOffsets

*Full analysis: see `analysis.md`*