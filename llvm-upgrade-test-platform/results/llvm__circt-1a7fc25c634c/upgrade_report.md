# LLVM Upgrade Report
**Date:** 2026-03-21 18:12 UTC
**Target LLVM:**  (76bebb5be9da)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/circt | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: llvm/circt

- `llvm`

*1 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** OneShotModuleBufferize generalized to operate on any SymbolTable op instead of just ModuleOp
- **[mlir]** OneShotModuleBufferize bufferizeModuleOp signature changed to accept Operation pointer
- **[mlir]** removeBufferizationAttributesInModule now accepts Operation pointer instead of ModuleOp
- **[mlir]** Vector dialect extractelement and insertelement ops removed
- **[llvm]** Metadata AAMDNodes struct extended with NoAliasAddrSpace field
- **[llvm]** IRBuilder adds CreateVectorInterleave method for vector interleaving operations
- **[llvm]** Intrinsics header adds getInterleaveIntrinsicID and getDeinterleaveIntrinsicID functions
- **[llvm]** DiagnosticInfo adds DiagnosticInfoLegalizationFailure class
- **[llvm]** Debug.h isCurrentDebugType function signature changed to include optional Level parameter
- **[llvm]** DebugLog.h LDBG macro refactored to support log levels with variadic arguments
- **[llvm]** DebugLog.h introduces raw_ldbg_ostream class for debug logging with prefixes
- **[llvm]** ThreadPool getThreadCount methods deprecated in favor of getMaxConcurrency
- **[llvm]** AMDHSAKernelDescriptor adds USES_CU_STORES property for GFX12.5
- **[llvm]** CMake LLVMProcessSources adds __SHORT_FILE__ compile definition for C/C++ sources

*Full analysis: see `analysis.md`*