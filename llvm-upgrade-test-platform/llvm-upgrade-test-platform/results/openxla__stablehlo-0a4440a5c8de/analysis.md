# LLVM Changelog Analysis
**From:** cb2f0d0a5f14
**To:** 113f01aa82d0

## Breaking Changes

- **[mlir]** Add mlirExecutionEngineInitialize function to C API
  - Old: `N/A (new function)`
  - New: `mlirExecutionEngineInitialize`
  - Grep patterns: mlirExecutionEngineCreate, ExecutionEngine
- **[mlir]** Add mlirModuleEqual and mlirModuleHashValue functions to C API
  - Old: `N/A (new functions)`
  - New: `mlirModuleEqual, mlirModuleHashValue`
  - Grep patterns: mlirModule, MlirModule
- **[mlir]** Fix ViewLikeOpInterface handling in LocalAliasAnalysis
  - Old: `collectUnderlyingAddressValues(view.getViewSource())`
  - New: `if (result == view.getViewDest()) collectUnderlyingAddressValues(view.getViewSource())`
  - Grep patterns: ViewLikeOpInterface, collectUnderlyingAddressValues, getViewSource
- **[mlir]** Add operation support and scope exit to DeadCodeAnalysis
  - Old: `N/A (new includes)`
  - New: `#include "mlir/IR/OperationSupport.h", #include "llvm/ADT/ScopeExit.h"`
  - Grep patterns: DeadCodeAnalysis, OperationSupport, ScopeExit
- **[llvm]** Remove APFloat exact inverse and integer conversion methods
  - Old: `getExactInverse, convertFromSignExtendedInteger, convertFromZeroExtendedInteger`
  - New: `N/A (methods removed)`
  - Grep patterns: getExactInverse, convertFromSignExtendedInteger, convertFromZeroExtendedInteger
- **[llvm]** Add convertFromUnsignedParts method to DoubleAPFloat
  - Old: `N/A (new method)`
  - New: `convertFromUnsignedParts`
  - Grep patterns: DoubleAPFloat, convertFromUnsignedParts
- **[cmake]** Add CMake policy CMP0182 for AIX shared library archives
  - Old: `N/A (new policy)`
  - New: `cmake_policy(SET CMP0182 NEW)`
  - Grep patterns: CMP0182, AIX
- **[cmake]** Fix CMake string comparison syntax for system names
  - Old: `${CMAKE_SYSTEM_NAME} MATCHES "AIX"`
  - New: `"${CMAKE_SYSTEM_NAME}" MATCHES "AIX"`
  - Grep patterns: CMAKE_SYSTEM_NAME, MATCHES, STREQUAL
- **[llvm]** Add RISC-V big-endian support to config.guess
  - Old: `riscv32:Linux:*:* | riscv64:Linux:*:`
  - New: `riscv32:Linux:*:* | riscv64:Linux:*:* | riscv32be:Linux:*:* | riscv64be:Linux:*:`
  - Grep patterns: riscv32, riscv64, riscv32be, riscv64be

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Add mlirExecutionEngineInitialize function to C API
OLD_API: N/A (new function)
NEW_API: mlirExecutionEngineInitialize
GREP_PATTERNS: mlirExecutionEngineCreate, ExecutionEngine
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Add mlirModuleEqual and mlirModuleHashValue functions to C API
OLD_API: N/A (new functions)
NEW_API: mlirModuleEqual, mlirModuleHashValue
GREP_PATTERNS: mlirModule, MlirModule
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Fix ViewLikeOpInterface handling in LocalAliasAnalysis
OLD_API: collectUnderlyingAddressValues(view.getViewSource())
NEW_API: if (result == view.getViewDest()) collectUnderlyingAddressValues(view.getViewSource())
GREP_PATTERNS: ViewLikeOpInterface, collectUnderlyingAddressValues, getViewSource
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Add operation support and scope exit to DeadCodeAnalysis
OLD_API: N/A (new includes)
NEW_API: #include "mlir/IR/OperationSupport.h", #include "llvm/ADT/ScopeExit.h"
GREP_PATTERNS: DeadCodeAnalysis, OperationSupport, ScopeExit
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Remove APFloat exact inverse and integer conversion methods
OLD_API: getExactInverse, convertFromSignExtendedInteger, convertFromZeroExtendedInteger
NEW_API: N/A (methods removed)
GREP_PATTERNS: getExactInverse, convertFromSignExtendedInteger, convertFromZeroExtendedInteger
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Add convertFromUnsignedParts method to DoubleAPFloat
OLD_API: N/A (new method)
NEW_API: convertFromUnsignedParts
GREP_PATTERNS: DoubleAPFloat, convertFromUnsignedParts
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
SUMMARY: Fix CMake string comparison syntax for system names
OLD_API: ${CMAKE_SYSTEM_NAME} MATCHES "AIX"
NEW_API: "${CMAKE_SYSTEM_NAME}" MATCHES "AIX"
GREP_PATTERNS: CMAKE_SYSTEM_NAME, MATCHES, STREQUAL
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Add RISC-V big-endian support to config.guess
OLD_API: riscv32:Linux:*:* | riscv64:Linux:*:*
NEW_API: riscv32:Linux:*:* | riscv64:Linux:*:* | riscv32be:Linux:*:* | riscv64be:Linux:*:*
GREP_PATTERNS: riscv32, riscv64, riscv32be, riscv64be
---