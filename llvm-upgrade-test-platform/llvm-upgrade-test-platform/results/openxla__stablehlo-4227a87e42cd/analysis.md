# LLVM Changelog Analysis
**From:** 113f01aa82d0
**To:** 3a6b818132e3

## Breaking Changes

- **[mlir]** LLVM DICompileUnit C API adds splitDebugFilename parameter
  - Old: `mlirLLVMDICompileUnitAttrGet(ctx, id, sourceLanguage, file, producer, isOptimized, emissionKind, nameTableKind)`
  - New: `mlirLLVMDICompileUnitAttrGet(ctx, id, sourceLanguage, file, producer, isOptimized, emissionKind, nameTableKind, splitDebugFilename)`
  - Grep patterns: mlirLLVMDICompileUnitAttrGet
- **[mlir]** MLIR C API adds mlirOperationSetLocation function
  - Old: `N/A (new function)`
  - New: `mlirOperationSetLocation(op, loc)`
  - Grep patterns: mlirOperationSetLocation
- **[mlir]** MLIR Pass C API adds display mode enumeration for statistics
  - Old: `N/A (new enum)`
  - New: `MLIR_PASS_DISPLAY_MODE_LIST`
  - Grep patterns: MLIR_PASS_DISPLAY_MODE
- **[llvm]** AllocatorList methods marked const and nodiscard
  - Old: `bool empty(), size_t size()`
  - New: `[[nodiscard]] bool empty() const, [[nodiscard]] size_t size() const`
  - Grep patterns: AllocatorList::empty, AllocatorList::size
- **[llvm]** ArrayRef comparison operators with SmallVectorImpl made const
  - Old: `operator==(SmallVectorImpl<T> &LHS, ArrayRef<T> RHS)`
  - New: `operator==(const SmallVectorImpl<T> &LHS, ArrayRef<T> RHS)`
  - Grep patterns: SmallVectorImpl.*ArrayRef, operator==.*SmallVectorImpl
- **[llvm]** BitVector iterator adds retreat() method for bidirectional iteration
  - Old: `std::forward_iterator_tag`
  - New: `std::bidirectional_iterator_tag with retreat() method`
  - Grep patterns: const_set_bits_iterator_impl, BitVector.*iterator
- **[llvm]** CMake adds -Wno-pass-failed flag to disable pragma optimization warnings
  - Old: `N/A (new flag)`
  - New: `add_flag_if_supported("-Wno-pass-failed" NO_PASS_FAILED_FLAG)`
  - Grep patterns: Wno-pass-failed, NO_PASS_FAILED_FLAG
- **[llvm]** LLVM_BUILD_INSTRUMENTED cache variable adds CSIR and CSSPGO options
  - Old: `LLVM_BUILD_INSTRUMENTED "IR or Frontend"`
  - New: `LLVM_BUILD_INSTRUMENTED "IR, Frontend, CSIR, CSSPGO"`
  - Grep patterns: LLVM_BUILD_INSTRUMENTED, CSSPGO, CSIR
- **[mlir]** DataFlow analysis debug logging uses pointer dereference for program points
  - Old: `LDBG() << "point: " << point`
  - New: `LDBG() << "point: " << *point`
  - Grep patterns: LDBG.*point, DataFlow.*debug

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM DICompileUnit C API adds splitDebugFilename parameter
OLD_API: mlirLLVMDICompileUnitAttrGet(ctx, id, sourceLanguage, file, producer, isOptimized, emissionKind, nameTableKind)
NEW_API: mlirLLVMDICompileUnitAttrGet(ctx, id, sourceLanguage, file, producer, isOptimized, emissionKind, nameTableKind, splitDebugFilename)
GREP_PATTERNS: mlirLLVMDICompileUnitAttrGet
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MLIR C API adds mlirOperationSetLocation function
OLD_API: N/A (new function)
NEW_API: mlirOperationSetLocation(op, loc)
GREP_PATTERNS: mlirOperationSetLocation
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MLIR Pass C API adds display mode enumeration for statistics
OLD_API: N/A (new enum)
NEW_API: MLIR_PASS_DISPLAY_MODE_LIST
GREP_PATTERNS: MLIR_PASS_DISPLAY_MODE
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: AllocatorList methods marked const and nodiscard
OLD_API: bool empty(), size_t size()
NEW_API: [[nodiscard]] bool empty() const, [[nodiscard]] size_t size() const
GREP_PATTERNS: AllocatorList::empty, AllocatorList::size
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ArrayRef comparison operators with SmallVectorImpl made const
OLD_API: operator==(SmallVectorImpl<T> &LHS, ArrayRef<T> RHS)
NEW_API: operator==(const SmallVectorImpl<T> &LHS, ArrayRef<T> RHS)
GREP_PATTERNS: SmallVectorImpl.*ArrayRef, operator==.*SmallVectorImpl
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: BitVector iterator adds retreat() method for bidirectional iteration
OLD_API: std::forward_iterator_tag
NEW_API: std::bidirectional_iterator_tag with retreat() method
GREP_PATTERNS: const_set_bits_iterator_impl, BitVector.*iterator
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: CMake adds -Wno-pass-failed flag to disable pragma optimization warnings
OLD_API: N/A (new flag)
NEW_API: add_flag_if_supported("-Wno-pass-failed" NO_PASS_FAILED_FLAG)
GREP_PATTERNS: Wno-pass-failed, NO_PASS_FAILED_FLAG
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: LLVM_BUILD_INSTRUMENTED cache variable adds CSIR and CSSPGO options
OLD_API: LLVM_BUILD_INSTRUMENTED "IR or Frontend"
NEW_API: LLVM_BUILD_INSTRUMENTED "IR, Frontend, CSIR, CSSPGO"
GREP_PATTERNS: LLVM_BUILD_INSTRUMENTED, CSSPGO, CSIR
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DataFlow analysis debug logging uses pointer dereference for program points
OLD_API: LDBG() << "point: " << point
NEW_API: LDBG() << "point: " << *point
GREP_PATTERNS: LDBG.*point, DataFlow.*debug
---