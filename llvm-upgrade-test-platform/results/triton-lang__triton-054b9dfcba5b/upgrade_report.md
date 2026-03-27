# LLVM Upgrade Report
**Date:** 2026-03-22 08:38 UTC
**Target LLVM:**  (2eb709b95d8f)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| triton-lang/triton | build_fail | FAIL | N/A | 0 |

**Overall: 0/1 repos upgraded successfully.**

## Modified Files: triton-lang/triton

- `cmake/llvm-hash.txt`
- `examples/plugins/DialectPlugins/DialectPlugin/lib/DialectPlugin/CMakeLists.txt`
- `include/triton/Dialect/TritonGPU/IR/TritonGPUOps.td`
- `lib/Analysis/AxisInfo.cpp`
- `lib/Dialect/TritonGPU/IR/Ops.cpp`
- `lib/Dialect/TritonGPU/Transforms/WarpSpecialization/OptimizePartitionWarps.cpp`

*6 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** RegionBranchOpInterface successor inputs refactored - inputs no longer passed to RegionSuccessor constructor
- **[mlir]** RegionBranchOpInterface now requires explicit getSuccessorOperands and getSuccessorInputs methods
- **[mlir]** Control flow verification function renamed
- **[mlir]** Affine dialect passes moved from mlir/Dialect/Affine to mlir/Dialect/Affine/Transforms
- **[mlir]** ArithToAPFloat conversion pass header reorganized
- **[mlir]** Linalg Conv decomposition patterns now work with generic LinalgOp interface instead of Conv2DOp
- **[mlir]** Linalg convolution utility function signature changed
- **[mlir]** MemRef shape resolution functions changed return type from LogicalResult to void
- **[mlir]** TOSA dialect trait verification simplified
- **[mlir]** TOSA pass name changed from TosaOpt to Tosa
- **[mlir]** XeGPU layout utility functions renamed and refactored
- **[mlir]** XeGPU optimization pass renamed
- **[mlir]** Tensor reshape operations now use ArrayRef instead of SmallVector for reassociation
- **[mlir]** NVVM intrinsic operations refactored with base classes
- **[mlir]** ROCDL WMMA operation class renamed
- **[mlir]** AMDGPU SME FP8 intrinsic class renamed
- **[mlir]** AMDGPU intrinsics changed from DefaultAttrsIntrinsic to PureIntrinsic
- **[mlir]** NVVM PureIntrinsic class renamed to NVVMPureIntrinsic
- **[mlir]** NVVM PTXReadSRegIntrinsicNB_r32 class signature changed
- **[mlir]** SPIRV type cast changed from llvm::cast to cast
- **[mlir]** SPIRV documentation formatting updated
- **[mlir]** OpImplementation print methods now have default implementations
- **[mlir]** LoopLikeInterface documentation updated
- **[mlir]** DataFlow analysis framework ProgramPoint refactored
- **[mlir]** SparseAnalysis setAllToEntryStates signature changed
- **[mlir]** Presburger IntegerRelation iterVarKind made const
- **[llvm]** LLVM version bumped from 22 to 23
- **[llvm]** APFloat fltSemantics struct exposed in public API
- **[llvm]** Bitset operator< formatting changed
- **[llvm]** ScopeExit make_scope_exit deprecated
- **[llvm]** StringExtras StrInStrNoCase function removed
- **[llvm]** Constant operator new/delete changed to use global operators
- **[llvm]** ConstantInt getSigned ImplicitTrunc default changed to false
- **[llvm]** Constant getSigned ImplicitTrunc default changed to false

*Full analysis: see `analysis.md`*