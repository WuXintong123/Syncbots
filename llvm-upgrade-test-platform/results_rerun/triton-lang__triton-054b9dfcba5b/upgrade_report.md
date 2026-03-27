# LLVM Upgrade Report
**Date:** 2026-03-26 11:46 UTC
**Target LLVM:**  (2eb709b95d8f)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| triton-lang/triton | test_fail | PASS | FAIL | 0 |

**Overall: 0/1 repos upgraded successfully.**

## Modified Files: triton-lang/triton

- `CMakeLists.txt`
- `cmake/llvm-hash.txt`
- `include/triton/Dialect/TritonGPU/IR/TritonGPUOps.td`
- `lib/Analysis/AxisInfo.cpp`
- `lib/Dialect/TritonGPU/IR/Ops.cpp`
- `lib/Dialect/TritonGPU/Transforms/WarpSpecialization/OptimizePartitionWarps.cpp`
- `python/src/llvm.cc`
- `test/lib/Instrumentation/GPUHello.cpp`
- `third_party/amd/lib/Analysis/RangeAnalysis.cpp`
- `third_party/nvidia/hopper/lib/Transforms/WarpSpecialization/TaskIdPropagation.h`

*10 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** RegionBranchOpInterface successor inputs refactored - inputs no longer passed to RegionSuccessor constructor
- **[mlir]** RegionBranchOpInterface now requires explicit getSuccessorOperands and getSuccessorInputs methods
- **[mlir]** ControlFlowInterfaces verification function renamed
- **[mlir]** Affine dialect passes moved from mlir/Dialect/Affine to mlir/Dialect/Affine/Transforms
- **[mlir]** ArithToAPFloat conversion pass header reorganized to ArithAndMathToAPFloat
- **[mlir]** Linalg Conv decomposition patterns now use LinalgOp interface instead of Conv2DOp
- **[mlir]** Linalg convolution utility function signature changed
- **[mlir]** MemRef shape resolution functions changed return type from LogicalResult to void
- **[mlir]** OpenACC support utilities reorganized into separate headers
- **[mlir]** OpenACC loop conversion utilities moved to dedicated header
- **[mlir]** OpenACC specialization patterns moved to dedicated header
- **[mlir]** SCF ForOp getEntrySuccessorOperands removed - use new RegionBranchOpInterface methods
- **[mlir]** SPIRV dialect cast operations changed from llvm::cast to cast
- **[mlir]** Tensor dialect reassociation parameter changed from SmallVector to ArrayRef
- **[mlir]** TOSA TosaShapeOperator trait simplified - removed verifyTrait implementation
- **[mlir]** TOSA pass generation renamed from TosaOpt to Tosa
- **[mlir]** XeGPU layout utility functions renamed from getLayoutName to getTemporaryLayoutName
- **[mlir]** XeGPU peephole optimizer pattern function renamed
- **[mlir]** GPU dialect operations now have known_cluster_size attribute
- **[mlir]** NVVM intrinsic operations refactored with base classes
- **[mlir]** NVVM PTXReadSRegIntrinsicNB_r32 now takes optional name parameter
- **[mlir]** NVVM PureIntrinsic class renamed to NVVMPureIntrinsic to avoid conflicts
- **[mlir]** ROCDL WMMA intrinsic class renamed to include Clamp
- **[mlir]** AMDGPU WMMA intrinsic class renamed to include Clamp
- **[mlir]** AMDGPU SME intrinsic class renamed from SINGLE_VGx1 to VGx1
- **[mlir]** AMDGPU int_amdgcn_class intrinsic changed from DefaultAttrsIntrinsic to PureIntrinsic
- **[mlir]** AMDGPU conversion scale intrinsic classes changed to PureIntrinsic
- **[mlir]** IR MatrixBuilder constructor now takes IsMatrixRowMajor parameter
- **[mlir]** IR Constants operator new/delete changed to use global operators
- **[mlir]** IR Constants getSigned methods now have ImplicitTrunc parameter defaulting to false
- **[mlir]** IR Type isTokenLikeTy method now has LLVM_ABI annotation
- **[mlir]** IR PatternMatch match_fn function simplified to auto return type
- **[mlir]** IR OptBisect refactored to use IntegerInclusiveInterval
- **[mlir]** IR PassManager uses ListSeparator for formatting
- **[mlir]** IR ModuleSummaryIndex uses ListSeparator for formatting
- **[llvm]** ADT Bitset operator< formatting changed
- **[llvm]** ADT FoldingSet formatting changed (spacing in class declaration)
- **[llvm]** ADT GenericCycleInfo uses ListSeparator instead of bool First
- **[llvm]** ADT ScopeExit make_scope_exit deprecated in favor of direct constructor
- **[llvm]** ADT StringExtras removed StrInStrNoCase function
- **[llvm]** Support CommandLine changed OptionsMap from StringMap to DenseMap

*Full analysis: see `analysis.md`*