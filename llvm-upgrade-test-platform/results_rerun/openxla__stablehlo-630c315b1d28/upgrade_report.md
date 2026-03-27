# LLVM Upgrade Report
**Date:** 2026-03-26 07:46 UTC
**Target LLVM:**  (2d287f51eff2)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| openxla/stablehlo | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: openxla/stablehlo

- `CMakeLists.txt`
- `build_tools/llvm_version.txt`
- `stablehlo/tests/TestUtils.cpp`
- `stablehlo/transforms/StablehloCanonicalizeDynamism.cpp`
- `stablehlo/transforms/StablehloCompatibilityExpander.cpp`
- `stablehlo/transforms/StablehloComplexMathExpander.cpp`
- `stablehlo/transforms/StablehloLegalizeQDQToQuantizedOp.cpp`
- `stablehlo/transforms/StablehloLegalizeQuantizedOpToQDQ.cpp`
- `stablehlo/transforms/StablehloRefineShapes.cpp`
- `stablehlo/transforms/StablehloWrapInComposite.cpp`

*10 file(s) changed*

## Key Breaking Changes Detected

- **[llvm]** BlockAddress now stores only BasicBlock, not Function
- **[llvm]** GlobalValue::getGUID renamed to getGUIDAssumingExternalLinkage
- **[llvm]** BasicBlock address-taken tracking refactored from bitfield to flags
- **[llvm]** DILocation constructor signature changed to include AtomGroup and AtomRank
- **[llvm]** DebugLoc now supports coverage tracking with DebugLocKind enum
- **[llvm]** InstructionCost::getValue() no longer returns optional
- **[llvm]** Module::dropTriviallyDeadConstantArrays() removed
- **[llvm]** Type::isFirstClassType() changed from inline to declaration
- **[llvm]** PatternMatch m_FMin/m_FMax renamed to m_FMinNum/m_FMaxNum with new variants
- **[llvm]** CrashRecoveryContext::RunSafelyOnNewStack signature changed
- **[llvm]** PassInstrumentation and PassManagerInternal simplify isRequired/passIsRequiredImpl
- **[llvm]** CommandLine setDefault simplified
- **[mlir]** SliceAnalysis.h removes vector include
- **[mlir]** FuncToEmitC conversion signature changed
- **[mlir]** GPUCommonPass.h removes vector include
- **[mlir]** ConvertVectorToLLVM adds useVectorAlignment parameter
- **[mlir]** ArithBuilder constructor adds overflow flags parameter
- **[mlir]** AsyncParallelForPass signature changed
- **[mlir]** Async passes moved to .td file definitions
- **[mlir]** LLVMIR LLVMOps.td GEP operation adds nusw/nuw wrap flags
- **[mlir]** MemRef dialect passes moved to .td file definitions
- **[mlir]** OpenACC dialect adds device type and operand management methods
- **[mlir]** SPIRV ControlFlowOps.td documentation updated for merge operations
- **[mlir]** ReshapeOpsUtils getReassociationIndicesAttribute parameter changed
- **[mlir]** Vector dialect reshape documentation updated
- **[mlir]** VectorRewritePatterns adds sink patterns and refactors linearize
- **[mlir]** X86Vector operations add LLVMTypeConverter parameter
- **[mlir]** XeGPU types moved getDistributedVectorType to utils
- **[mlir]** OpDefinition verifyTrait and verifyRegionTrait simplified
- **[mlir]** PatternMatch initializePattern simplified
- **[mlir]** FunctionInterfaces insert/erase methods now return LogicalResult
- **[mlir]** AnalysisManager isInvalidated return type made explicit
- **[mlir]** Pass.h changes PassExecutionAction type ID declaration
- **[mlir]** PassManager.h removes vector include
- **[mlir]** PassOptions printOptionValue simplified
- **[mlir]** GreedyPatternRewriteDriver config methods refactored
- **[cmake]** CMakePolicy.cmake removes CMP0116 policy setting
- **[cmake]** config-ix.cmake extends _GNU_SOURCE to CYGWIN
- **[cmake]** config-ix.cmake refactors _FILE_OFFSET_BITS handling
- **[cmake]** AddLLVM.cmake excludes CYGWIN from symlink installation
- **[cmake]** AddLLVM.cmake includes CYGWIN in shared library symlink handling
- **[cmake]** AddMLIR.cmake refactors depfile handling for Ninja with CMake version checks

*Full analysis: see `analysis.md`*