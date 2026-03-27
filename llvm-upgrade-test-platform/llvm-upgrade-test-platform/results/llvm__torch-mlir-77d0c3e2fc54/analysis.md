# LLVM Changelog Analysis
**From:** 41f65666f637
**To:** 7bfdaa51f155

## Breaking Changes

- **[mlir]** Added new C API functions for LLVM dialect type IDs
  - Old: `N/A (new functionality)`
  - New: `mlirLLVMPointerTypeGetTypeID, mlirLLVMStructTypeGetTypeID`
  - Grep patterns: mlirLLVMPointerTypeGetTypeID, mlirLLVMStructTypeGetTypeID
- **[mlir]** Added new Linalg C API function for contraction dimensions inference from maps
  - Old: `N/A (new functionality)`
  - New: `mlirLinalgInferContractionDimensionsFromMaps`
  - Grep patterns: mlirLinalgInferContractionDimensionsFromMaps
- **[mlir]** Added AffineMap include to Linalg C API header
  - Old: `#include "mlir-c/Dialect/Linalg.h" (without AffineMap)`
  - New: `#include "mlir-c/AffineMap.h" required for Linalg.h`
  - Grep patterns: mlir-c/Dialect/Linalg.h, MlirAffineMap
- **[mlir]** Dense dataflow analysis visitBlock now calls visitBlockTransfer instead of direct join/meet
  - Old: `join(after, *getLatticeFor(...))`
  - New: `visitBlockTransfer(block, point, predecessor, before, after)`
  - Grep patterns: visitBlockTransfer, AbstractDenseForwardDataFlowAnalysis, AbstractDenseBackwardDataFlowAnalysis
- **[llvm]** APFloat typedef changed to using declaration
  - Old: `typedef int32_t ExponentType`
  - New: `using ExponentType = int32_t`
  - Grep patterns: typedef.*ExponentType, typedef.*IEEEFloat, typedef.*DoubleAPFloat
- **[llvm]** APFloat getExactInverse marked with LLVM_ABI
  - Old: `bool getExactInverse(APFloat *Inv) const`
  - New: `LLVM_ABI bool getExactInverse(APFloat *Inv) const`
  - Grep patterns: getExactInverse, LLVM_ABI.*getExactInverse
- **[llvm]** APInt typedef changed to using declaration
  - Old: `typedef uint64_t WordType`
  - New: `using WordType = uint64_t`
  - Grep patterns: typedef.*WordType, typedef uint64_t WordType
- **[cmake]** Added ALIAS target handling in export_executable_symbols
  - Old: `Direct target processing without alias check`
  - New: `get_target_property(aliased_lib ${lib} ALIASED_TARGET) check`
  - Grep patterns: ALIASED_TARGET, export_executable_symbols, get_target_property
- **[cmake]** Added set_unittest_link_flags function for LTO optimization control
  - Old: `Manual LTO flag setting for tests`
  - New: `set_unittest_link_flags(target_name)`
  - Grep patterns: set_unittest_link_flags, LLVM_UNITTEST_LINK_FLAGS, --lto-O0

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Added new C API functions for LLVM dialect type IDs
OLD_API: N/A (new functionality)
NEW_API: mlirLLVMPointerTypeGetTypeID, mlirLLVMStructTypeGetTypeID
GREP_PATTERNS: mlirLLVMPointerTypeGetTypeID, mlirLLVMStructTypeGetTypeID
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Added new Linalg C API function for contraction dimensions inference from maps
OLD_API: N/A (new functionality)
NEW_API: mlirLinalgInferContractionDimensionsFromMaps
GREP_PATTERNS: mlirLinalgInferContractionDimensionsFromMaps
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Added AffineMap include to Linalg C API header
OLD_API: #include "mlir-c/Dialect/Linalg.h" (without AffineMap)
NEW_API: #include "mlir-c/AffineMap.h" required for Linalg.h
GREP_PATTERNS: mlir-c/Dialect/Linalg.h, MlirAffineMap
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Dense dataflow analysis visitBlock now calls visitBlockTransfer instead of direct join/meet
OLD_API: join(after, *getLatticeFor(...))
NEW_API: visitBlockTransfer(block, point, predecessor, before, after)
GREP_PATTERNS: visitBlockTransfer, AbstractDenseForwardDataFlowAnalysis, AbstractDenseBackwardDataFlowAnalysis
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APFloat typedef changed to using declaration
OLD_API: typedef int32_t ExponentType
NEW_API: using ExponentType = int32_t
GREP_PATTERNS: typedef.*ExponentType, typedef.*IEEEFloat, typedef.*DoubleAPFloat
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APFloat getExactInverse marked with LLVM_ABI
OLD_API: bool getExactInverse(APFloat *Inv) const
NEW_API: LLVM_ABI bool getExactInverse(APFloat *Inv) const
GREP_PATTERNS: getExactInverse, LLVM_ABI.*getExactInverse
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APInt typedef changed to using declaration
OLD_API: typedef uint64_t WordType
NEW_API: using WordType = uint64_t
GREP_PATTERNS: typedef.*WordType, typedef uint64_t WordType
---

---
CATEGORY: breaking
COMPONENT: cmake
SUMMARY: Added ALIAS target handling in export_executable_symbols
OLD_API: Direct target processing without alias check
NEW_API: get_target_property(aliased_lib ${lib} ALIASED_TARGET) check
GREP_PATTERNS: ALIASED_TARGET, export_executable_symbols, get_target_property
---

---
CATEGORY: breaking
COMPONENT: cmake
SUMMARY: Added set_unittest_link_flags function for LTO optimization control
OLD_API: Manual LTO flag setting for tests
NEW_API: set_unittest_link_flags(target_name)
GREP_PATTERNS: set_unittest_link_flags, LLVM_UNITTEST_LINK_FLAGS, --lto-O0
---