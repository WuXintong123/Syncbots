# LLVM Changelog Analysis
**From:** fc44a4fcd3c5
**To:** cb2f0d0a5f14

## Breaking Changes

- **[mlir]** UnrankedMemRefDescriptor computeSizes function signature simplified
  - Old: `UnrankedMemRefDescriptor::computeSizes(builder, loc, typeConverter, values, addressSpaces, sizes)`
  - New: `UnrankedMemRefDescriptor::computeSize(builder, loc, typeConverter, desc, addressSpace)`
  - Grep patterns: computeSizes, UnrankedMemRefDescriptor::computeSizes
- **[llvm]** APFloat getExactLog2 method removed
  - Old: `apfloat.getExactLog2()`
  - New: `apfloat.getExactLog2Abs() (with sign check)`
  - Grep patterns: getExactLog2, APFloat::getExactLog2
- **[llvm]** CMake stdlib detection improved with include file checks
  - Old: `CXX_COMPILER_SUPPORTS_STDLIB AND CXX_LINKER_SUPPORTS_STDLIB`
  - New: `CXX_COMPILER_SUPPORTS_STDLIB AND CXX_LINKER_SUPPORTS_STDLIB AND CXX_COMPILER_SUPPORTS_STDLIB_CHRONO`
  - Grep patterns: CXX_COMPILER_SUPPORTS_STDLIB, HandleLLVMStdlib
- **[llvm]** LLVM_ENABLE_LIBCXX config variable added to LLVMConfig.cmake
  - Old: `(variable not available)`
  - New: `LLVM_ENABLE_LIBCXX`
  - Grep patterns: LLVM_ENABLE_LIBCXX, LLVMConfig.cmake
- **[mlir]** Python bindings TracebackLoc class added to Globals
  - Old: `(functionality not available)`
  - New: `PyGlobals::TracebackLoc`
  - Grep patterns: TracebackLoc, locTracebacksEnabled

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: UnrankedMemRefDescriptor computeSizes function signature simplified
OLD_API: UnrankedMemRefDescriptor::computeSizes(builder, loc, typeConverter, values, addressSpaces, sizes)
NEW_API: UnrankedMemRefDescriptor::computeSize(builder, loc, typeConverter, desc, addressSpace)
GREP_PATTERNS: computeSizes, UnrankedMemRefDescriptor::computeSizes
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APFloat getExactLog2 method removed
OLD_API: apfloat.getExactLog2()
NEW_API: apfloat.getExactLog2Abs() (with sign check)
GREP_PATTERNS: getExactLog2, APFloat::getExactLog2
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: CMake stdlib detection improved with include file checks
OLD_API: CXX_COMPILER_SUPPORTS_STDLIB AND CXX_LINKER_SUPPORTS_STDLIB
NEW_API: CXX_COMPILER_SUPPORTS_STDLIB AND CXX_LINKER_SUPPORTS_STDLIB AND CXX_COMPILER_SUPPORTS_STDLIB_CHRONO
GREP_PATTERNS: CXX_COMPILER_SUPPORTS_STDLIB, HandleLLVMStdlib
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: LLVM_ENABLE_LIBCXX config variable added to LLVMConfig.cmake
OLD_API: (variable not available)
NEW_API: LLVM_ENABLE_LIBCXX
GREP_PATTERNS: LLVM_ENABLE_LIBCXX, LLVMConfig.cmake
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Python bindings TracebackLoc class added to Globals
OLD_API: (functionality not available)
NEW_API: PyGlobals::TracebackLoc
GREP_PATTERNS: TracebackLoc, locTracebacksEnabled
---