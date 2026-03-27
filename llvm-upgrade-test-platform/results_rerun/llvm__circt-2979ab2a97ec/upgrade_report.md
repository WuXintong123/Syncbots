# LLVM Upgrade Report
**Date:** 2026-03-26 05:33 UTC
**Target LLVM:**  (b63a9b7a3cdc)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/circt | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: llvm/circt

- `llvm`
- `tools/circt-lsp-server/CMakeLists.txt`

*2 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** EmitC variable op now uses initial_value instead of attrs
- **[mlir]** LLVM dialect now has getModuleLevelAsmAttrName() for module-level inline assembly
- **[mlir]** OpenACC private clause lowering now requires addPrivatization overloads
- **[mlir]** Operation now has OpWithState wrapper class for stream output with AsmState
- **[mlir]** ToolUtilities now provides splitAndProcessBuffer for buffer splitting with custom handlers
- **[llvm]** IntrinsicInst deprecated getDestAlignment() and getSourceAlignment() methods removed
- **[llvm]** NVVMIntrinsicUtils typo fix: GetNVVMDenromMode renamed to GetNVVMDenormMode
- **[llvm]** RuntimeLibcalls getSupportedLibcallImpl now requires LLVM_ABI annotation
- **[llvm]** DebugLog raw_ldbg_ostream now takes HasPendingNewline parameter and has RAIINewLineStream class
- **[llvm]** VirtualFileSystem overlayFileSystem now takes IntrusiveRefCntPtr<FileSystem> instead of FileSystem&
- **[llvm]** AMDGPU intrinsics now have AMDGPUCvtScaleIntrinsic base class and async load/store intrinsics
- **[cmake]** __SHORT_FILE__ macro generation now skipped for Visual Studio generators to prevent build parallelization issues

*Full analysis: see `analysis.md`*