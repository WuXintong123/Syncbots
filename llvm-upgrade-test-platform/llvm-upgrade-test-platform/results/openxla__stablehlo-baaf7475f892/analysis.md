# LLVM Changelog Analysis
**From:** 3a6b818132e3
**To:** 32de3b9ef9e7

## Breaking Changes

- **[mlir]** Add C API for RewritePattern with callback-based construction
  - Old: `N/A (new API addition)`
  - New: `MlirRewritePattern, MlirRewritePatternCallbacks`
  - Grep patterns: MlirRewritePattern, MlirRewritePatternCallbacks
- **[mlir]** Fix parameter names in FrozenRewritePatternSet C API documentation
  - Old: `mlirFreezeRewritePattern(MlirRewritePatternSet op)`
  - New: `mlirFreezeRewritePattern(MlirRewritePatternSet set)`
  - Grep patterns: mlirFreezeRewritePattern, mlirFrozenRewritePatternSetDestroy
- **[mlir]** Add DistinctObjectsTrait support to LocalAliasAnalysis
  - Old: `N/A (new functionality)`
  - New: `OpTrait::DistinctObjectsTrait, checkDistinctObjects`
  - Grep patterns: DistinctObjectsTrait, checkDistinctObjects
- **[cmake]** Improve gRPC finding to support package managers like Homebrew
  - Old: `find_package(gRPC CONFIG REQUIRED HINTS ${GRPC_INSTALL_PATH})`
  - New: `find_package(gRPC CONFIG HINTS ${GRPC_INSTALL_PATH})`
  - Grep patterns: GRPC_INSTALL_PATH, find_package.*gRPC
- **[llvm]** Refactor APFloat class hierarchy with proper encapsulation
  - Old: `struct APFloatBase`
  - New: `class APFloatBase with public/private sections`
  - Grep patterns: APFloatBase, IEEEFloat, DoubleAPFloat
- **[cmake]** Move -Wno-pass-failed flag handling to Clang-specific section
  - Old: `add_flag_if_supported("-Wno-pass-failed" NO_PASS_FAILED_FLAG)`
  - New: `append("-Wno-pass-failed" CMAKE_CXX_FLAGS) in Clang section`
  - Grep patterns: Wno-pass-failed, NO_PASS_FAILED_FLAG

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Add C API for RewritePattern with callback-based construction
OLD_API: N/A (new API addition)
NEW_API: MlirRewritePattern, MlirRewritePatternCallbacks
GREP_PATTERNS: MlirRewritePattern, MlirRewritePatternCallbacks
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Fix parameter names in FrozenRewritePatternSet C API documentation
OLD_API: mlirFreezeRewritePattern(MlirRewritePatternSet op)
NEW_API: mlirFreezeRewritePattern(MlirRewritePatternSet set)
GREP_PATTERNS: mlirFreezeRewritePattern, mlirFrozenRewritePatternSetDestroy
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Add DistinctObjectsTrait support to LocalAliasAnalysis
OLD_API: N/A (new functionality)
NEW_API: OpTrait::DistinctObjectsTrait, checkDistinctObjects
GREP_PATTERNS: DistinctObjectsTrait, checkDistinctObjects
---

---
CATEGORY: breaking
COMPONENT: cmake
SUMMARY: Improve gRPC finding to support package managers like Homebrew
OLD_API: find_package(gRPC CONFIG REQUIRED HINTS ${GRPC_INSTALL_PATH})
NEW_API: find_package(gRPC CONFIG HINTS ${GRPC_INSTALL_PATH})
GREP_PATTERNS: GRPC_INSTALL_PATH, find_package.*gRPC
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Refactor APFloat class hierarchy with proper encapsulation
OLD_API: struct APFloatBase
NEW_API: class APFloatBase with public/private sections
GREP_PATTERNS: APFloatBase, IEEEFloat, DoubleAPFloat
---

---
CATEGORY: breaking
COMPONENT: cmake
SUMMARY: Move -Wno-pass-failed flag handling to Clang-specific section
OLD_API: add_flag_if_supported("-Wno-pass-failed" NO_PASS_FAILED_FLAG)
NEW_API: append("-Wno-pass-failed" CMAKE_CXX_FLAGS) in Clang section
GREP_PATTERNS: Wno-pass-failed, NO_PASS_FAILED_FLAG
---