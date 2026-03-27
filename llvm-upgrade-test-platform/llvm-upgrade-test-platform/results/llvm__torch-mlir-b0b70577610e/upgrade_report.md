# LLVM Upgrade Report
**Date:** 2026-03-21 16:30 UTC
**Target LLVM:**  (a854c266b984)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/torch-mlir | build_fail | FAIL | N/A | 0 |

**Overall: 0/1 repos upgraded successfully.**

## Modified Files: llvm/torch-mlir

- `CMakeLists.txt`
- `externals/llvm-project`
- `include/torch-mlir/Conversion/TorchToTosa/TosaLegalizeCommon.h`
- `lib/Conversion/TorchToTosa/TorchToTosa.cpp`
- `lib/Conversion/TorchToTosa/TosaLegalizeCommon.cpp`
- `test/CMakeLists.txt`

*6 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** FunctionCallUtils return types changed from direct to FailureOr
- **[mlir]** PrintCallHelper createPrintStrCall signature changed to return LogicalResult and require LLVMTypeConverter
- **[mlir]** StructBuilder/MemRefDescriptor/UnrankedMemRefDescriptor undef method renamed to poison
- **[mlir]** ComplexStructBuilder undef method renamed to poison
- **[mlir]** ConvertToSPIRVPass header removed and pass removed from Passes.h
- **[mlir]** SparseAnalysis visitRegionSuccessors signature changed to include RegionBranchOpInterface
- **[mlir]** Affine Analysis Utils LoopNestStateCollector structure changed to track memref operations separately
- **[mlir]** Affine Utils normalizeMemRef parameter type changed from memref::AllocOp to AllocLikeOp
- **[mlir]** Linalg Transforms deduplicateOperandsAndRemoveDeadResults function added
- **[mlir]** Linalg Transforms populateInsertSliceVectorizationPatterns function removed
- **[mlir]** LLVMIR FunctionCallUtils lookupOrCreateFn signature changed to add isReserved parameter
- **[mlir]** TOSA dialect quantization attributes refactored to use explicit zero-point operands
- **[mlir]** TOSA Conv ops zero-point operands changed from attributes to optional tensor operands
- **[mlir]** OpAsmInterface split into OpAsmOpInterface and OpAsmTypeInterface
- **[mlir]** FunctionImplementation utilities moved to CallInterfaces
- **[mlir]** FunctionImplementation parseFunctionSignature renamed to parseFunctionSignatureWithArguments
- **[mlir]** Linalg MatmulOp and BatchMatmulOp builders refactored
- **[mlir]** IRDL dialect doc generation command updated
- **[mlir]** Vector dialect kMaskPoisonValue constant renamed to kPoisonIndex
- **[mlir]** X86Vector AVX512_IntrOp class signature updated
- **[mlir]** OpenMP ops getAllocMoldArg renamed to getInitMoldArg with new accessor methods
- **[mlir]** Linalg interface documentation updated
- **[mlir]** Linalg structured ops indexing_maps attribute formatting changed
- **[mlir]** ROCDL atomic ops refactored to use ROCDL_ConcreteNonMemIntrOp base class
- **[mlir]** Tosa ops header includes updated
- **[mlir]** Tosa ops type casting patterns updated
- **[llvm]** LLVM version bumped from 20 to 21
- **[llvm]** AArch64BuildAttributes namespace renamed to AArch64BuildAttrs
- **[llvm]** BasicBlock getFirstNonPHI deprecated in favor of getFirstNonPHIIt
- **[llvm]** Instruction moveBeforePreserving deprecated in favor of iterator-based versions
- **[llvm]** DIBuilder createClassType and createForwardDecl signatures updated with EnumKind and Annotations parameters
- **[llvm]** DICompositeType constructor and factory methods updated with EnumKind parameter

*Full analysis: see `analysis.md`*