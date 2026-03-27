# LLVM Upgrade Report
**Date:** 2026-03-25 16:20 UTC
**Target LLVM:**  (c2ddaaa4255c)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/circt | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: llvm/circt

- `llvm`

*1 file(s) changed*

## Key Breaking Changes Detected

- **[llvm]** DenseMap grow method signature changed
- **[llvm]** DenseMap constructor now uses ExactBucketCount tag
- **[llvm]** SmallDenseMap swap method renamed to swapImpl
- **[llvm]** APFloat getExactInverse marked with LLVM_ABI
- **[llvm]** BasicBlock validateInstrOrdering marked with LLVM_ABI_FOR_TEST
- **[llvm]** DebugInfo processVariable parameter changed to const
- **[llvm]** DebugInfo processImportedEntity parameter changed to const
- **[llvm]** PatternMatch CommutativeBinaryIntrinsic refactored
- **[llvm]** ProfDataUtils getDisjunctionWeights made template
- **[llvm]** SystemLibraries header created with VectorLibrary enum
- **[llvm]** Casting.h template parameter renamed From to To
- **[llvm]** FramePointerKind enum expanded with additional values
- **[llvm]** GlobPattern longest_substr marked with LLVM_ABI_FOR_TEST
- **[llvm]** Jobserver getInstance and resetForTesting marked with LLVM_ABI_FOR_TEST
- **[llvm]** LSP Logging setLogLevel and log marked with LLVM_ABI_FOR_TEST
- **[llvm]** LSP Transport methods marked with LLVM_ABI_FOR_TEST
- **[llvm]** SpecialCaseList API refactored with Section class changes
- **[llvm]** SpecialCaseList createInternal signature changed
- **[llvm]** ThreadPool asyncEnqueue uses unique_function instead of std::function
- **[llvm]** ThreadPool asyncImpl uses unique_function instead of std::function
- **[llvm]** VirtualOutputBackends makeFilteringOutputBackend marked with LLVM_ABI
- **[llvm]** VirtualOutputFile anchor and ID marked with LLVM_ABI
- **[llvm]** raw_ostream_proxy anchor marked with LLVM_ABI_FOR_TEST
- **[mlir]** ArithToAPFloat conversion pass header created
- **[mlir]** BufferizableOpInterface bufferizesToElementwiseAccess parameter fully qualified
- **[mlir]** Bufferization AllocTensorOp reifyResultShapes method declared
- **[mlir]** Bufferization MaterializeInDestinationOp reifyResultShapes method declared
- **[mlir]** NVVM BarrierOp refactored with getIntrinsicIDAndArgs
- **[mlir]** NVVM BarrierOp cpSize type changed from LLVM_Type to I32
- **[mlir]** Linalg Utils getPackInverseDestPerm signature changed
- **[mlir]** MemRef IR includes AlignmentAttrInterface
- **[mlir]** MemRef alignment attribute changed to IntValidAlignment
- **[mlir]** SPIRV IR includes AlignmentAttrInterface
- **[mlir]** Shard Simplifications uses llvm::append_range
- **[mlir]** Vector IR includes AlignmentAttrInterface
- **[mlir]** Vector TransferReadOp alignment attribute changed to IntValidAlignment
- **[mlir]** Vector TransferReadOp result type changed
- **[mlir]** Vector TransferReadOp getMemRefType renamed to getBaseType
- **[mlir]** XeGPU TransformOps subdirectory and files created
- **[mlir]** AlignmentAttrInterface created
- **[cmake]** AddLLVM export_executable_symbols handles ALIAS targets
- **[cmake]** AddLLVM add_unittest uses default_gtest if available
- **[cmake]** AddMLIRPython removes -Wall -Wextra -Wpedantic from compile options

*Full analysis: see `analysis.md`*