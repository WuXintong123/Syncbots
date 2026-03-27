# LLVM Changelog Analysis
**From:** 3c53adec68b3
**To:** f767f231e8ba

## Breaking Changes

- **[mlir]** Added splitDebugFilename parameter to mlirLLVMDICompileUnitAttrGet C API
  - Old: `mlirLLVMDICompileUnitAttrGet(ctx, id, sourceLanguage, file, producer, isOptimized, emissionKind, nameTableKind)`
  - New: `mlirLLVMDICompileUnitAttrGet(ctx, id, sourceLanguage, file, producer, isOptimized, emissionKind, nameTableKind, splitDebugFilename)`
  - Grep patterns: mlirLLVMDICompileUnitAttrGet
- **[mlir]** Added mlirOperationSetLocation function to C API
  - Old: `N/A`
  - New: `mlirOperationSetLocation(op, loc)`
  - Grep patterns: mlirOperationSetLocation
- **[mlir]** Added pass display mode enumeration to C API
  - Old: `N/A`
  - New: `MLIR_PASS_DISPLAY_MODE_LIST, MLIR_PASS_DISPLAY_MODE_PIPELINE`
  - Grep patterns: MLIR_PASS_DISPLAY_MODE
- **[mlir]** Added DistinctObjectsTrait support to local alias analysis
  - Old: `N/A`
  - New: `OpTrait::DistinctObjectsTrait`
  - Grep patterns: DistinctObjectsTrait, isDistinctObjectsOp
- **[cmake]** Improved gRPC finding to prefer CMake config over install path
  - Old: `find_package only with GRPC_INSTALL_PATH`
  - New: `find_package with CONFIG and HINTS for both Protobuf and gRPC`
  - Grep patterns: GRPC_INSTALL_PATH, find_package.*gRPC
- **[llvm]** Refactored APFloat class hierarchy with detail namespace
  - Old: `APFloatBase struct with public members`
  - New: `APFloatBase class with detail::IEEEFloat and detail::DoubleAPFloat`
  - Grep patterns: APFloatBase, detail::IEEEFloat, detail::DoubleAPFloat
- **[cmake]** Added -Wno-pass-failed flag for Clang builds
  - Old: `N/A`
  - New: `append("-Wno-pass-failed" CMAKE_CXX_FLAGS)`
  - Grep patterns: Wno-pass-failed, pass-failed
- **[cmake]** Extended LLVM_BUILD_INSTRUMENTED to support CSIR and CSSPGO
  - Old: `LLVM_BUILD_INSTRUMENTED supports IR or Frontend`
  - New: `LLVM_BUILD_INSTRUMENTED supports IR, Frontend, CSIR, CSSPGO`
  - Grep patterns: LLVM_BUILD_INSTRUMENTED, CSSPGO, CSIR

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Added splitDebugFilename parameter to mlirLLVMDICompileUnitAttrGet C API
OLD_API: mlirLLVMDICompileUnitAttrGet(ctx, id, sourceLanguage, file, producer, isOptimized, emissionKind, nameTableKind)
NEW_API: mlirLLVMDICompileUnitAttrGet(ctx, id, sourceLanguage, file, producer, isOptimized, emissionKind, nameTableKind, splitDebugFilename)
GREP_PATTERNS: mlirLLVMDICompileUnitAttrGet
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Added mlirOperationSetLocation function to C API
OLD_API: N/A
NEW_API: mlirOperationSetLocation(op, loc)
GREP_PATTERNS: mlirOperationSetLocation
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Added pass display mode enumeration to C API
OLD_API: N/A
NEW_API: MLIR_PASS_DISPLAY_MODE_LIST, MLIR_PASS_DISPLAY_MODE_PIPELINE
GREP_PATTERNS: MLIR_PASS_DISPLAY_MODE
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Added DistinctObjectsTrait support to local alias analysis
OLD_API: N/A
NEW_API: OpTrait::DistinctObjectsTrait
GREP_PATTERNS: DistinctObjectsTrait, isDistinctObjectsOp
---

---
CATEGORY: breaking
COMPONENT: cmake
SUMMARY: Improved gRPC finding to prefer CMake config over install path
OLD_API: find_package only with GRPC_INSTALL_PATH
NEW_API: find_package with CONFIG and HINTS for both Protobuf and gRPC
GREP_PATTERNS: GRPC_INSTALL_PATH, find_package.*gRPC
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Refactored APFloat class hierarchy with detail namespace
OLD_API: APFloatBase struct with public members
NEW_API: APFloatBase class with detail::IEEEFloat and detail::DoubleAPFloat
GREP_PATTERNS: APFloatBase, detail::IEEEFloat, detail::DoubleAPFloat
---

---
CATEGORY: breaking
COMPONENT: cmake
SUMMARY: Added -Wno-pass-failed flag for Clang builds
OLD_API: N/A
NEW_API: append("-Wno-pass-failed" CMAKE_CXX_FLAGS)
GREP_PATTERNS: Wno-pass-failed, pass-failed
---

---
CATEGORY: breaking
COMPONENT: cmake
SUMMARY: Extended LLVM_BUILD_INSTRUMENTED to support CSIR and CSSPGO
OLD_API: LLVM_BUILD_INSTRUMENTED supports IR or Frontend
NEW_API: LLVM_BUILD_INSTRUMENTED supports IR, Frontend, CSIR, CSSPGO
GREP_PATTERNS: LLVM_BUILD_INSTRUMENTED, CSSPGO, CSIR
---