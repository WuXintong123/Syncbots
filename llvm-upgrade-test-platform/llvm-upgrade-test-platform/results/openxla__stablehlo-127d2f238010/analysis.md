# LLVM Changelog Analysis
**From:** 8f264586d752
**To:** 125948a058dc

## Breaking Changes

- **[mlir]** AMDGPU dialect adds new TDM type APIs to C interface
  - Old: `N/A (new APIs added)`
  - New: `mlirTypeIsAAMDGPUTDMBaseType, mlirAMDGPUTDMBaseTypeGet, mlirTypeIsAAMDGPUTDMDescriptorType, mlirAMDGPUTDMDescriptorTypeGet, mlirTypeIsAAMDGPUTDMGatherBaseType, mlirAMDGPUTDMGatherBaseTypeGet`
  - Grep patterns: mlirTypeIsAAMDGPUTDM, mlirAMDGPUTDM
- **[mlir]** Complex dialect C API header added
  - Old: `N/A (new header)`
  - New: `mlir-c/Dialect/Complex.h`
  - Grep patterns: mlir-c/Dialect/Complex.h
- **[mlir]** Migrate from llvm::make_scope_exit to CTAD scope_exit
  - Old: `llvm::make_scope_exit`
  - New: `llvm::scope_exit`
  - Grep patterns: make_scope_exit, llvm::make_scope_exit
- **[mlir]** Remove incomplete liveness analysis code for RegionBranchOpInterface
  - Old: `argumentNotOperand vector and related region branch argument handling`
  - New: `Simplified liveness analysis without explicit argument tracking`
  - Grep patterns: argumentNotOperand, SmallVector<BlockArgument>
- **[llvm]** New LLVM ABI types system introduced
  - Old: `N/A (new system)`
  - New: `llvm::abi::Type, llvm::abi::TypeKind`
  - Grep patterns: llvm/ABI/Types.h, abi::Type, abi::TypeKind
- **[llvm]** Add e2k architecture support to config.guess
  - Old: `N/A (new architecture)`
  - New: `e2k:Linux:*:* case in config.guess`
  - Grep patterns: e2k:Linux, UNAME_MACHINE-unknown-linux-gnu
- **[llvm]** Refactor LLVM compile flags handling in CMake
  - Old: `LLVM_COMPILE_CFLAGS, update_src_props pattern`
  - New: `LLVM_COMPILE_CXXFLAGS, simplified flag handling`
  - Grep patterns: LLVM_COMPILE_CFLAGS, update_src_props, LLVM_COMPILE_CXXFLAGS
- **[cmake]** Fix gRPC CMake package version variable conflicts
  - Old: `Direct gRPC find_package without version preservation`
  - New: `PACKAGE_VERSION preservation around gRPC find_package`
  - Grep patterns: PACKAGE_VERSION_PREV, find_package(gRPC

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU dialect adds new TDM type APIs to C interface
OLD_API: N/A (new APIs added)
NEW_API: mlirTypeIsAAMDGPUTDMBaseType, mlirAMDGPUTDMBaseTypeGet, mlirTypeIsAAMDGPUTDMDescriptorType, mlirAMDGPUTDMDescriptorTypeGet, mlirTypeIsAAMDGPUTDMGatherBaseType, mlirAMDGPUTDMGatherBaseTypeGet
GREP_PATTERNS: mlirTypeIsAAMDGPUTDM, mlirAMDGPUTDM
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Complex dialect C API header added
OLD_API: N/A (new header)
NEW_API: mlir-c/Dialect/Complex.h
GREP_PATTERNS: mlir-c/Dialect/Complex.h
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Migrate from llvm::make_scope_exit to CTAD scope_exit
OLD_API: llvm::make_scope_exit
NEW_API: llvm::scope_exit
GREP_PATTERNS: make_scope_exit, llvm::make_scope_exit
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Remove incomplete liveness analysis code for RegionBranchOpInterface
OLD_API: argumentNotOperand vector and related region branch argument handling
NEW_API: Simplified liveness analysis without explicit argument tracking
GREP_PATTERNS: argumentNotOperand, SmallVector<BlockArgument>
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: New LLVM ABI types system introduced
OLD_API: N/A (new system)
NEW_API: llvm::abi::Type, llvm::abi::TypeKind
GREP_PATTERNS: llvm/ABI/Types.h, abi::Type, abi::TypeKind
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Add e2k architecture support to config.guess
OLD_API: N/A (new architecture)
NEW_API: e2k:Linux:*:* case in config.guess
GREP_PATTERNS: e2k:Linux, UNAME_MACHINE-unknown-linux-gnu
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Refactor LLVM compile flags handling in CMake
OLD_API: LLVM_COMPILE_CFLAGS, update_src_props pattern
NEW_API: LLVM_COMPILE_CXXFLAGS, simplified flag handling
GREP_PATTERNS: LLVM_COMPILE_CFLAGS, update_src_props, LLVM_COMPILE_CXXFLAGS
---

---
CATEGORY: breaking
COMPONENT: cmake
SUMMARY: Fix gRPC CMake package version variable conflicts
OLD_API: Direct gRPC find_package without version preservation
NEW_API: PACKAGE_VERSION preservation around gRPC find_package
GREP_PATTERNS: PACKAGE_VERSION_PREV, find_package(gRPC
---