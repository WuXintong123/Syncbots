# LLVM Upgrade Report
**Date:** 2026-03-22 04:24 UTC
**Target LLVM:**  (741fef3a4453)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| openxla/stablehlo | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: openxla/stablehlo

- `build_tools/llvm_version.txt`
- `stablehlo/transforms/optimization/StablehloAggressiveSimplification.cpp`

*2 file(s) changed*

## Key Breaking Changes Detected

- **[llvm]** APInt absolute difference functions now return by value instead of const reference
- **[llvm]** InstVisitor removes visitMemSetInlineInst and visitMemCpyInlineInst methods
- **[llvm]** IntrinsicInst class hierarchy refactored - AtomicMemIntrinsic, MemSetInlineInst, MemCpyInlineInst, MemSetPatternIntrinsic classes removed
- **[llvm]** PatternMatch.h - all match() methods now const qualified
- **[llvm]** Use destructor removed (inline definition deleted)
- **[llvm]** Value class - hasUseList(), materialized_use_empty(), materialized_use_begin(), user_empty(), materialized_user_begin(), hasOneUse(), addUse() methods refactored
- **[llvm]** ErrorHandling.h - fatal_error_handler_t signature changed to include reason parameter
- **[llvm]** ErrorHandling.h - llvm_unreachable_internal now marked [[noreturn]] and file parameter removed
- **[llvm]** FileUtilities.h - DiffFilesWithTolerance signature changed to include AbsTol and RelTol parameters
- **[llvm]** FileUtilities.h - FileRemover and FilePermissionsApplier classes formatting/whitespace changes
- **[llvm]** GenericLoopInfoImpl.h - PreOrderWorklist member removed from loop analysis
- **[llvm]** Program.h - ExecuteNoWait signature changed - BitVector AffinityMask parameter removed
- **[llvm]** Signals.h - formatting/whitespace changes in function declarations
- **[mlir]** NVVM dialect NVVMOps.td - CvtToF6x2Op renamed to CvtF32x2ToF6x2Op
- **[mlir]** SparseTensor dialect - max() method now uses llvm::bit_width instead of countl_zero
- **[mlir]** X86Vector dialect X86Vector.td - documentation updates for BF16/F16 conversion ops
- **[mlir]** IR Builders.h removes unused PrimitiveType forward declaration
- **[mlir]** Transforms DialectConversion.h - MaterializationCallbackFn renamed to SourceMaterializationCallbackFn

*Full analysis: see `analysis.md`*