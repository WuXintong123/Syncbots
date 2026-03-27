# LLVM Changelog Analysis
**From:** ace1c838ca91
**To:** d9190f814166

## Breaking Changes

- **[mlir]** ImplicitLocOpBuilder moved from separate header to Builders.h
  - Old: `mlir/IR/ImplicitLocOpBuilder.h (standalone header)`
  - New: `mlir/IR/Builders.h (integrated into Builders.h)`
  - Grep patterns: ImplicitLocOpBuilder, #include "mlir/IR/ImplicitLocOpBuilder.h"
- **[mlir]** MemRefAccess constructor parameter renamed and default initialization added
  - Old: `explicit MemRefAccess(Operation *opInst)`
  - New: `explicit MemRefAccess(Operation *memOp), MemRefAccess() = default`
  - Grep patterns: MemRefAccess(Operation, opInst
- **[llvm]** memcpy calls now use std::memcpy in SmallVector
  - Old: `memcpy(reinterpret_cast<void *>(Dest), I, (E - I) * sizeof(T))`
  - New: `std::memcpy(reinterpret_cast<void *>(Dest), I, (E - I) * sizeof(T))`
  - Grep patterns: SmallVector.h, memcpy
- **[llvm]** StringTable API adds getCString method and operator[] delegates to it
  - Old: `constexpr StringRef operator[](Offset O) const`
  - New: `constexpr const char *getCString(Offset O) const, operator[] delegates to getCString`
  - Grep patterns: StringTable, getCString, operator[]
- **[llvm]** Instruction navigation methods getNextNonDebugInstruction and getPrevNonDebugInstruction signature changed
  - Old: `getNextNonDebugInstruction(bool SkipPseudoOp = false) const/non-const versions`
  - New: `(signature modified, check IR/Instruction.h for new form)`
  - Grep patterns: getNextNonDebugInstruction, getPrevNonDebugInstruction, SkipPseudoOp
- **[llvm]** RuntimeLibcallImplNames refactored to use StringTable
  - Old: `static const char *const LibCallImplNames[RTLIB::NumLibcallImpls]`
  - New: `static const char RuntimeLibcallImplNameTableStorage[], static const StringTable RuntimeLibcallImplNameTable, static const uint16_t RuntimeLibcallNameOffsetTable[]`
  - Grep patterns: LibCallImplNames, RuntimeLibcallImplNameTable, RuntimeLibcallNameOffsetTable
- **[llvm]** LLVM version bumped to 22.0.0
  - Old: `LLVM_VERSION_MAJOR 21`
  - New: `LLVM_VERSION_MAJOR 22`
  - Grep patterns: LLVM_VERSION_MAJOR, LLVMVersion.cmake
- **[llvm]** GCC compiler version requirement increased for uninitialized warning suppression
  - Old: `CMAKE_CXX_COMPILER_VERSION VERSION_LESS 12.0`
  - New: `CMAKE_CXX_COMPILER_VERSION VERSION_LESS 15.0`
  - Grep patterns: USE_NO_UNINITIALIZED, CMAKE_CXX_COMPILER_VERSION, config-ix.cmake
- **[mlir]** OpenMP dialect adds AlignClause and AllocatorClause
  - Old: `(clauses did not exist)`
  - New: `OpenMP_AlignClauseSkip, OpenMP_AllocatorClauseSkip with align and allocator attributes`
  - Grep patterns: OpenMP_AlignClauseSkip, OpenMP_AllocatorClauseSkip, OpenMPClauses.td
- **[mlir]** SPIRV ImageOps documentation updated for result type constraints
  - Old: `(documentation only change)`
  - New: `Result Type must be vector of four components with matching Sampled Type`
  - Grep patterns: SPIRVImageOps.td, image_operands
- **[mlir]** ControlFlowInterfaces documentation clarified for successor weights interpretation
  - Old: `sum of the weights (which cannot be zero)`
  - New: `interpreted as unsigned integers, number must match regions held by operation`
  - Grep patterns: ControlFlowInterfaces.td, weights

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ImplicitLocOpBuilder moved from separate header to Builders.h
OLD_API: mlir/IR/ImplicitLocOpBuilder.h (standalone header)
NEW_API: mlir/IR/Builders.h (integrated into Builders.h)
GREP_PATTERNS: ImplicitLocOpBuilder, #include "mlir/IR/ImplicitLocOpBuilder.h"
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRefAccess constructor parameter renamed and default initialization added
OLD_API: explicit MemRefAccess(Operation *opInst)
NEW_API: explicit MemRefAccess(Operation *memOp), MemRefAccess() = default
GREP_PATTERNS: MemRefAccess(Operation, opInst
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRefAccess now has explicit bool operator for validity checking
OLD_API: (no operator bool)
NEW_API: explicit operator bool() const { return !!memref; }
GREP_PATTERNS: MemRefAccess, operator bool
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ComplexToROCDLLibraryCalls pass added to conversion passes
OLD_API: (pass did not exist)
NEW_API: mlir/Conversion/ComplexToROCDLLibraryCalls/ComplexToROCDLLibraryCalls.h
GREP_PATTERNS: ComplexToROCDLLibraryCalls, populateComplexToROCDLLibraryCallsConversionPatterns
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: memcpy calls now use std::memcpy in SmallVector
OLD_API: memcpy(reinterpret_cast<void *>(Dest), I, (E - I) * sizeof(T))
NEW_API: std::memcpy(reinterpret_cast<void *>(Dest), I, (E - I) * sizeof(T))
GREP_PATTERNS: SmallVector.h, memcpy
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: StringTable API adds getCString method and operator[] delegates to it
OLD_API: constexpr StringRef operator[](Offset O) const
NEW_API: constexpr const char *getCString(Offset O) const, operator[] delegates to getCString
GREP_PATTERNS: StringTable, getCString, operator[]
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Instruction navigation methods getNextNonDebugInstruction and getPrevNonDebugInstruction signature changed
OLD_API: getNextNonDebugInstruction(bool SkipPseudoOp = false) const/non-const versions
NEW_API: (signature modified, check IR/Instruction.h for new form)
GREP_PATTERNS: getNextNonDebugInstruction, getPrevNonDebugInstruction, SkipPseudoOp
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: RuntimeLibcallImplNames refactored to use StringTable
OLD_API: static const char *const LibCallImplNames[RTLIB::NumLibcallImpls]
NEW_API: static const char RuntimeLibcallImplNameTableStorage[], static const StringTable RuntimeLibcallImplNameTable, static const uint16_t RuntimeLibcallNameOffsetTable[]
GREP_PATTERNS: LibCallImplNames, RuntimeLibcallImplNameTable, RuntimeLibcallNameOffsetTable
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: LLVM version bumped to 22.0.0
OLD_API: LLVM_VERSION_MAJOR 21
NEW_API: LLVM_VERSION_MAJOR 22
GREP_PATTERNS: LLVM_VERSION_MAJOR, LLVMVersion.cmake
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: GCC compiler version requirement increased for uninitialized warning suppression
OLD_API: CMAKE_CXX_COMPILER_VERSION VERSION_LESS 12.0
NEW_API: CMAKE_CXX_COMPILER_VERSION VERSION_LESS 15.0
GREP_PATTERNS: USE_NO_UNINITIALIZED, CMAKE_CXX_COMPILER_VERSION, config-ix.cmake
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenMP dialect adds AlignClause and AllocatorClause
OLD_API: (clauses did not exist)
NEW_API: OpenMP_AlignClauseSkip, OpenMP_AllocatorClauseSkip with align and allocator attributes
GREP_PATTERNS: OpenMP_AlignClauseSkip, OpenMP_AllocatorClauseSkip, OpenMPClauses.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV ImageOps documentation updated for result type constraints
OLD_API: (documentation only change)
NEW_API: Result Type must be vector of four components with matching Sampled Type
GREP_PATTERNS: SPIRVImageOps.td, image_operands
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ControlFlowInterfaces documentation clarified for successor weights interpretation
OLD_API: sum of the weights (which cannot be zero)
NEW_API: interpreted as unsigned integers, number must match regions held by operation
GREP_PATTERNS: ControlFlowInterfaces.td, successor, weights
---