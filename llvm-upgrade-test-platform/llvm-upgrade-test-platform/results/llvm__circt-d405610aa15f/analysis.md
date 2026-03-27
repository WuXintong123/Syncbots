# LLVM Changelog Analysis
**From:** 4913aee483b6
**To:** 580860e8b734

## Breaking Changes

- **[mlir]** Added hash and equality functions for MLIR modules and operations
  - Old: `N/A (new functionality)`
  - New: `mlirModuleEqual, mlirModuleHashValue, mlirOperationHashValue`
  - Grep patterns: mlirModuleEqual, mlirModuleHashValue, mlirOperationHashValue
- **[mlir]** Added mlirApplyPatternsAndFoldGreedilyWithOp function for operation-level pattern application
  - Old: `N/A (new functionality)`
  - New: `mlirApplyPatternsAndFoldGreedilyWithOp`
  - Grep patterns: mlirApplyPatternsAndFoldGreedilyWithOp
- **[mlir]** Added hasSymbolTable flag tracking in DeadCodeAnalysis for symbol table operations
  - Old: `N/A (internal change)`
  - New: `hasSymbolTable member variable`
  - Grep patterns: hasSymbolTable, OpTrait::SymbolTable
- **[llvm]** Deprecated APInt constructor with numWords parameter
  - Old: `APInt(unsigned numBits, unsigned numWords, const uint64_t bigVal[])`
  - New: `Use other APInt constructors`
  - Grep patterns: APInt.*numWords, APInt.*bigVal
- **[llvm]** Made find_prev_unset method const in BitVector
  - Old: `int find_prev_unset(unsigned PriorTo)`
  - New: `int find_prev_unset(unsigned PriorTo) const`
  - Grep patterns: find_prev_unset
- **[llvm]** Removed next_unset_in_word private method from BitVector
  - Old: `next_unset_in_word`
  - New: `N/A (removed)`
  - Grep patterns: next_unset_in_word
- **[llvm]** Added llvm-ml64 to LLVM toolchain tools list
  - Old: `N/A (new tool)`
  - New: `llvm-ml64`
  - Grep patterns: llvm-ml64
- **[llvm]** Added SKIP parameter to add_lit_testsuites CMake function
  - Old: `add_lit_testsuites without SKIP`
  - New: `add_lit_testsuites with SKIP parameter`
  - Grep patterns: add_lit_testsuites, SKIP
- **[llvm]** Fixed AIX system name detection in CMake host triple detection
  - Old: `CMAKE_SYSTEM_NAME STREQUAL AIX`
  - New: `CMAKE_SYSTEM_NAME STREQUAL "AIX"`
  - Grep patterns: CMAKE_SYSTEM_NAME.*AIX

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Added hash and equality functions for MLIR modules and operations
OLD_API: N/A (new functionality)
NEW_API: mlirModuleEqual, mlirModuleHashValue, mlirOperationHashValue
GREP_PATTERNS: mlirModuleEqual, mlirModuleHashValue, mlirOperationHashValue
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Added mlirApplyPatternsAndFoldGreedilyWithOp function for operation-level pattern application
OLD_API: N/A (new functionality)
NEW_API: mlirApplyPatternsAndFoldGreedilyWithOp
GREP_PATTERNS: mlirApplyPatternsAndFoldGreedilyWithOp
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Added hasSymbolTable flag tracking in DeadCodeAnalysis for symbol table operations
OLD_API: N/A (internal change)
NEW_API: hasSymbolTable member variable
GREP_PATTERNS: hasSymbolTable, OpTrait::SymbolTable
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Deprecated APInt constructor with numWords parameter
OLD_API: APInt(unsigned numBits, unsigned numWords, const uint64_t bigVal[])
NEW_API: Use other APInt constructors
GREP_PATTERNS: APInt.*numWords, APInt.*bigVal
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Made find_prev_unset method const in BitVector
OLD_API: int find_prev_unset(unsigned PriorTo)
NEW_API: int find_prev_unset(unsigned PriorTo) const
GREP_PATTERNS: find_prev_unset
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Removed next_unset_in_word private method from BitVector
OLD_API: next_unset_in_word
NEW_API: N/A (removed)
GREP_PATTERNS: next_unset_in_word
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Added llvm-ml64 to LLVM toolchain tools list
OLD_API: N/A (new tool)
NEW_API: llvm-ml64
GREP_PATTERNS: llvm-ml64
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Added SKIP parameter to add_lit_testsuites CMake function
OLD_API: add_lit_testsuites without SKIP
NEW_API: add_lit_testsuites with SKIP parameter
GREP_PATTERNS: add_lit_testsuites, SKIP
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Fixed AIX system name detection in CMake host triple detection
OLD_API: CMAKE_SYSTEM_NAME STREQUAL AIX
NEW_API: CMAKE_SYSTEM_NAME STREQUAL "AIX"
GREP_PATTERNS: CMAKE_SYSTEM_NAME.*AIX
---