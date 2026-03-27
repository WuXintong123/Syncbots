# LLVM Upgrade Report
**Date:** 2026-03-26 11:05 UTC
**Target LLVM:**  (a992f29451b9)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| triton-lang/triton | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: triton-lang/triton

- `cmake/llvm-hash.txt`
- `lib/Conversion/TritonToTritonGPU/RelayoutTritonGPU.cpp`

*2 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** DebugCounter API refactored from unsigned IDs to CounterInfo objects
- **[mlir]** DebugCounter macro changed from static unsigned to static CounterInfo
- **[llvm]** SetVector::contains() parameter type changed to const_arg_type
- **[llvm]** Constants IntrusiveOperandsAllocMarker changed from 4 to 5
- **[llvm]** DIVariable bound type extended to include DIDerivedType
- **[llvm]** Hexagon intrinsic class definitions moved from IntrinsicsHexagonDep.td to IntrinsicsHexagon.td
- **[llvm]** DebugCounter header changed from UniqueVector to MapVector
- **[llvm]** LSP Protocol header extended with MessageType and ShowMessageParams
- **[mlir]** GPUToNVVM convertMMAToLLVMType() return type changed from LLVM::LLVMStructType to Type
- **[mlir]** NVVM dialect extended with mbarrier and fence operations
- **[mlir]** OpenACC kernels operation extended with privatization and reduction support
- **[mlir]** OpenMP dialect extended with byref_element_type attribute
- **[mlir]** XeGPU dialect renamed getLayoutAttr() to getDescLayoutAttr()
- **[mlir]** XeGPU load_nd, store_nd, prefetch_nd operations extended with optional layout attribute
- **[mlir]** PatternMatch replaceUsesWithIf() changed from non-virtual to virtual method
- **[llvm]** CMake CrossCompile.cmake updated to properly escape LLVM_TABLEGEN_FLAGS

*Full analysis: see `analysis.md`*