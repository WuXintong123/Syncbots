# LLVM Changelog Analysis
**From:** 1506ba95d7c3
**To:** e56384ff540e

## Breaking Changes

- **[mlir]** Added DataFlow utility functions header with loadBaselineAnalyses helper
  - Old: `Manual loading of DeadCodeAnalysis and SparseConstantPropagation`
  - New: `dataflow::loadBaselineAnalyses(solver)`
  - Grep patterns: solver.load<dataflow::DeadCodeAnalysis>, solver.load<dataflow::SparseConstantPropagation>
- **[mlir]** Enhanced DeadCodeAnalysis with debug logging and tracing
  - Old: `DeadCodeAnalysis without debug output`
  - New: `DeadCodeAnalysis with LLVM_DEBUG and LDBG macros`
  - Grep patterns: DeadCodeAnalysis, dead-code-analysis
- **[llvm]** Simplified PointerIntPair updateInt implementation
  - Old: `IntWord intermediate variable in updateInt`
  - New: `Direct Int parameter usage in updateInt`
  - Grep patterns: PointerIntPair, updateInt, IntWord
- **[llvm]** Changed HashRecognize PolynomialInfo LHS from const Value* to Value
  - Old: `const Value *LHS`
  - New: `Value *LHS`
  - Grep patterns: PolynomialInfo, const Value *LHS
- **[llvm]** Added SYS_IOCTL_H detection to CMake configuration
  - Old: `No HAVE_SYS_IOCTL_H configuration`
  - New: `HAVE_SYS_IOCTL_H set based on platform`
  - Grep patterns: HAVE_SYS_IOCTL_H, sys/ioctl.h
- **[llvm]** Added BINARY_DIR parameter to add_lit_testsuites CMake function
  - Old: `add_lit_testsuites without BINARY_DIR option`
  - New: `add_lit_testsuites with optional BINARY_DIR parameter`
  - Grep patterns: add_lit_testsuites, BINARY_DIR, cmake_parse_arguments

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Added DataFlow utility functions header with loadBaselineAnalyses helper
OLD_API: Manual loading of DeadCodeAnalysis and SparseConstantPropagation
NEW_API: dataflow::loadBaselineAnalyses(solver)
GREP_PATTERNS: solver.load<dataflow::DeadCodeAnalysis>, solver.load<dataflow::SparseConstantPropagation>
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Enhanced DeadCodeAnalysis with debug logging and tracing
OLD_API: DeadCodeAnalysis without debug output
NEW_API: DeadCodeAnalysis with LLVM_DEBUG and LDBG macros
GREP_PATTERNS: DeadCodeAnalysis, dead-code-analysis
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Simplified PointerIntPair updateInt implementation
OLD_API: IntWord intermediate variable in updateInt
NEW_API: Direct Int parameter usage in updateInt
GREP_PATTERNS: PointerIntPair, updateInt, IntWord
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Changed HashRecognize PolynomialInfo LHS from const Value* to Value*
OLD_API: const Value *LHS
NEW_API: Value *LHS
GREP_PATTERNS: PolynomialInfo, const Value *LHS
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Added SYS_IOCTL_H detection to CMake configuration
OLD_API: No HAVE_SYS_IOCTL_H configuration
NEW_API: HAVE_SYS_IOCTL_H set based on platform
GREP_PATTERNS: HAVE_SYS_IOCTL_H, sys/ioctl.h
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Added BINARY_DIR parameter to add_lit_testsuites CMake function
OLD_API: add_lit_testsuites without BINARY_DIR option
NEW_API: add_lit_testsuites with optional BINARY_DIR parameter
GREP_PATTERNS: add_lit_testsuites, BINARY_DIR, cmake_parse_arguments
---