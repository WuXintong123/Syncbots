# LLVM Changelog Analysis
**From:** e76780b9da76
**To:** 76bebb5be9da

## Breaking Changes

- **[mlir]** OneShotModuleBufferize generalized to operate on any SymbolTable op instead of just ModuleOp
  - Old: `analyzeModuleOp(ModuleOp moduleOp, ...)`
  - New: `analyzeModuleOp(Operation *moduleOp, ...)`
  - Grep patterns: analyzeModuleOp, bufferizeModuleOp, removeBufferizationAttributesInModule
- **[mlir]** OneShotModuleBufferize bufferizeModuleOp signature changed to accept Operation pointer
  - Old: `bufferizeModuleOp(ModuleOp moduleOp, const OneShotBufferizationOptions &options, ...)`
  - New: `bufferizeModuleOp(Operation *moduleOp, const OneShotBufferizationOptions &options, ...)`
  - Grep patterns: bufferizeModuleOp, OneShotBufferizationOptions
- **[mlir]** removeBufferizationAttributesInModule now accepts Operation pointer instead of ModuleOp
  - Old: `removeBufferizationAttributesInModule(ModuleOp moduleOp)`
  - New: `removeBufferizationAttributesInModule(Operation *moduleOp)`
  - Grep patterns: removeBufferizationAttributesInModule
- **[mlir]** Vector dialect extractelement and insertelement ops removed
  - Old: `vector.extractelement, vector.insertelement ops`
  - New: `Use vector.extract and vector.insert instead`
  - Grep patterns: extractelement, insertelement, VectorOps.td
- **[llvm]** Metadata AAMDNodes struct extended with NoAliasAddrSpace field
  - Old: `AAMDNodes(MDNode *T, MDNode *TS, MDNode *S, MDNode *N)`
  - New: `AAMDNodes(MDNode *T, MDNode *TS, MDNode *S, MDNode *N, MDNode *NAS)`
  - Grep patterns: AAMDNodes, NoAliasAddrSpace, Metadata.h
- **[llvm]** IRBuilder adds CreateVectorInterleave method for vector interleaving operations
  - Old: `No CreateVectorInterleave method`
  - New: `Value *CreateVectorInterleave(ArrayRef<Value *> Ops, const Twine &Name = "")`
  - Grep patterns: CreateVectorInterleave, IRBuilder.h
- **[llvm]** Intrinsics header adds getInterleaveIntrinsicID and getDeinterleaveIntrinsicID functions
  - Old: `No interleave/deinterleave intrinsic ID getters`
  - New: `Intrinsic::ID getInterleaveIntrinsicID(unsigned Factor), Intrinsic::ID getDeinterleaveIntrinsicID(unsigned Factor)`
  - Grep patterns: getInterleaveIntrinsicID, getDeinterleaveIntrinsicID, Intrinsics.h
- **[llvm]** DiagnosticInfo adds DiagnosticInfoLegalizationFailure class
  - Old: `No DiagnosticInfoLegalizationFailure class`
  - New: `class DiagnosticInfoLegalizationFailure with DK_LegalizationFailure kind`
  - Grep patterns: DiagnosticInfoLegalizationFailure, DK_LegalizationFailure
- **[llvm]** Debug.h isCurrentDebugType function signature changed to include optional Level parameter
  - Old: `bool isCurrentDebugType(const char *Type)`
  - New: `bool isCurrentDebugType(const char *Type, int Level = 0)`
  - Grep patterns: isCurrentDebugType, Debug.h
- **[llvm]** DebugLog.h LDBG macro refactored to support log levels with variadic arguments
  - Old: `#define LDBG() DEBUGLOG_WITH_STREAM_AND_TYPE(llvm::dbgs(), DEBUG_TYPE)`
  - New: `#define LDBG(...) _GET_LDBG_MACRO(__VA_ARGS__)(__VA_ARGS__) with level support`
  - Grep patterns: DEBUGLOG_WITH_STREAM_AND_TYPE, raw_ldbg_ostream, DebugLog.h
- **[llvm]** DebugLog.h introduces raw_ldbg_ostream class for debug logging with prefixes
  - Old: `LogWithNewline class for debug output`
  - New: `raw_ldbg_ostream class with prefix support and level tracking`
  - Grep patterns: raw_ldbg_ostream, LogWithNewline, DebugLog.h
- **[llvm]** ThreadPool getThreadCount methods deprecated in favor of getMaxConcurrency
  - Old: `unsigned getThreadCount() const`
  - New: `Use getMaxConcurrency() instead (getThreadCount marked LLVM_DEPRECATED)`
  - Grep patterns: getThreadCount, getMaxConcurrency, ThreadPool.h
- **[llvm]** AMDHSAKernelDescriptor adds USES_CU_STORES property for GFX12.5
  - Old: `KERNEL_CODE_PROPERTY(RESERVED0, 7, 3)`
  - New: `KERNEL_CODE_PROPERTY(RESERVED0, 7, 2), KERNEL_CODE_PROPERTY(USES_CU_STORES, 9, 1)`
  - Grep patterns: USES_CU_STORES, KERNEL_CODE_PROPERTY, AMDHSAKernelDescriptor.h
