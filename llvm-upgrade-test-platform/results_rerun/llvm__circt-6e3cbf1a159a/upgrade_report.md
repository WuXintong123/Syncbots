# LLVM Upgrade Report
**Date:** 2026-03-26 06:44 UTC
**Target LLVM:**  (c6c2e21028ca)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/circt | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: llvm/circt

- `lib/Conversion/LoopScheduleToCalyx/LoopScheduleToCalyx.cpp`
- `lib/Conversion/SCFToCalyx/SCFToCalyx.cpp`
- `lib/Dialect/AIG/Transforms/LowerWordToBits.cpp`
- `lib/Dialect/Arc/Transforms/ArcCanonicalizer.cpp`
- `lib/Dialect/Calyx/Transforms/AffinePloopUnparallelize.cpp`
- `lib/Dialect/Handshake/Transforms/LowerExtmemToHW.cpp`
- `lib/Dialect/Kanagawa/Transforms/KanagawaPassPipelines.cpp`
- `lib/Reduce/GenericReductions.cpp`
- `lib/Support/Passes.cpp`
- `lib/Transforms/MemoryBanking.cpp`
- `llvm`
- `tools/hlstool/hlstool.cpp`
- `tools/kanagawatool/kanagawatool.cpp`

*13 file(s) changed*

## Key Breaking Changes Detected

- **[llvm-ir]** BlockAddress now stores only BasicBlock, not Function
- **[llvm-ir]** BlockAddress operand allocation marker changed from 2 to 1
- **[llvm-ir]** BasicBlock address taken tracking refactored from struct to bitfield
- **[llvm-ir]** DILocation constructor signature changed to include AtomGroup and AtomRank
- **[llvm-ir]** DebugLoc now supports coverage tracking with DebugLocKind enum
- **[llvm-ir]** GlobalValue::getGUID renamed to getGUIDAssumingExternalLinkage
- **[llvm-ir]** MemSetInlineInst and MemCpyInlineInst classes removed
- **[llvm-ir]** Pattern matching functions renamed for floating-point min/max
- **[llvm-support]** CrashRecoveryContext::RunSafelyOnNewStack signature changed
- **[llvm-support]** InstructionCost::getValue now returns CostType directly instead of optional
- **[llvm-cmake]** CMake policy CMP0116 handling removed from CMakePolicy.cmake
- **[llvm-cmake]** CYGWIN excluded from Unix library symlink installation
- **[mlir-ir]** FunctionOpInterface methods now return LogicalResult for argument/result manipulation
- **[mlir-ir]** OpDefinition trait verification simplified with runtime dispatch
- **[mlir-ir]** PatternMatch initialization simplified with runtime dispatch
- **[mlir-ir]** Builders::tryFold signature extended with materializedConstants parameter
- **[mlir-pass]** PassExecutionAction type ID declaration changed
- **[mlir-pass]** PassOptions printOptionValue simplified with runtime dispatch
- **[mlir-transforms]** GreedyRewriteConfig API refactored with getter/setter methods
- **[mlir-conversion]** FuncToEmitC conversion API changed
- **[mlir-conversion]** GPUToROCDL pass now requires amdgpu::Chipset forward declaration
- **[mlir-dialect-amdgpu]** AMDGPU GatherToLDSOp summary corrected
- **[mlir-dialect-arith]** ArithBuilder constructor signature changed
- **[mlir-dialect-async]** Async pass declarations moved to .td file
- **[mlir-dialect-memref]** MemRef pass declarations moved to .td file
- **[mlir-dialect-openacc]** OpenACC deviceNumOperand renamed to deviceNum
- **[mlir-dialect-spirv]** SPIRV control flow merge operation documentation updated
- **[mlir-dialect-utils]** ReshapeOpsUtils getReassociationIndicesAttribute parameter changed
- **[mlir-dialect-vector]** Vector linearization patterns refactored
- **[mlir-dialect-x86vector]** X86Vector intrinsic operands method signature changed
- **[mlir-dialect-x86vector]** X86VectorDialect header includes LLVMCommon and LLVMDialect
- **[mlir-dialect-xegpu]** XeGPU isEvenlyDistributable and getDistributedVectorType refactored
- **[mlir-cmake]** MLIR TableGen depfile handling updated for CMake 3.20+ compatibility
- **[mlir-analysis]** SliceAnalysis header no longer includes <vector>
- **[mlir-conversion-gpu]** GPUCommonPass header no longer includes <vector>
- **[mlir-pass]** PassManager header no longer includes <vector>
- **[mlir-dialect-vector]** Vector reshape documentation updated
- **[mlir-dialect-vector-transform]** Vector transform patterns documentation updated
- **[mlir-dialect-emitc]** EmitC operation definition comment removed

*Full analysis: see `analysis.md`*