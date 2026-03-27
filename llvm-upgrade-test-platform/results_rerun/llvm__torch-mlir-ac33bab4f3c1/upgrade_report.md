# LLVM Upgrade Report
**Date:** 2026-03-25 17:41 UTC
**Target LLVM:**  (bb1f220d534b)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/torch-mlir | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: llvm/torch-mlir

- `CMakeLists.txt`
- `externals/llvm-project`
- `test/CMakeLists.txt`

*3 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** ProgramPoint constructor signature changed to initialize all members
- **[mlir]** IntegerRelation::iterVarKind now const-qualified
- **[mlir]** AMDGPU dialect conversion API reorganized with common type conversions
- **[mlir]** ArithToAPFloat header directory renamed to ArithAndMathToAPFloat
- **[mlir]** LLVMCommon pattern utilities reorganized for floating point type checking
- **[mlir]** NVVM intrinsic ops refactored with base classes and helper methods
- **[mlir]** MemRef utilities change return type from LogicalResult to void
- **[mlir]** SPIRV types use mlir::cast instead of llvm::cast
- **[mlir]** Tensor ops reassociation parameter changed from SmallVector to ArrayRef
- **[mlir]** Vector ops remove deprecated getVector accessors
- **[mlir]** XeGPU utilities refactored with temporary layout support
- **[llvm]** Bitset operator< formatting changed
- **[llvm]** FoldingSetBase class visibility changed
- **[llvm]** ScopeExit make_scope_exit deprecated in favor of direct constructor
- **[llvm]** StringExtras removes StrInStrNoCase declaration
- **[llvm]** Constants operator new/delete changed to use global operators
- **[llvm]** ConstantInt::get adds ImplicitTrunc parameter
- **[llvm]** ConstantInt::getSigned adds ImplicitTrunc parameter
- **[llvm]** SwitchInst getNumCases and getNumSuccessors formulas changed
- **[llvm]** AMDGPU intrinsics changed from DefaultAttrsIntrinsic to PureIntrinsic
- **[llvm]** Hexagon intrinsics moved to separate Dep file
- **[llvm]** NVVM PureIntrinsic renamed to NVVMPureIntrinsic
- **[llvm]** NVVM PTXReadSRegIntrinsicNB_r32 adds name parameter

*Full analysis: see `analysis.md`*