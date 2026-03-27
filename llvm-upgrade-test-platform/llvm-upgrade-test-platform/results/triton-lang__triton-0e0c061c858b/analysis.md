# LLVM Changelog Analysis
**From:** 0a83e96f6616
**To:** 064f02dac0c8

## Breaking Changes

- **[mlir]** Removed MLIR C API module equality and hash functions
  - Old: `mlirModuleEqual, mlirModuleHashValue`
  - New: `(removed - no replacement)`
  - Grep patterns: mlirModuleEqual, mlirModuleHashValue
- **[mlir]** Removed MLIR C API operation hash function
  - Old: `mlirOperationHashValue`
  - New: `(removed - no replacement)`
  - Grep patterns: mlirOperationHashValue
- **[mlir]** Removed MLIR C API greedy rewrite pattern application with operation
  - Old: `mlirApplyPatternsAndFoldGreedilyWithOp`
  - New: `mlirApplyPatternsAndFoldGreedily`
  - Grep patterns: mlirApplyPatternsAndFoldGreedilyWithOp
- **[mlir]** Simplified ViewLikeOpInterface unwrapping logic in alias analysis
  - Old: `view.getViewDest() condition check`
  - New: `direct view.getViewSource() call`
  - Grep patterns: getViewDest, ViewLikeOpInterface
- **[llvm]** Added new APFloat conversion methods for integer types
  - Old: `convertFromAPInt (limited)`
  - New: `convertFromSignExtendedInteger, convertFromZeroExtendedInteger`
  - Grep patterns: convertFromSignExtendedInteger, convertFromZeroExtendedInteger
- **[llvm]** Added APFloat exact multiplicative inverse method
  - Old: `(new functionality)`
  - New: `getExactInverse`
  - Grep patterns: getExactInverse
- **[llvm]** Removed DoubleAPFloat unsigned parts conversion methods
  - Old: `convertFromUnsignedParts`
  - New: `(removed - use base APFloat methods)`
  - Grep patterns: convertFromUnsignedParts
- **[cmake]** Removed CMake policy CMP0182 for AIX shared library archives
  - Old: `cmake_policy(SET CMP0182 NEW)`
  - New: `(removed policy setting)`
  - Grep patterns: CMP0182
- **[cmake]** Fixed CMake system name string comparisons
  - Old: `"${CMAKE_SYSTEM_NAME}" MATCHES`
  - New: `${CMAKE_SYSTEM_NAME} MATCHES`
  - Grep patterns: "${CMAKE_SYSTEM_NAME}", CMAKE_SYSTEM_NAME

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Removed MLIR C API module equality and hash functions
OLD_API: mlirModuleEqual, mlirModuleHashValue
NEW_API: (removed - no replacement)
GREP_PATTERNS: mlirModuleEqual, mlirModuleHashValue
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Removed MLIR C API operation hash function
OLD_API: mlirOperationHashValue
NEW_API: (removed - no replacement)
GREP_PATTERNS: mlirOperationHashValue
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Removed MLIR C API greedy rewrite pattern application with operation
OLD_API: mlirApplyPatternsAndFoldGreedilyWithOp
NEW_API: mlirApplyPatternsAndFoldGreedily
GREP_PATTERNS: mlirApplyPatternsAndFoldGreedilyWithOp
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Simplified ViewLikeOpInterface unwrapping logic in alias analysis
OLD_API: view.getViewDest() condition check
NEW_API: direct view.getViewSource() call
GREP_PATTERNS: getViewDest, ViewLikeOpInterface
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Added new APFloat conversion methods for integer types
OLD_API: convertFromAPInt (limited)
NEW_API: convertFromSignExtendedInteger, convertFromZeroExtendedInteger
GREP_PATTERNS: convertFromSignExtendedInteger, convertFromZeroExtendedInteger
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Added APFloat exact multiplicative inverse method
OLD_API: (new functionality)
NEW_API: getExactInverse
GREP_PATTERNS: getExactInverse
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Removed DoubleAPFloat unsigned parts conversion methods
OLD_API: convertFromUnsignedParts
NEW_API: (removed - use base APFloat methods)
GREP_PATTERNS: convertFromUnsignedParts
---

---
CATEGORY: breaking
COMPONENT: cmake
SUMMARY: Removed CMake policy CMP0182 for AIX shared library archives
OLD_API: cmake_policy(SET CMP0182 NEW)
NEW_API: (removed policy setting)
GREP_PATTERNS: CMP0182
---

---
CATEGORY: breaking
COMPONENT: cmake
SUMMARY: Fixed CMake system name string comparisons
OLD_API: "${CMAKE_SYSTEM_NAME}" MATCHES
NEW_API: ${CMAKE_SYSTEM_NAME} MATCHES
GREP_PATTERNS: "${CMAKE_SYSTEM_NAME}", CMAKE_SYSTEM_NAME
---