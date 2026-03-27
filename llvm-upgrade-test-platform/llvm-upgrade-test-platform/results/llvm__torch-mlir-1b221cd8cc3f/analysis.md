# LLVM Changelog Analysis
**From:** bb1f220d534b
**To:** 3ca2a5fc0b84

## Breaking Changes

- **[mlir]** MLIR C API adds attribute name getter functions
  - Old: `No equivalent function`
  - New: `mlirAffineMapAttrGetName, mlirArrayAttrGetName, mlirDictionaryAttrGetName, mlirFloatAttrGetName`
  - Grep patterns: mlirAffineMapAttrGetName, mlirArrayAttrGetName, mlirDictionaryAttrGetName, mlirFloatAttrGetName
- **[mlir]** RegionBranchOpInterface getSuccessorInputs method signature change
  - Old: `initialSuccessor.getSuccessorInputs()`
  - New: `branch.getSuccessorInputs(initialSuccessor)`
  - Grep patterns: getSuccessorInputs, RegionBranchOpInterface
- **[mlir]** RegionSuccessor constructor change for parent operation
  - Old: `RegionSuccessor(op, op->getResults())`
  - New: `RegionSuccessor::parent()`
  - Grep patterns: RegionSuccessor::parent, RegionSuccessor(
- **[llvm]** LLVM version number incremented from 22 to 23
  - Old: `LLVM_VERSION_MAJOR 22`
  - New: `LLVM_VERSION_MAJOR 23`
  - Grep patterns: LLVM_VERSION_MAJOR, set(LLVM_VERSION_MAJOR
- **[llvm]** APFloat adds arbitrary floating-point format validation
  - Old: `No equivalent function`
  - New: `APFloat::isValidArbitraryFPFormat`
  - Grep patterns: isValidArbitraryFPFormat, llvm.convert.to.arbitrary.fp
- **[llvm]** New floating-point nonfinite behavior and NaN encoding enums
  - Old: `No equivalent enums`
  - New: `fltNonfiniteBehavior, fltNanEncoding`
  - Grep patterns: fltNonfiniteBehavior, fltNanEncoding, IEEE754, NanOnly, FiniteOnly
- **[llvm]** CMake RTTI and exception handling flags refactored into variables
  - Old: `Inline compiler flags in CMake`
  - New: `LLVM_CXXFLAGS_RTTI_DISABLE, LLVM_CXXFLAGS_EH_DISABLE variables`
  - Grep patterns: LLVM_CXXFLAGS_RTTI_DISABLE, LLVM_CXXFLAGS_EH_DISABLE, -fno-rtti, -fno-exceptions

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MLIR C API adds attribute name getter functions
OLD_API: No equivalent function
NEW_API: mlirAffineMapAttrGetName, mlirArrayAttrGetName, mlirDictionaryAttrGetName, mlirFloatAttrGetName
GREP_PATTERNS: mlirAffineMapAttrGetName, mlirArrayAttrGetName, mlirDictionaryAttrGetName, mlirFloatAttrGetName
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: RegionBranchOpInterface getSuccessorInputs method signature change
OLD_API: initialSuccessor.getSuccessorInputs()
NEW_API: branch.getSuccessorInputs(initialSuccessor)
GREP_PATTERNS: getSuccessorInputs, RegionBranchOpInterface
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: RegionSuccessor constructor change for parent operation
OLD_API: RegionSuccessor(op, op->getResults())
NEW_API: RegionSuccessor::parent()
GREP_PATTERNS: RegionSuccessor::parent, RegionSuccessor(
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: LLVM version number incremented from 22 to 23
OLD_API: LLVM_VERSION_MAJOR 22
NEW_API: LLVM_VERSION_MAJOR 23
GREP_PATTERNS: LLVM_VERSION_MAJOR, set(LLVM_VERSION_MAJOR
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APFloat adds arbitrary floating-point format validation
OLD_API: No equivalent function
NEW_API: APFloat::isValidArbitraryFPFormat
GREP_PATTERNS: isValidArbitraryFPFormat, llvm.convert.to.arbitrary.fp
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: New floating-point nonfinite behavior and NaN encoding enums
OLD_API: No equivalent enums
NEW_API: fltNonfiniteBehavior, fltNanEncoding
GREP_PATTERNS: fltNonfiniteBehavior, fltNanEncoding, IEEE754, NanOnly, FiniteOnly
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: CMake RTTI and exception handling flags refactored into variables
OLD_API: Inline compiler flags in CMake
NEW_API: LLVM_CXXFLAGS_RTTI_DISABLE, LLVM_CXXFLAGS_EH_DISABLE variables
GREP_PATTERNS: LLVM_CXXFLAGS_RTTI_DISABLE, LLVM_CXXFLAGS_EH_DISABLE, -fno-rtti, -fno-exceptions
---