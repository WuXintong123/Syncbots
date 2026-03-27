# LLVM Changelog Analysis
**From:** cd2ed4afc6a7
**To:** 3e223e3a202c

## Breaking Changes

- **[mlir]** MLIR C API adds mlirModuleCreateParseFromFile function
  - Old: `mlirModuleCreateParse with file reading`
  - New: `mlirModuleCreateParseFromFile`
  - Grep patterns: mlirModuleCreateParse, mlirModuleCreateParseFromFile
- **[mlir]** Arith dialect adds ShardingInterfaceImpl registration
  - Old: `No sharding interface for arith`
  - New: `arith::registerShardingInterfaceExternalModels`
  - Grep patterns: registerShardingInterfaceExternalModels, ShardingInterfaceImpl
- **[mlir]** Integer range analysis fixes loop bound calculation with block context
  - Old: `getLatticeElementFor(getProgramPointAfter(op), value)`
  - New: `getLatticeElementFor(getProgramPointBefore(block), value)`
  - Grep patterns: getProgramPointAfter, getProgramPointBefore, getLoopBoundFromFold
- **[llvm]** DependenceAnalysis depends method removes PossiblyLoopIndependent parameter
  - Old: `depends(SrcI, DstI, true)`
  - New: `depends(SrcI, DstI)`
  - Grep patterns: depends.*true, PossiblyLoopIndependent
- **[llvm]** CMake adds HAVE_SYS_AUXV_H configuration check
  - Old: `No sys/auxv.h check`
  - New: `check_include_file(sys/auxv.h HAVE_SYS_AUXV_H)`
  - Grep patterns: HAVE_SYS_AUXV_H, sys/auxv.h
- **[llvm]** CMake install targets now include PDB files when LLVM_ENABLE_PDB is set
  - Old: `install(TARGETS ${name} RUNTIME DESTINATION)`
  - New: `install(FILES $<TARGET_PDB_FILE:${name}> DESTINATION)`
  - Grep patterns: TARGET_PDB_FILE, LLVM_ENABLE_PDB

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MLIR C API adds mlirModuleCreateParseFromFile function
OLD_API: mlirModuleCreateParse with file reading
NEW_API: mlirModuleCreateParseFromFile
GREP_PATTERNS: mlirModuleCreateParse, mlirModuleCreateParseFromFile
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Arith dialect adds ShardingInterfaceImpl registration
OLD_API: No sharding interface for arith
NEW_API: arith::registerShardingInterfaceExternalModels
GREP_PATTERNS: registerShardingInterfaceExternalModels, ShardingInterfaceImpl
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Integer range analysis fixes loop bound calculation with block context
OLD_API: getLatticeElementFor(getProgramPointAfter(op), value)
NEW_API: getLatticeElementFor(getProgramPointBefore(block), value)
GREP_PATTERNS: getProgramPointAfter, getProgramPointBefore, getLoopBoundFromFold
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DependenceAnalysis depends method removes PossiblyLoopIndependent parameter
OLD_API: depends(SrcI, DstI, true)
NEW_API: depends(SrcI, DstI)
GREP_PATTERNS: depends.*true, PossiblyLoopIndependent
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: CMake adds HAVE_SYS_AUXV_H configuration check
OLD_API: No sys/auxv.h check
NEW_API: check_include_file(sys/auxv.h HAVE_SYS_AUXV_H)
GREP_PATTERNS: HAVE_SYS_AUXV_H, sys/auxv.h
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: CMake install targets now include PDB files when LLVM_ENABLE_PDB is set
OLD_API: install(TARGETS ${name} RUNTIME DESTINATION)
NEW_API: install(FILES $<TARGET_PDB_FILE:${name}> DESTINATION)
GREP_PATTERNS: TARGET_PDB_FILE, LLVM_ENABLE_PDB
---