# LLVM Changelog Analysis
**From:** e700f157026b
**To:** c2ddaaa4255c

## Breaking Changes

- **[mlir]** Added new C API function for inferring contraction dimensions from affine maps
  - Old: `N/A`
  - New: `mlirLinalgInferContractionDimensionsFromMaps`
  - Grep patterns: mlirLinalgInferContractionDimensions
- **[mlir]** Removed template specialization for lattice meet method in sparse analysis
  - Old: `template <typename VT, std::enable_if_t<lattice_has_meet<VT>::value> * = nullptr> ChangeResult meet(const VT &rhs)`
  - New: `template <typename VT> ChangeResult meet(const VT &rhs)`
  - Grep patterns: lattice_has_meet, enable_if_t.*lattice_has_meet
- **[mlir]** Replaced std::transform with llvm::transform in constraint analysis
  - Old: `std::transform`
  - New: `llvm::transform`
  - Grep patterns: std::transform.*std::negate, std::transform.*begin.*end
- **[llvm]** Added LLVM_ABI annotation to APFloat getExactInverse method
  - Old: `bool getExactInverse(APFloat *Inv) const`
  - New: `LLVM_ABI bool getExactInverse(APFloat *Inv) const`
  - Grep patterns: getExactInverse
- **[llvm]** Removed memory header include from ArrayRef
  - Old: `#include <memory>`
  - New: `N/A`
  - Grep patterns: #include <memory>
- **[llvm]** Removed utility header include from BitmaskEnum
  - Old: `#include <utility>`
  - New: `N/A`
  - Grep patterns: #include <utility>
- **[llvm]** Removed type_traits header include from ConcurrentHashtable
  - Old: `#include <type_traits>`
  - New: `N/A`
  - Grep patterns: #include <type_traits>
- **[cmake]** Added support for ALIAS targets in export_executable_symbols
  - Old: `N/A`
  - New: `get_target_property(aliased_lib ${lib} ALIASED_TARGET)`
  - Grep patterns: ALIASED_TARGET, export_executable_symbols
- **[cmake]** Added default_gtest target support in add_unittest
  - Old: `target_link_libraries(${test_name} PRIVATE llvm_gtest_main llvm_gtest ${LLVM_PTHREAD_LIB})`
  - New: `target_link_libraries(${test_name} PRIVATE default_gtest_main default_gtest ${LLVM_PTHREAD_LIB})`
  - Grep patterns: llvm_gtest_main, default_gtest_main, add_unittest

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Added new C API function for inferring contraction dimensions from affine maps
OLD_API: N/A
NEW_API: mlirLinalgInferContractionDimensionsFromMaps
GREP_PATTERNS: mlirLinalgInferContractionDimensions
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Removed template specialization for lattice meet method in sparse analysis
OLD_API: template <typename VT, std::enable_if_t<lattice_has_meet<VT>::value> * = nullptr> ChangeResult meet(const VT &rhs)
NEW_API: template <typename VT> ChangeResult meet(const VT &rhs)
GREP_PATTERNS: lattice_has_meet, enable_if_t.*lattice_has_meet
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Replaced std::transform with llvm::transform in constraint analysis
OLD_API: std::transform
NEW_API: llvm::transform
GREP_PATTERNS: std::transform.*std::negate, std::transform.*begin.*end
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
SUMMARY: Removed memory header include from ArrayRef
OLD_API: #include <memory>
NEW_API: N/A
GREP_PATTERNS: #include <memory>
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Removed utility header include from BitmaskEnum
OLD_API: #include <utility>
NEW_API: N/A
GREP_PATTERNS: #include <utility>
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Removed type_traits header include from ConcurrentHashtable
OLD_API: #include <type_traits>
NEW_API: N/A
GREP_PATTERNS: #include <type_traits>
---

---
CATEGORY: breaking
COMPONENT: cmake
SUMMARY: Added support for ALIAS targets in export_executable_symbols
OLD_API: N/A
NEW_API: get_target_property(aliased_lib ${lib} ALIASED_TARGET)
GREP_PATTERNS: ALIASED_TARGET, export_executable_symbols
---

---
CATEGORY: breaking
COMPONENT: cmake
SUMMARY: Added default_gtest target support in add_unittest
OLD_API: target_link_libraries(${test_name} PRIVATE llvm_gtest_main llvm_gtest ${LLVM_PTHREAD_LIB})
NEW_API: target_link_libraries(${test_name} PRIVATE default_gtest_main default_gtest ${LLVM_PTHREAD_LIB})
GREP_PATTERNS: llvm_gtest_main, default_gtest_main, add_unittest
---