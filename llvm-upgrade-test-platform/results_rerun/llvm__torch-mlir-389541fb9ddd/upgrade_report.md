# LLVM Upgrade Report
**Date:** 2026-03-25 19:15 UTC
**Target LLVM:**  (d78ff5f6a9c1)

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

- **[llvm-ir]** PatternMatch match() methods now const-qualified
- **[llvm-adt]** APInt abds/abdu return type changed from const APInt to APInt
- **[llvm-ir]** IntrinsicInst class hierarchy refactored - AtomicMemIntrinsic classes removed
- **[llvm-support]** fatal_error_handler_t signature changed to include reason parameter
- **[llvm-support]** llvm_unreachable_internal signature changed and marked [[noreturn]]
- **[llvm-support]** DiffFilesWithTolerance signature changed to include AbsTol and RelTol parameters
- **[llvm-support]** Program.h ExecuteNoWait removes BitVector AffinityMask parameter
- **[llvm-support]** VersionTuple withMajorReplaced() changed from inline to declaration
- **[llvm-ir]** Use destructor removed
- **[mlir-nvvm]** NVVM CvtToF6x2Op renamed to CvtF32x2ToF6x2Op
- **[mlir-vector]** Vector ops standardize base naming - getDpsInitsMutable returns getBaseMutable
- **[mlir-xegpu]** XeGPU attrs change ArrayRef<int> to ArrayRef<int32_t>
- **[mlir-sparse]** SparseTensor bit_width() replaces countl_zero() for max calculation
- **[mlir-builders]** Builders.h removes PrimitiveType forward declaration
- **[mlir-dialect-conversion]** DialectConversion MaterializationCallbackFn renamed to SourceMaterializationCallbackFn

*Full analysis: see `analysis.md`*