# LLVM Changelog Analysis
**From:** 21473462f762
**To:** 8007c56fa699

## Breaking Changes

- **[mlir]** LLVM DICompileUnitAttr constructor adds splitDebugFilename parameter
  - Old: `mlirLLVMDICompileUnitAttrGet(ctx, id, sourceLanguage, file, producer, isOptimized, emissionKind, nameTableKind)`
  - New: `mlirLLVMDICompileUnitAttrGet(ctx, id, sourceLanguage, file, producer, isOptimized, emissionKind, nameTableKind, splitDebugFilename)`
  - Grep patterns: mlirLLVMDICompileUnitAttrGet
- **[mlir]** LocalAliasAnalysis refactors RegionBranchOpInterface handling
  - Old: `collectUnderlyingAddressValues(RegionBranchOpInterface, Region*, Value, unsigned, unsigned, DenseSet<Value>&, SmallVectorImpl<Value>&)`
  - New: `Refactored implementation with different signature`
  - Grep patterns: collectUnderlyingAddressValues, RegionBranchOpInterface
- **[cmake]** CMake policy CMP0182 for AIX shared library archives
  - Old: `No explicit policy setting`
  - New: `cmake_policy(SET CMP0182 NEW)`
  - Grep patterns: CMP0182, AIX
- **[cmake]** FindGRPC.cmake prefers CMake config over custom paths
  - Old: `GRPC_INSTALL_PATH based configuration`
  - New: `find_package(gRPC CONFIG) with optional GRPC_INSTALL_PATH hint`
  - Grep patterns: GRPC_INSTALL_PATH, find_package.*gRPC
- **[llvm]** APFloat internal classes moved to detail namespace
  - Old: `IEEEFloat, DoubleAPFloat`
  - New: `detail::IEEEFloat, detail::DoubleAPFloat`
  - Grep patterns: IEEEFloat, DoubleAPFloat
- **[llvm]** APFloatBase changed from struct to class
  - Old: `struct APFloatBase`
  - New: `class APFloatBase`
  - Grep patterns: struct APFloatBase
- **[cmake]** CMake system name comparisons use quoted variables
  - Old: `${CMAKE_SYSTEM_NAME} MATCHES "AIX"`
  - New: `"${CMAKE_SYSTEM_NAME}" MATCHES "AIX"`
  - Grep patterns: CMAKE_SYSTEM_NAME.*MATCHES, CMAKE_SYSTEM_NAME.*STREQUAL

## Other Changes

- **[mlir]** ExecutionEngine adds initialization method for global constructors
- **[llvm]** RISC-V big-endian support added to config.guess

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM DICompileUnitAttr constructor adds splitDebugFilename parameter
OLD_API: mlirLLVMDICompileUnitAttrGet(ctx, id, sourceLanguage, file, producer, isOptimized, emissionKind, nameTableKind)
NEW_API: mlirLLVMDICompileUnitAttrGet(ctx, id, sourceLanguage, file, producer, isOptimized, emissionKind, nameTableKind, splitDebugFilename)
GREP_PATTERNS: mlirLLVMDICompileUnitAttrGet
---

---
CATEGORY: addition
COMPONENT: mlir
SUMMARY: ExecutionEngine adds initialization method for global constructors
OLD_API: N/A
NEW_API: mlirExecutionEngineInitialize(jit)
GREP_PATTERNS: mlirExecutionEngineInitialize
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LocalAliasAnalysis refactors RegionBranchOpInterface handling
OLD_API: collectUnderlyingAddressValues(RegionBranchOpInterface, Region*, Value, unsigned, unsigned, DenseSet<Value>&, SmallVectorImpl<Value>&)
NEW_API: Refactored implementation with different signature
GREP_PATTERNS: collectUnderlyingAddressValues, RegionBranchOpInterface
---

---
CATEGORY: breaking
COMPONENT: cmake
SUMMARY: CMake policy CMP0182 for AIX shared library archives
OLD_API: No explicit policy setting
NEW_API: cmake_policy(SET CMP0182 NEW)
GREP_PATTERNS: CMP0182, AIX
---

---
CATEGORY: breaking
COMPONENT: cmake
SUMMARY: FindGRPC.cmake prefers CMake config over custom paths
OLD_API: GRPC_INSTALL_PATH based configuration
NEW_API: find_package(gRPC CONFIG) with optional GRPC_INSTALL_PATH hint
GREP_PATTERNS: GRPC_INSTALL_PATH, find_package.*gRPC
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APFloat internal classes moved to detail namespace
OLD_API: IEEEFloat, DoubleAPFloat
NEW_API: detail::IEEEFloat, detail::DoubleAPFloat
GREP_PATTERNS: IEEEFloat, DoubleAPFloat
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APFloatBase changed from struct to class
OLD_API: struct APFloatBase
NEW_API: class APFloatBase
GREP_PATTERNS: struct APFloatBase
---

---
CATEGORY: breaking
COMPONENT: cmake
SUMMARY: CMake system name comparisons use quoted variables
OLD_API: ${CMAKE_SYSTEM_NAME} MATCHES "AIX"
NEW_API: "${CMAKE_SYSTEM_NAME}" MATCHES "AIX"
GREP_PATTERNS: CMAKE_SYSTEM_NAME.*MATCHES, CMAKE_SYSTEM_NAME.*STREQUAL
---

---
CATEGORY: addition
COMPONENT: llvm
SUMMARY: RISC-V big-endian support added to config.guess
OLD_API: riscv32:Linux:*:* | riscv64:Linux:*:*
NEW_API: riscv32:Linux:*:* | riscv64:Linux:*:* | riscv32be:Linux:*:* | riscv64be:Linux:*:*
GREP_PATTERNS: riscv32be, riscv64be
---