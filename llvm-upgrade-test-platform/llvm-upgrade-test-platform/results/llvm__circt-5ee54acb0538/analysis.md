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
- **[llvm]** GCC minimum version requirement increased from 12.0 to 15.0
  - Old: `CMAKE_CXX_COMPILER_VERSION VERSION_LESS 12.0`
  - New: `CMAKE_CXX_COMPILER_VERSION VERSION_LESS 15.0`
  - Grep patterns: config-ix.cmake, VERSION_LESS
- **[llvm]** LLVM version bumped to 22.0.0
  - Old: `LLVM_VERSION_MAJOR 21`
  - New: `LLVM_VERSION_MAJOR 22`
  - Grep patterns: LLVMVersion.cmake, LLVM_VERSION_MAJOR
- **[mlir]** OpenMP dialect adds AlignClause and AllocatorClause
  - Old: `(clauses did not exist)`
  - New: `class OpenMP_AlignClauseSkip, class OpenMP_AllocatorClauseSkip`
  - Grep patterns: OpenMPClauses.td, AlignClause, AllocatorClause
- **[mlir]** SPIRV ImageOps documentation and attributes updated for image operands
  - Old: `(old image operand handling)`
  - New: `OptionalAttr<SPIRV_ImageOperandsAttr>:$image_operands`
  - Grep patterns: SPIRVImageOps.td, image_operands, ImageOperandsAttr
- **[mlir]** ControlFlowInterfaces documentation updated for successor weights interpretation
  - Old: `sum of the weights (which cannot be zero)`
  - New: `interpreted as unsigned integers, number must match number of regions`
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
SUMMARY: GCC minimum version requirement increased from 12.0 to 15.0
OLD_API: CMAKE_CXX_COMPILER_VERSION VERSION_LESS 12.0
NEW_API: CMAKE_CXX_COMPILER_VERSION VERSION_LESS 15.0
GREP_PATTERNS: config-ix.cmake, VERSION_LESS, GCC
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: LLVM version bumped to 22.0.0
OLD_API: LLVM_VERSION_MAJOR 21
NEW_API: LLVM_VERSION_MAJOR 22
GREP_PATTERNS: LLVMVersion.cmake, LLVM_VERSION_MAJOR
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenMP dialect adds AlignClause and AllocatorClause
OLD_API: (clauses did not exist)
NEW_API: class OpenMP_AlignClauseSkip, class OpenMP_AllocatorClauseSkip
GREP_PATTERNS: OpenMPClauses.td, AlignClause, AllocatorClause
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV ImageOps documentation and attributes updated for image operands
OLD_API: (old image operand handling)
NEW_API: OptionalAttr<SPIRV_ImageOperandsAttr>:$image_operands
GREP_PATTERNS: SPIRVImageOps.td, image_operands, ImageOperandsAttr
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ControlFlowInterfaces documentation updated for successor weights interpretation
OLD_API: sum of the weights (which cannot be zero)
NEW_API: interpreted as unsigned integers, number must match number of regions
GREP_PATTERNS: ControlFlowInterfaces.td, successor, weights
---