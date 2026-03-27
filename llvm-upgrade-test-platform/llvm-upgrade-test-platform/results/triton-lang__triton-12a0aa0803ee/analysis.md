# LLVM Changelog Analysis
**From:** 064f02dac0c8
**To:** 0a83e96f6616

## Breaking Changes

- **[mlir]** Add hash and equality functions to MLIR C API for modules and operations
  - Old: `N/A (new functionality)`
  - New: `mlirModuleEqual, mlirModuleHashValue, mlirOperationHashValue`
  - Grep patterns: mlirModuleEqual, mlirModuleHashValue, mlirOperationHashValue
- **[mlir]** Add mlirApplyPatternsAndFoldGreedilyWithOp function to C API rewrite interface
  - Old: `N/A (new functionality)`
  - New: `mlirApplyPatternsAndFoldGreedilyWithOp`
  - Grep patterns: mlirApplyPatternsAndFoldGreedilyWithOp
- **[mlir]** Fix ViewLikeOpInterface handling in LocalAliasAnalysis to check result equality
  - Old: `collectUnderlyingAddressValues(view.getViewSource(), maxDepth, visited, output)`
  - New: `if (result == view.getViewDest()) collectUnderlyingAddressValues(view.getViewSource(), maxDepth, visited, output)`
  - Grep patterns: ViewLikeOpInterface, getViewSource, getViewDest
- **[mlir]** Add OperationSupport.h include to DeadCodeAnalysis
  - Old: `N/A (missing include)`
  - New: `#include "mlir/IR/OperationSupport.h"`
  - Grep patterns: OperationSupport.h, DeadCodeAnalysis
- **[llvm]** Remove deprecated APFloat conversion methods
  - Old: `convertFromSignExtendedInteger, convertFromZeroExtendedInteger, getExactInverse`
  - New: `convertFromUnsignedParts (for some cases)`
  - Grep patterns: convertFromSignExtendedInteger, convertFromZeroExtendedInteger, getExactInverse
- **[cmake]** Add CMake policy CMP0182 for AIX shared library archives
  - Old: `N/A (new policy)`
  - New: `cmake_policy(SET CMP0182 NEW)`
  - Grep patterns: CMP0182, AIX
- **[cmake]** Fix CMake string comparison syntax for system name checks
  - Old: `${CMAKE_SYSTEM_NAME} MATCHES "AIX"`
  - New: `"${CMAKE_SYSTEM_NAME}" MATCHES "AIX"`
  - Grep patterns: CMAKE_SYSTEM_NAME, MATCHES, STREQUAL
- **[cmake]** Add RISC-V big-endian support to config.guess
  - Old: `riscv32:Linux:*:* | riscv64:Linux:*:`
  - New: `riscv32:Linux:*:* | riscv64:Linux:*:* | riscv32be:Linux:*:* | riscv64be:Linux:*:`
  - Grep patterns: riscv32be, riscv64be, config.guess

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Add hash and equality functions to MLIR C API for modules and operations
OLD_API: N/A (new functionality)
NEW_API: mlirModuleEqual, mlirModuleHashValue, mlirOperationHashValue
GREP_PATTERNS: mlirModuleEqual, mlirModuleHashValue, mlirOperationHashValue
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Add mlirApplyPatternsAndFoldGreedilyWithOp function to C API rewrite interface
OLD_API: N/A (new functionality)
NEW_API: mlirApplyPatternsAndFoldGreedilyWithOp
GREP_PATTERNS: mlirApplyPatternsAndFoldGreedilyWithOp
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Fix ViewLikeOpInterface handling in LocalAliasAnalysis to check result equality
OLD_API: collectUnderlyingAddressValues(view.getViewSource(), maxDepth, visited, output)
NEW_API: if (result == view.getViewDest()) collectUnderlyingAddressValues(view.getViewSource(), maxDepth, visited, output)
GREP_PATTERNS: ViewLikeOpInterface, getViewSource, getViewDest
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Add OperationSupport.h include to DeadCodeAnalysis
OLD_API: N/A (missing include)
NEW_API: #include "mlir/IR/OperationSupport.h"
GREP_PATTERNS: OperationSupport.h, DeadCodeAnalysis
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Remove deprecated APFloat conversion methods
OLD_API: convertFromSignExtendedInteger, convertFromZeroExtendedInteger, getExactInverse
NEW_API: convertFromUnsignedParts (for some cases)
GREP_PATTERNS: convertFromSignExtendedInteger, convertFromZeroExtendedInteger, getExactInverse
---

---
CATEGORY: breaking
COMPONENT: cmake
SUMMARY: Add CMake policy CMP0182 for AIX shared library archives
OLD_API: N/A (new policy)
NEW_API: cmake_policy(SET CMP0182 NEW)
GREP_PATTERNS: CMP0182, AIX
---

---
CATEGORY: breaking
COMPONENT: cmake
SUMMARY: Fix CMake string comparison syntax for system name checks
OLD_API: ${CMAKE_SYSTEM_NAME} MATCHES "AIX"
NEW_API: "${CMAKE_SYSTEM_NAME}" MATCHES "AIX"
GREP_PATTERNS: CMAKE_SYSTEM_NAME, MATCHES, STREQUAL
---

---
CATEGORY: breaking
COMPONENT: cmake
SUMMARY: Add RISC-V big-endian support to config.guess
OLD_API: riscv32:Linux:*:* | riscv64:Linux:*:*
NEW_API: riscv32:Linux:*:* | riscv64:Linux:*:* | riscv32be:Linux:*:* | riscv64be:Linux:*:*
GREP_PATTERNS: riscv32be, riscv64be, config.guess
---