- **[llvm]** CMake LLVMProcessSources adds __SHORT_FILE__ compile definition for C/C++ sources
  - Old: `No __SHORT_FILE__ definition in CMake build`
  - New: `set_source_files_properties adds COMPILE_DEFINITIONS "__SHORT_FILE__" for .cpp and .c files`
  - Grep patterns: __SHORT_FILE__, LLVMProcessSources.cmake, COMPILE_DEFINITIONS

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OneShotModuleBufferize generalized to operate on any SymbolTable op instead of just ModuleOp
OLD_API: analyzeModuleOp(ModuleOp moduleOp, ...)
NEW_API: analyzeModuleOp(Operation *moduleOp, ...)
GREP_PATTERNS: analyzeModuleOp, bufferizeModuleOp, removeBufferizationAttributesInModule
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OneShotModuleBufferize bufferizeModuleOp signature changed to accept Operation pointer
OLD_API: bufferizeModuleOp(ModuleOp moduleOp, const OneShotBufferizationOptions &options, ...)
NEW_API: bufferizeModuleOp(Operation *moduleOp, const OneShotBufferizationOptions &options, ...)
GREP_PATTERNS: bufferizeModuleOp, OneShotBufferizationOptions
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: removeBufferizationAttributesInModule now accepts Operation pointer instead of ModuleOp
OLD_API: removeBufferizationAttributesInModule(ModuleOp moduleOp)
NEW_API: removeBufferizationAttributesInModule(Operation *moduleOp)
GREP_PATTERNS: removeBufferizationAttributesInModule
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector dialect extractelement and insertelement ops removed
OLD_API: vector.extractelement, vector.insertelement ops
NEW_API: Use vector.extract and vector.insert instead
GREP_PATTERNS: extractelement, insertelement, VectorOps.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRefToEmitC pass adds new function name constants for aligned allocation
OLD_API: No constants defined for malloc/aligned_alloc function names
NEW_API: alignedAllocFunctionName, mallocFunctionName, cppStandardLibraryHeader, cStandardLibraryHeader constants
GREP_PATTERNS: alignedAllocFunctionName, mallocFunctionName, MemRefToEmitC
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenMP dialect adds atomic_control optional attribute to atomic operations
OLD_API: Atomic ops without atomic_control attribute
NEW_API: OptionalAttr<AtomicControlAttr>:$atomic_control added to atomic ops
GREP_PATTERNS: atomic_control, AtomicControlAttr, OpenMPOps.td
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Metadata AAMDNodes struct extended with NoAliasAddrSpace field
OLD_API: AAMDNodes(MDNode *T, MDNode *TS, MDNode *S, MDNode *N)
NEW_API: AAMDNodes(MDNode *T, MDNode *TS, MDNode *S, MDNode *N, MDNode *NAS)
GREP_PATTERNS: AAMDNodes, NoAliasAddrSpace, Metadata.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IRBuilder adds CreateVectorInterleave method for vector interleaving operations
OLD_API: No CreateVectorInterleave method
NEW_API: Value *CreateVectorInterleave(ArrayRef<Value *> Ops, const Twine &Name = "")
GREP_PATTERNS: CreateVectorInterleave, IRBuilder.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Intrinsics header adds getInterleaveIntrinsicID and getDeinterleaveIntrinsicID functions
OLD_API: No interleave/deinterleave intrinsic ID getters
NEW_API: Intrinsic::ID getInterleaveIntrinsicID(unsigned Factor), Intrinsic::ID getDeinterleaveIntrinsicID(unsigned Factor)
GREP_PATTERNS: getInterleaveIntrinsicID, getDeinterleaveIntrinsicID, Intrinsics.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DiagnosticInfo adds DiagnosticInfoLegalizationFailure class
OLD_API: No DiagnosticInfoLegalizationFailure class
NEW_API: class DiagnosticInfoLegalizationFailure with DK_LegalizationFailure kind
GREP_PATTERNS: DiagnosticInfoLegalizationFailure, DK_LegalizationFailure
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Debug.h isCurrentDebugType function signature changed to include optional Level parameter
OLD_API: bool isCurrentDebugType(const char *Type)
NEW_API: bool isCurrentDebugType(const char *Type, int Level = 0)
GREP_PATTERNS: isCurrentDebugType, Debug.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DebugLog.h LDBG macro refactored to support log levels with variadic arguments
OLD_API: #define LDBG() DEBUGLOG_WITH_STREAM_AND_TYPE(llvm::dbgs(), DEBUG_TYPE)
NEW_API: #define LDBG(...) _GET_LDBG_MACRO(__VA_ARGS__)(__VA_ARGS__) with level support
GREP_PATTERNS: LDBG, DEBUGLOG_WITH_STREAM_AND_TYPE, raw_ldbg_ostream, DebugLog.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DebugLog.h introduces raw_ldbg_ostream class for debug logging with prefixes
OLD_API: LogWithNewline class for debug output
NEW_API: raw_ldbg_ostream class with prefix support and level tracking
GREP_PATTERNS: raw_ldbg_ostream, LogWithNewline, DebugLog.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ThreadPool getThreadCount methods deprecated in favor of getMaxConcurrency
OLD_API: unsigned getThreadCount() const
NEW_API: Use getMaxConcurrency() instead (getThreadCount marked LLVM_DEPRECATED)
GREP_PATTERNS: getThreadCount, getMaxConcurrency, ThreadPool.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: AMDHSAKernelDescriptor adds USES_CU_STORES property for GFX12.5
OLD_API: KERNEL_CODE_PROPERTY(RESERVED0, 7, 3)
NEW_API: KERNEL_CODE_PROPERTY(RESERVED0, 7, 2), KERNEL_CODE_PROPERTY(USES_CU_STORES, 9, 1)
GREP_PATTERNS: USES_CU_STORES, KERNEL_CODE_PROPERTY, AMDHSAKernelDescriptor.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: CMake LLVMProcessSources adds __SHORT_FILE__ compile definition for C/C++ sources
OLD_API: No __SHORT_FILE__ definition in CMake build
NEW_API: set_source_files_properties adds COMPILE_DEFINITIONS "__SHORT_FILE__" for .cpp and .c files
GREP_PATTERNS: __SHORT_FILE__, LLVMProcessSources.cmake, COMPILE_DEFINITIONS
---