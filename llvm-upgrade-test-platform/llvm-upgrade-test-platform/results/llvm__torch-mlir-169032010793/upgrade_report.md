# LLVM Upgrade Report
**Date:** 2026-03-21 16:54 UTC
**Target LLVM:**  (5d6d982df61d)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/torch-mlir | test_fail | PASS | FAIL | 0 |

**Overall: 0/1 repos upgraded successfully.**

## Modified Files: llvm/torch-mlir

- `CMakeLists.txt`
- `externals/llvm-project`
- `include/torch-mlir/Conversion/TorchToTosa/TosaLegalizeCommon.h`
- `include/torch-mlir/Conversion/TorchToTosa/TosaLegalizeUtils.h`
- `lib/Conversion/TorchToTosa/TorchToTosa.cpp`
- `lib/Conversion/TorchToTosa/TosaLegalizeCommon.cpp`
- `lib/Conversion/TorchToTosa/TosaLegalizeUtils.cpp`
- `lib/Dialect/Torch/Utils/Utils.cpp`
- `test/CMakeLists.txt`
- `test/Conversion/TorchToTosa/basic.mlir`

*10 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** Float type accessors removed from Builders; use concrete type classes instead
- **[mlir]** Float type query methods removed from Type; use isa<> or TypeSwitch instead
- **[mlir]** MemRefType stride/layout methods moved from free functions to member functions
- **[mlir]** MemRefType stride/layout methods now return std::pair instead of LogicalResult
- **[mlir]** GPU to LLVM conversion pattern signature changed; removed LLVMTypeConverter parameter
- **[mlir]** GPU to Vulkan conversion pass header removed; functionality moved or deprecated
- **[mlir]** Removed populateExpandFloorFPattern from Math dialect transforms
- **[mlir]** NVVM CpAsyncOp API refactored; replaced hasIntrinsic/getAsmValues with getIntrinsicIDAndArgs
- **[mlir]** NVVM CpAsyncOp now has optional multicastMask and l2CacheHint attributes
- **[mlir]** Arith integer binary ops now accept index type in addition to signless integers
- **[mlir]** OpenMP dialect now includes reduction_mod attribute in reduction operations
- **[mlir]** XeGPU dialect now uses member function getStridesAndOffset instead of free function
- **[mlir]** NamedAttribute constructor now accepts StringRef name parameter
- **[mlir]** BlockRange and RegionRange constructors now use LLVM_LIFETIME_BOUND annotation
- **[mlir]** TypeRange and ValueRange constructors now use LLVM_LIFETIME_BOUND annotation
- **[mlir]** OperationState append method now has inline implementation
- **[llvm]** Removed HAVE_DLFCN_H CMake configuration variable; dladdr symbol check removed
- **[llvm]** Removed ciso646 header include from Threading.h
- **[llvm]** BasicBlock getFirstNonPHI methods refactored to return iterators
- **[llvm]** BasicBlock isEHPad now uses getFirstNonPHIIt instead of getFirstNonPHI
- **[llvm]** GlobalValue PointerType constructor now requires context parameter
- **[llvm]** PassManagerInternal Checker template now uses std::remove_cv_t
- **[llvm]** MathExtras constants now use hexadecimal floating-point literals
- **[llvm]** YAMLTraits error methods now use override keyword
- **[mlir]** IRDL dialect documentation updated with named regions instead of numbered
- **[mlir]** CMake AddMLIR module documentation updated for EXCLUDE_FROM_LIBMLIR option
- **[mlir]** CMake AddMLIRPython module removed PRE_BUILD from custom command
- **[mlir]** CMake AddMLIRPython module now respects MLIR_DISABLE_CONFIGURE_PYTHON_DEV_PACKAGES

*Full analysis: see `analysis.md`*