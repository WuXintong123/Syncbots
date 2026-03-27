# LLVM Changelog Analysis
**From:** 7bfdaa51f155
**To:** bb1f220d534b

## Breaking Changes

- **[mlir]** AMDGPU dialect adds new TDM type APIs to C interface
  - Old: `N/A (new functionality)`
  - New: `mlirAMDGPUTDMBaseTypeGet, mlirAMDGPUTDMDescriptorTypeGet, mlirAMDGPUTDMGatherBaseTypeGet`
  - Grep patterns: mlirAMDGPUTDM, TDMBaseType, TDMDescriptorType, TDMGatherBaseType
- **[mlir]** Complex dialect C API added with type creation functions
  - Old: `N/A (new functionality)`
  - New: `mlir-c/Dialect/Complex.h`
  - Grep patterns: mlir-c/Dialect/Complex.h, Complex dialect C API
- **[mlir]** DataFlow analysis replaces make_scope_exit with CTAD scope_exit
  - Old: `llvm::make_scope_exit`
  - New: `llvm::scope_exit`
  - Grep patterns: make_scope_exit, scope_exit
- **[mlir]** LivenessAnalysis removes unused argumentNotOperand variable
  - Old: `SmallVector<BlockArgument> argumentNotOperand`
  - New: `N/A (removed)`
  - Grep patterns: argumentNotOperand, SmallVector<BlockArgument>
- **[cmake]** FindGRPC preserves PACKAGE_VERSION to avoid c-ares conflicts
  - Old: `find_package(gRPC CONFIG)`
  - New: `set(PACKAGE_VERSION_PREV); find_package(gRPC CONFIG); set(PACKAGE_VERSION)`
  - Grep patterns: PACKAGE_VERSION, c-ares, FindGRPC.cmake
- **[llvm]** New ABI Types system with TypeKind enum and Type base class
  - Old: `N/A (new functionality)`
  - New: `llvm/ABI/Types.h, abi::Type, abi::TypeKind`
  - Grep patterns: llvm/ABI/Types.h, abi::Type, abi::TypeKind
- **[cmake]** CMake compile flags refactored with separate C and CXX handling
  - Old: `LLVM_COMPILE_CFLAGS, LLVM_COMPILE_FLAGS`
  - New: `LLVM_COMPILE_CXXFLAGS`
  - Grep patterns: LLVM_COMPILE_CFLAGS, LLVM_COMPILE_FLAGS, LLVM_COMPILE_CXXFLAGS
- **[cmake]** Config.guess adds support for e2k architecture
  - Old: `N/A (new functionality)`
  - New: `e2k:Linux support in config.guess`
  - Grep patterns: e2k:Linux, config.guess

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU dialect adds new TDM type APIs to C interface
OLD_API: N/A (new functionality)
NEW_API: mlirAMDGPUTDMBaseTypeGet, mlirAMDGPUTDMDescriptorTypeGet, mlirAMDGPUTDMGatherBaseTypeGet
GREP_PATTERNS: mlirAMDGPUTDM, TDMBaseType, TDMDescriptorType, TDMGatherBaseType
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Complex dialect C API added with type creation functions
OLD_API: N/A (new functionality)
NEW_API: mlir-c/Dialect/Complex.h
GREP_PATTERNS: mlir-c/Dialect/Complex.h, Complex dialect C API
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DataFlow analysis replaces make_scope_exit with CTAD scope_exit
OLD_API: llvm::make_scope_exit
NEW_API: llvm::scope_exit
GREP_PATTERNS: make_scope_exit, scope_exit
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LivenessAnalysis removes unused argumentNotOperand variable
OLD_API: SmallVector<BlockArgument> argumentNotOperand
NEW_API: N/A (removed)
GREP_PATTERNS: argumentNotOperand, SmallVector<BlockArgument>
---

---
CATEGORY: breaking
COMPONENT: cmake
SUMMARY: FindGRPC preserves PACKAGE_VERSION to avoid c-ares conflicts
OLD_API: find_package(gRPC CONFIG)
NEW_API: set(PACKAGE_VERSION_PREV); find_package(gRPC CONFIG); set(PACKAGE_VERSION)
GREP_PATTERNS: PACKAGE_VERSION, c-ares, FindGRPC.cmake
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: New ABI Types system with TypeKind enum and Type base class
OLD_API: N/A (new functionality)
NEW_API: llvm/ABI/Types.h, abi::Type, abi::TypeKind
GREP_PATTERNS: llvm/ABI/Types.h, abi::Type, abi::TypeKind
---

---
CATEGORY: breaking
COMPONENT: cmake
SUMMARY: CMake compile flags refactored with separate C and CXX handling
OLD_API: LLVM_COMPILE_CFLAGS, LLVM_COMPILE_FLAGS
NEW_API: LLVM_COMPILE_CXXFLAGS
GREP_PATTERNS: LLVM_COMPILE_CFLAGS, LLVM_COMPILE_FLAGS, LLVM_COMPILE_CXXFLAGS
---

---
CATEGORY: breaking
COMPONENT: cmake
SUMMARY: Config.guess adds support for e2k architecture
OLD_API: N/A (new functionality)
NEW_API: e2k:Linux support in config.guess
GREP_PATTERNS: e2k:Linux, config.guess
---