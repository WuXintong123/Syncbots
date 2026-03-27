# LLVM Upgrade Report
**Date:** 2026-03-22 08:50 UTC
**Target LLVM:**  (064f02dac0c8)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| triton-lang/triton | build_fail | FAIL | N/A | 0 |

**Overall: 0/1 repos upgraded successfully.**

## Modified Files: triton-lang/triton

- `CMakeLists.txt`
- `cmake/llvm-hash.txt`
- `lib/Conversion/TritonGPUToLLVM/ControlFlowOpToLLVM.cpp`

*3 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** IntegerRelation::addLocalFloorDiv now returns unsigned index instead of void
- **[mlir]** LLVMTypeConverter::packFunctionResults signature changed with new optional parameter
- **[mlir]** LLVMTypeConverter::convertCallingConventionType now returns LogicalResult and takes output parameter
- **[mlir]** LLVMTypeConverter::promoteBarePtrsToDescriptors replaced with promoteOperands
- **[mlir]** XeGPU dialect load_nd/store_nd/prefetch_nd ops updated with layout and offset support
- **[mlir]** DialectConversion adds attachDebugMaterializationKind flag
- **[llvm]** SmallPtrSet refactored with NumNonEmpty renamed to NumEntries and size() logic changed
- **[llvm]** BasicBlock::Number initialization changed from -1u to ~0u
- **[llvm]** Instruction::dropUBImplyingAttrsAndMetadata now accepts optional Keep parameter
- **[llvm]** NVVM intrinsics refactored PTXReadNCSRegIntrinsic to use template parameter
- **[llvm]** DXILABI header reorganized and getResourceClasses removed from public API
- **[cmake]** LLVM_ENABLE_LIBCXX removed from LLVMConfig.cmake
- **[cmake]** HandleLLVMStdlib.cmake simplified by removing chrono header check
- **[cmake]** MLIR Python extension linking updated with additional undefined symbols

*Full analysis: see `analysis.md`*