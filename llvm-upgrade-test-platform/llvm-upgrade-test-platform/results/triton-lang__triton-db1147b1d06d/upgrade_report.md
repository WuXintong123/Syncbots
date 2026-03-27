# LLVM Upgrade Report
**Date:** 2026-03-22 10:21 UTC
**Target LLVM:**  (1cec5fffd8fd)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| triton-lang/triton | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: triton-lang/triton

- `CMakeLists.txt`
- `cmake/llvm-hash.txt`
- `third_party/amd/lib/Analysis/RangeAnalysis.cpp`
- `third_party/amd/lib/TritonAMDGPUToLLVM/LoadStoreOpToLLVM.cpp`
- `llvm-project/`

*5 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** EquivalenceClasses refactored from std::set to DenseMap-based implementation
- **[mlir]** Vector dialect insert operation parameter renamed from source to valueToStore
- **[mlir]** LLVM dialect vector type helper functions removed
- **[mlir]** Diagnostic verification handler now supports verification levels
- **[mlir]** Diagnostic handler process method signature changed to use LocationAttr
- **[mlir]** TOSA pass factory functions renamed with Pass suffix
- **[mlir]** Affine dialect normalizeMemRef parameter changed from pointer to value
- **[mlir]** X86Vector dialect refactored with interface generation
- **[mlir]** XeGPU dialect SGMapAttr renamed to LayoutAttr with parameter changes
- **[mlir]** XeGPU TensorDescAttr layout parameters changed from ArrayRef to DenseI32ArrayAttr
- **[mlir]** ROCM ABI version default changed from 500 to 600
- **[mlir]** OpenMP TargetRegionFlags type changed from llvm::omp to mlir::omp
- **[mlir]** LLVM intrinsic ops refactored to use getIntrinsicOperands method
- **[mlir]** Builtin vector type element type constraint changed to use interface
- **[mlir]** DataLayout interfaces changed from DenseMap to MapVector for determinism
- **[mlir]** Inlining utilities signature formatting changed
- **[mlir]** Pattern matching infrastructure refactored for split match and rewrite
- **[mlir]** PatternMatch m_ImmConstant refactored with struct-based matchers
- **[llvm]** Clang compiler warning for unnecessary virtual specifier removed
- **[llvm]** IR Instructions defaultDestUndefined renamed to defaultDestUnreachable
- **[llvm]** IR ModuleSummaryIndex hash function changed to use hash_value
- **[llvm]** IR IntrinsicsAMDGPU AMDGPURawPtrBufferLoadLDS formatting changed
- **[llvm]** ADT DenseMap init method formatting changed

*Full analysis: see `analysis.md`*