# LLVM Upgrade Report
**Date:** 2026-03-22 05:45 UTC
**Target LLVM:**  (072c320ee174)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| iree-org/iree | build_fail | FAIL | N/A | 0 |

**Overall: 0/1 repos upgraded successfully.**

## Modified Files: iree-org/iree

- `compiler/src/iree/compiler/Codegen/Interfaces/Interfaces.cpp`
- `compiler/src/iree/compiler/Dialect/Flow/IR/FlowOps.td`
- `compiler/src/iree/compiler/Dialect/Stream/IR/StreamOps.td`
- `compiler/src/iree/compiler/Dialect/Util/IR/UtilOps.td`
- `compiler/src/iree/compiler/Dialect/VM/IR/VMOps.td`
- `third_party/llvm-project`
- `third_party/torch-mlir`
- `third_party/pybind11/`

*8 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** ViewLikeOpInterface parser/printer helper functions removed
- **[mlir]** PointerUnion type accessor migration from .get<T>() to cast<T>()
- **[mlir]** CallInterfaceCallable accessor changed from .get<SymbolRefAttr>() to cast<>
- **[mlir]** DynamicIndexList custom format requires empty braces parameter
- **[mlir]** OpenACC dialect API refactoring for variable and pointer accessors
- **[mlir]** OpenACC introduces MappableType interface and PointerLikeType
- **[mlir]** NVVM dialect header reorganization and intrinsic utilities
- **[mlir]** NVVM dialect declares InferIntRangeInterface for RangeableRegisterOp
- **[mlir]** TOSA AccType now includes I48 integer type
- **[mlir]** LocationSnapshot pass signature changed
- **[mlir]** OneToNTypeConversion deprecated functions removed
- **[mlir]** SCF structural type conversion pattern function deprecated
- **[llvm]** function_ref class marked with LLVM_GSL_POINTER attribute
- **[llvm]** CmpInst predicate methods moved from InstrTypes to Instructions
- **[llvm]** PatternMatch signum pattern refactored to use m_Deferred
- **[llvm]** VectorTypeUtils header adds canVectorizeStructTy and canVectorizeTy functions

*Full analysis: see `analysis.md`*