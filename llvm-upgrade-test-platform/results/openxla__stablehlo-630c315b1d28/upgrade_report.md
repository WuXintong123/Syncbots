# LLVM Upgrade Report
**Date:** 2026-03-22 04:36 UTC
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
- **[llvm]** BasicBlock address-taken tracking refactored from bit-packed struct to enum flags
- **[llvm]** DILocation constructor signature changed to include AtomGroup and AtomRank parameters
- **[llvm]** DebugLoc now supports coverage tracking with DebugLocKind enum
- **[llvm]** Module::dropTriviallyDeadConstantArrays() removed
- **[llvm]** Type::isFirstClassType() changed from inline to out-of-line definition
- **[llvm]** PatternMatch m_FMin/m_FMax renamed to m_FMinNum/m_FMaxNum with new m_FMinimum/m_FMaximum variants
- **[llvm]** InstructionCost::getValue() no longer returns optional
- **[llvm]** YAMLTraits mapOptionalWithContext and yamlizeMappingEnumInput return void/bool changes
- **[llvm]** PassInstrumentation::isRequired simplified template implementation
- **[llvm]** PassManagerInternal::passIsRequiredImpl simplified template implementation
- **[llvm]** CommandLine setDefault simplified template implementation
- **[llvm]** ADT/AddressRanges.h uses llvm::partition_point instead of std::partition_point
- **[mlir]** SliceAnalysis.h removes vector include
- **[mlir]** FuncToEmitC conversion signature changed to require TypeConverter
- **[mlir]** GPUCommonPass.h removes vector include
- **[mlir]** VectorToLLVM conversion adds useVectorAlignment parameter
- **[mlir]** ArithBuilder constructor signature changed to include overflow flags
- **[mlir]** AsyncParallelForPass signature changed
- **[mlir]** Async passes moved to TableGen definitions
- **[mlir]** LLVMIR LLVMOps.td GEP operation adds nusw/nuw wrap flags
- **[mlir]** MemRef dialect passes moved to TableGen definitions
- **[mlir]** OpenACC dialect adds device type and operand management methods
- **[mlir]** ReshapeOpsUtils getReassociationIndicesAttribute parameter changed from OpBuilder to Builder
- **[mlir]** VectorRewritePatterns adds sink patterns and refactors linearize patterns
- **[mlir]** X86Vector dialect operations add LLVMTypeConverter parameter
- **[mlir]** XeGPU types getDistributedVectorType moved to utils
- **[mlir]** OpDefinition verifyTrait and verifyRegionTrait simplified template implementation
- **[mlir]** PatternMatch initializePattern simplified template implementation
- **[mlir]** FunctionInterfaces insertArgument/insertArguments/insertResult/insertResults now return LogicalResult
- **[mlir]** FunctionInterfaces eraseArgument/eraseArguments/eraseResult/eraseResults now return LogicalResult
- **[mlir]** AnalysisManager isInvalidated return type clarified
- **[mlir]** Pass.h changes PassExecutionAction type ID declaration
- **[mlir]** PassManager.h removes vector include
- **[mlir]** PassOptions printOptionValue simplified template implementation
- **[mlir]** GreedyPatternRewriteDriver config methods refactored to getters/setters
- **[cmake]** CMakePolicy.cmake removes CMP0116 policy setting
- **[cmake]** config-ix.cmake extends _GNU_SOURCE to CYGWIN and refactors _FILE_OFFSET_BITS
- **[cmake]** AddLLVM.cmake excludes CYGWIN from Unix symlink installation
- **[cmake]** AddLLVM.cmake includes CYGWIN in shared library symlink installation
- **[cmake]** AddMLIR.cmake refactors depfile handling for Ninja with CMP0116 policy check

*Full analysis: see `analysis.md`*