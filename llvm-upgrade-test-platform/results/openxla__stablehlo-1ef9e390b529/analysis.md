# LLVM Changelog Analysis
**From:** 2bc22ea02edd
**To:** 0c2701fe7fa0

## Breaking Changes

- **[mlir]** Added TypeID getters for LLVM dialect pointer and struct types
  - Old: `N/A (new functionality)`
  - New: `mlirLLVMPointerTypeGetTypeID, mlirLLVMStructTypeGetTypeID`
  - Grep patterns: mlirLLVMPointerTypeGetTypeID, mlirLLVMStructTypeGetTypeID
- **[mlir]** Added Linalg contraction dimension inference from affine maps
  - Old: `N/A (new functionality)`
  - New: `mlirLinalgInferContractionDimensionsFromMaps`
  - Grep patterns: mlirLinalgInferContractionDimensionsFromMaps
- **[llvm]** Added LLVM_ABI annotation to APFloat getExactInverse method
  - Old: `bool getExactInverse(APFloat *Inv) const`
  - New: `LLVM_ABI bool getExactInverse(APFloat *Inv) const`
  - Grep patterns: getExactInverse
- **[llvm]** Added carry-less multiply operations to APInt
  - Old: `N/A (new functionality)`
  - New: `APIntOps::clmul, APIntOps::clmulr, APIntOps::clmulh`
  - Grep patterns: clmul, clmulr, clmulh
- **[cmake]** Fixed alias target handling in export_executable_symbols
  - Old: `N/A (bug fix)`
  - New: `get_target_property(aliased_lib ${lib} ALIASED_TARGET)`
  - Grep patterns: ALIASED_TARGET, export_executable_symbols
- **[cmake]** Added default_gtest target support for unittest linking
  - Old: `target_link_libraries(${test_name} PRIVATE llvm_gtest_main llvm_gtest)`
  - New: `target_link_libraries(${test_name} PRIVATE default_gtest_main default_gtest)`
  - Grep patterns: default_gtest, llvm_gtest_main
- **[mlir]** Replaced std::transform with llvm::transform in FlatLinearValueConstraints
  - Old: `std::transform(lb.begin(), lb.end(), lb.begin(), std::negate<int64_t>())`
  - New: `llvm::transform(lb, lb.begin(), std::negate<int64_t>())`
  - Grep patterns: std::transform, llvm::transform, std::negate

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Added TypeID getters for LLVM dialect pointer and struct types
OLD_API: N/A (new functionality)
NEW_API: mlirLLVMPointerTypeGetTypeID, mlirLLVMStructTypeGetTypeID
GREP_PATTERNS: mlirLLVMPointerTypeGetTypeID, mlirLLVMStructTypeGetTypeID
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Added Linalg contraction dimension inference from affine maps
OLD_API: N/A (new functionality)
NEW_API: mlirLinalgInferContractionDimensionsFromMaps
GREP_PATTERNS: mlirLinalgInferContractionDimensionsFromMaps
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Added LLVM_ABI annotation to APFloat getExactInverse method
OLD_API: bool getExactInverse(APFloat *Inv) const
NEW_API: LLVM_ABI bool getExactInverse(APFloat *Inv) const
GREP_PATTERNS: getExactInverse
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Added carry-less multiply operations to APInt
OLD_API: N/A (new functionality)
NEW_API: APIntOps::clmul, APIntOps::clmulr, APIntOps::clmulh
GREP_PATTERNS: clmul, clmulr, clmulh
---

---
CATEGORY: breaking
COMPONENT: cmake
SUMMARY: Fixed alias target handling in export_executable_symbols
OLD_API: N/A (bug fix)
NEW_API: get_target_property(aliased_lib ${lib} ALIASED_TARGET)
GREP_PATTERNS: ALIASED_TARGET, export_executable_symbols
---

---
CATEGORY: breaking
COMPONENT: cmake
SUMMARY: Added default_gtest target support for unittest linking
OLD_API: target_link_libraries(${test_name} PRIVATE llvm_gtest_main llvm_gtest)
NEW_API: target_link_libraries(${test_name} PRIVATE default_gtest_main default_gtest)
GREP_PATTERNS: default_gtest, llvm_gtest_main
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Replaced std::transform with llvm::transform in FlatLinearValueConstraints
OLD_API: std::transform(lb.begin(), lb.end(), lb.begin(), std::negate<int64_t>())
NEW_API: llvm::transform(lb, lb.begin(), std::negate<int64_t>())
GREP_PATTERNS: std::transform, llvm::transform, std::negate
---