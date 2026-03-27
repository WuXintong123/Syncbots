# LLVM Upgrade Report
**Date:** 2026-03-25 17:32 UTC
**Target LLVM:**  (3ca2a5fc0b84)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/torch-mlir | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: llvm/torch-mlir

- `CMakeLists.txt`
- `externals/llvm-project`
- `include/torch-mlir-dialects/Dialect/TMTensor/Transforms/CMakeLists.txt`
- `include/torch-mlir/Dialect/Torch/IR/TorchOps.td`
- `include/torch-mlir/Dialect/Torch/Transforms/CMakeLists.txt`
- `lib/Dialect/Torch/IR/TorchOps.cpp`
- `test/CMakeLists.txt`

*7 file(s) changed*

## Key Breaking Changes Detected

- **[llvm]** OwningArrayRef class removed from ArrayRef.h
- **[llvm]** APFloat fltSemantics struct moved and refactored
- **[llvm]** Constant::getSigned ImplicitTrunc default changed
- **[llvm]** User::operator delete signature changed for allocation markers
- **[llvm]** OptBisect refactored to use IntegerInclusiveInterval
- **[llvm]** DebugCounter refactored to use IntegerInclusiveInterval
- **[llvm]** GenericDomTree refactored to use pool allocator instead of SmallVector
- **[llvm]** PatternMatch match_fn return type simplified
- **[llvm]** Registry class now template on constructor parameter types
- **[llvm]** CommandLine OptionsMap changed from StringMap to DenseMap
- **[llvm]** Thread::id type changed to unsigned long long
- **[llvm]** Type::isTokenLikeTy marked with LLVM_ABI
- **[llvm]** Value.h now includes Type.h directly
- **[llvm]** JSON.h dump method changed from inline to declaration
- **[llvm]** IntrinsicsAArch64.td SME_FP8 class renamed
- **[llvm]** IntrinsicsAMDGPU.td WMMA class renamed
- **[llvm]** IntrinsicsNVVM.td TCGEN05 class signature changed
- **[mlir]** SparseAnalysis getSuccessorInputs signature changed
- **[mlir]** Affine dialect passes moved to Transforms subdirectory
- **[mlir]** Dialect pass CMakeLists now generate CAPI headers
- **[mlir]** ROCDL WMMA class renamed
- **[mlir]** Linalg pack/unpack ops return type changed to Optional
- **[mlir]** Linalg pack/unpack getSourceType/getDestType return ShapedType
- **[mlir]** Linalg convolution pattern changed to use LinalgOp interface
- **[mlir]** Linalg isaConvolutionOpOfType signature changed
- **[mlir]** Math clampf operation semantics fixed
- **[mlir]** OpenACC support header reorganized
- **[mlir]** SCF getEntrySuccessorOperands removed from .td
- **[mlir]** SPIRV documentation formatting updated
- **[mlir]** Tosa TargetEnv EIGHTK level definition updated
- **[mlir]** Tosa Extension enum getAllValues size increased
- **[mlir]** Tosa TosaShapeOperator trait simplified
- **[mlir]** Tosa passes renamed from TosaOpt to Tosa
- **[mlir]** Tosa passes now generate enum declarations
- **[mlir]** XeGPU renamed optimization pattern function
- **[mlir]** OpImplementation printNewline/increaseIndent/decreaseIndent now have default implementations
- **[mlir]** ControlFlowInterfaces refactored RegionSuccessor and RegionBranchPoint
- **[mlir]** ControlFlowInterfaces removed getSuccessorInputs from RegionSuccessor
- **[mlir]** LoopLikeInterface documentation updated
- **[mlir]** Transforms added RemoveDeadValues pass declaration

*Full analysis: see `analysis.md`*