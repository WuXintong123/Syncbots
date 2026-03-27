# LLVM Upgrade Report
**Date:** 2026-03-21 18:04 UTC
**Target LLVM:**  (b63a9b7a3cdc)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/circt | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: llvm/circt

- `include/circt/Dialect/Arc/ArcOps.td`
- `include/circt/Dialect/Handshake/HandshakeOps.td`
- `include/circt/Dialect/Kanagawa/KanagawaOps.td`
- `include/circt/Dialect/SV/SVStatements.td`
- `include/circt/Dialect/Sim/SimOps.td`
- `include/circt/Dialect/SystemC/SystemCStatements.td`
- `llvm`
- `tools/circt-lsp-server/CMakeLists.txt`

*8 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** LLVM IR intrinsic call attributes now require arg_attrs and res_attrs in LLVMOpBase
- **[mlir]** SPIRV struct decorations API extended with StructDecorationInfo
- **[mlir]** EmitC dialect variable initial_value attribute replaces attrs
- **[mlir]** NVVM stmatrix intrinsics now use LdStMatrixEltType enum and require operand translation
- **[mlir]** OpenACC private clause lowering API extended with device type support
- **[mlir]** Diagnostic registration now requires explicit context registration
- **[mlir]** Operation stream output now uses OpWithState wrapper for AsmState
- **[llvm]** CMake __SHORT_FILE__ definition disabled for Visual Studio builds
- **[llvm]** GCStrategy constructor and getGCStrategy now marked with LLVM_ABI
- **[llvm]** IntrinsicInst deprecated alignment accessors removed
- **[llvm]** NVVM denormal mode function name corrected from GetNVVMDenromMode to GetNVVMDenormMode
- **[llvm]** RuntimeLibcalls getSupportedLibcallImpl now marked with LLVM_ABI
- **[llvm]** DebugLog raw_ldbg_ostream constructor signature changed to support HasPendingNewline parameter
- **[llvm]** VirtualFileSystem overlay now takes IntrusiveRefCntPtr<FileSystem> instead of reference
- **[mlir]** ArmSME and ArmSVE intrinsic ops now require requiresArgAndResultAttrs parameter
- **[mlir]** Async execute operation now includes AutomaticAllocationScope trait
- **[mlir]** CallInterfaces now properly declare getCallableRegion method

*Full analysis: see `analysis.md`*