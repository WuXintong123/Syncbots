# LLVM Changelog Analysis
**From:** 76bebb5be9da
**To:** b63a9b7a3cdc

## Breaking Changes

- **[mlir]** EmitC variable op now uses initial_value instead of attrs
  - Old: `EmitC variable with OptionalAttr<AnyAttr>:$attrs`
  - New: `EmitC variable with OptionalAttr<EmitC_OpaqueOrTypedAttr>:$initial_value`
  - Grep patterns: EmitC_OpaqueOrTypedAttr, EmitC.td
- **[mlir]** LLVM dialect now has getModuleLevelAsmAttrName() for module-level inline assembly
  - Old: `No module-level asm attribute name accessor`
  - New: `LLVMDialect::getModuleLevelAsmAttrName() returns "llvm.module_asm"`
  - Grep patterns: getModuleLevelAsmAttrName, llvm.module_asm, LLVMDialect.td
- **[mlir]** OpenACC private clause lowering now requires addPrivatization overloads
  - Old: `Single addPrivatization signature`
  - New: `Multiple addPrivatization overloads with different parameter types`
  - Grep patterns: addPrivatization, PrivateOp, OpenACCOps.td, getDefaultOrDeviceTypeParallelism
- **[mlir]** Operation now has OpWithState wrapper class for stream output with AsmState
  - Old: `raw_ostream << Operation* directly`
  - New: `raw_ostream << OpWithState(op, state) for state-aware printing`
  - Grep patterns: OpWithState, Operation.h, operator<<
- **[mlir]** ToolUtilities now provides splitAndProcessBuffer for buffer splitting with custom handlers
  - Old: `No splitAndProcessBuffer utility`
  - New: `splitAndProcessBuffer with NoSourceChunkBufferHandler callback`
  - Grep patterns: splitAndProcessBuffer, NoSourceChunkBufferHandler, ToolUtilities.h, kDefaultSplitMarker
- **[llvm]** IntrinsicInst deprecated getDestAlignment() and getSourceAlignment() methods removed
  - Old: `getDestAlignment(), getSourceAlignment() with LLVM_DEPRECATED`
  - New: `Use getDestAlign() and getSourceAlign() instead`
  - Grep patterns: getDestAlignment, getSourceAlignment, getDestAlign, getSourceAlign, IntrinsicInst.h
- **[llvm]** NVVMIntrinsicUtils typo fix: GetNVVMDenromMode renamed to GetNVVMDenormMode
  - Old: `GetNVVMDenromMode`
  - New: `GetNVVMDenormMode`
  - Grep patterns: GetNVVMDenromMode, GetNVVMDenormMode, NVVMIntrinsicUtils.h
- **[llvm]** RuntimeLibcalls getSupportedLibcallImpl now requires LLVM_ABI annotation
  - Old: `RTLIB::LibcallImpl getSupportedLibcallImpl(StringRef FuncName) const`
  - New: `LLVM_ABI RTLIB::LibcallImpl getSupportedLibcallImpl(StringRef FuncName) const`
  - Grep patterns: getSupportedLibcallImpl, LLVM_ABI, RuntimeLibcalls.h
- **[llvm]** DebugLog raw_ldbg_ostream now takes HasPendingNewline parameter and has RAIINewLineStream class
  - Old: `raw_ldbg_ostream(std::string Prefix, raw_ostream &Os) with HasPendingNewline = true`
  - New: `raw_ldbg_ostream(std::string Prefix, raw_ostream &Os, bool HasPendingNewline = true) and RAIINewLineStream class`
  - Grep patterns: raw_ldbg_ostream, HasPendingNewline, RAIINewLineStream, DebugLog.h
- **[llvm]** VirtualFileSystem overlayFileSystem now takes IntrusiveRefCntPtr<FileSystem> instead of FileSystem&
  - Old: `overlayFileSystem(bool UseExternalNames, FileSystem &ExternalFS)`
  - New: `overlayFileSystem(bool UseExternalNames, IntrusiveRefCntPtr<FileSystem> ExternalFS)`
  - Grep patterns: overlayFileSystem, ExternalFS, IntrusiveRefCntPtr, VirtualFileSystem.h
- **[llvm]** AMDGPU intrinsics now have AMDGPUCvtScaleIntrinsic base class and async load/store intrinsics
  - Old: `Only AMDGPUCvtScaleF32Intrinsic and AMDGPUCvtScaleF32ToFP6BF6Intrinsic`
  - New: `AMDGPUCvtScaleIntrinsic base class, AMDGPUAsyncGlobalLoadToLDS, AMDGPUAsyncGlobalStoreFromLDS`
  - Grep patterns: AMDGPUCvtScaleIntrinsic, AMDGPUAsyncGlobalLoadToLDS, AMDGPUAsyncGlobalStoreFromLDS, IntrinsicsAMDGPU.td
- **[cmake]** __SHORT_FILE__ macro generation now skipped for Visual Studio generators to prevent build parallelization issues
  - Old: `__SHORT_FILE__ generated for all generators via set_source_files_properties`
  - New: `__SHORT_FILE__ only generated for non-Visual Studio generators using set_property with APPEND`
  - Grep patterns: __SHORT_FILE__, CMAKE_GENERATOR, Visual Studio, LLVMProcessSources.cmake

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM IR intrinsic call attributes now require explicit arg_attrs and res_attrs in LLVM dialect ops
OLD_API: LLVMDialect op without arg_attrs/res_attrs
NEW_API: LLVMDialect op with (ins OptionalAttr<DictArrayAttr>:$arg_attrs, OptionalAttr<DictArrayAttr>:$res_attrs)
GREP_PATTERNS: arg_attrs, res_attrs, DictArrayAttr, LLVMOpBase.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM stmatrix intrinsic now requires LdStMatrixEltType enum attribute
OLD_API: stmatrix op without eltType attribute
NEW_API: stmatrix op with OptionalAttr<LdStMatrixEltType>:$eltType
GREP_PATTERNS: LdStMatrixEltType, stmatrix, ldmatrix, NVVMOps.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV struct types now support struct-level decorations via StructDecorationInfo
OLD_API: spirv::StructType without structDecorations parameter
NEW_API: spirv::StructType with ArrayRef<StructDecorationInfo> structDecorations parameter
GREP_PATTERNS: StructDecorationInfo, structDecorations, SPIRVTypes.h, getStructDecorations
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV conversion now has emulateUnsupportedFloatTypes option
OLD_API: SPIRVConversionOptions without emulateUnsupportedFloatTypes
NEW_API: SPIRVConversionOptions with bool emulateUnsupportedFloatTypes{true}
GREP_PATTERNS: emulateUnsupportedFloatTypes, SPIRVConversion.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU ops now support raw pointer (uint64_t) source/dest operands and chunk_size attribute
OLD_API: xegpu.load/store/prefetch without chunk_size and raw pointer support
NEW_API: xegpu.load/store/prefetch with Optional<XeGPU_OffsetType>:$offsets, OptionalAttr<I64Attr>:$chunk_size, and XeGPU_GatherScatterSourceType supporting UI64
GREP_PATTERNS: chunk_size, XeGPU_GatherScatterSourceType, XeGPUOps.td, getSourceType, getTensorDesc
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: EmitC variable op now uses initial_value instead of attrs
OLD_API: EmitC variable with OptionalAttr<AnyAttr>:$attrs
NEW_API: EmitC variable with OptionalAttr<EmitC_OpaqueOrTypedAttr>:$initial_value
GREP_PATTERNS: initial_value, EmitC_OpaqueOrTypedAttr, EmitC.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM dialect now has getModuleLevelAsmAttrName() for module-level inline assembly
OLD_API: No module-level asm attribute name accessor
NEW_API: LLVMDialect::getModuleLevelAsmAttrName() returns "llvm.module_asm"
GREP_PATTERNS: getModuleLevelAsmAttrName, llvm.module_asm, LLVMDialect.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SCF execute_region op now supports no_inline attribute
OLD_API: scf.execute_region without no_inline attribute
NEW_API: scf.execute_region with optional no_inline attribute
GREP_PATTERNS: no_inline, execute_region, SCFOps.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC private clause lowering now requires addPrivatization overloads
OLD_API: Single addPrivatization signature
NEW_API: Multiple addPrivatization overloads with different parameter types
GREP_PATTERNS: addPrivatization, PrivateOp, OpenACCOps.td, getDefaultOrDeviceTypeParallelism
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Diagnostics now require registerInContext() call
OLD_API: Diagnostic without registerInContext
NEW_API: Diagnostic::registerInContext(MLIRContext *ctx)
GREP_PATTERNS: registerInContext, Diagnostics.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Operation now has OpWithState wrapper class for stream output with AsmState
OLD_API: raw_ostream << Operation* directly
NEW_API: raw_ostream << OpWithState(op, state) for state-aware printing
GREP_PATTERNS: OpWithState, Operation.h, operator<<
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: CallInterfaces now properly declare getCallableRegion method
OLD_API: CallInterfaces without explicit getCallableRegion declaration
NEW_API: CallInterfaces with getCallableRegion properly declared
GREP_PATTERNS: getCallableRegion, CallInterfaces.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ToolUtilities now provides splitAndProcessBuffer for buffer splitting with custom handlers
OLD_API: No splitAndProcessBuffer utility
NEW_API: splitAndProcessBuffer with NoSourceChunkBufferHandler callback
GREP_PATTERNS: splitAndProcessBuffer, NoSourceChunkBufferHandler, ToolUtilities.h, kDefaultSplitMarker
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: GCStrategy now requires LLVM_ABI annotation and include Compiler.h
OLD_API: GCStrategy without LLVM_ABI, getGCStrategy without LLVM_ABI
NEW_API: LLVM_ABI GCStrategy(), LLVM_ABI std::unique_ptr<GCStrategy> getGCStrategy()
GREP_PATTERNS: LLVM_ABI, GCStrategy, GCStrategy.h, Compiler.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IntrinsicInst deprecated getDestAlignment() and getSourceAlignment() methods removed
OLD_API: getDestAlignment(), getSourceAlignment() with LLVM_DEPRECATED
NEW_API: Use getDestAlign() and getSourceAlign() instead
GREP_PATTERNS: getDestAlignment, getSourceAlignment, getDestAlign, getSourceAlign, IntrinsicInst.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: NVVMIntrinsicUtils typo fix: GetNVVMDenromMode renamed to GetNVVMDenormMode
OLD_API: GetNVVMDenromMode
NEW_API: GetNVVMDenormMode
GREP_PATTERNS: GetNVVMDenromMode, GetNVVMDenormMode, NVVMIntrinsicUtils.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: RuntimeLibcalls getSupportedLibcallImpl now requires LLVM_ABI annotation
OLD_API: RTLIB::LibcallImpl getSupportedLibcallImpl(StringRef FuncName) const
NEW_API: LLVM_ABI RTLIB::LibcallImpl getSupportedLibcallImpl(StringRef FuncName) const
GREP_PATTERNS: getSupportedLibcallImpl, LLVM_ABI, RuntimeLibcalls.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DebugLog raw_ldbg_ostream now takes HasPendingNewline parameter and has RAIINewLineStream class
OLD_API: raw_ldbg_ostream(std::string Prefix, raw_ostream &Os) with HasPendingNewline = true
NEW_API: raw_ldbg_ostream(std::string Prefix, raw_ostream &Os, bool HasPendingNewline = true) and RAIINewLineStream class
GREP_PATTERNS: raw_ldbg_ostream, HasPendingNewline, RAIINewLineStream, DebugLog.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: VirtualFileSystem overlayFileSystem now takes IntrusiveRefCntPtr<FileSystem> instead of FileSystem&
OLD_API: overlayFileSystem(bool UseExternalNames, FileSystem &ExternalFS)
NEW_API: overlayFileSystem(bool UseExternalNames, IntrusiveRefCntPtr<FileSystem> ExternalFS)
GREP_PATTERNS: overlayFileSystem, ExternalFS, IntrusiveRefCntPtr, VirtualFileSystem.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Any template friend function any_isa now properly declared
OLD_API: any_isa without friend declaration in Any.h
NEW_API: template <typename T> friend bool any_isa(const Any &Value)
GREP_PATTERNS: any_isa, friend, Any.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: AMDGPU intrinsics now have AMDGPUCvtScaleIntrinsic base class and async load/store intrinsics
OLD_API: Only AMDGPUCvtScaleF32Intrinsic and AMDGPUCvtScaleF32ToFP6BF6Intrinsic
NEW_API: AMDGPUCvtScaleIntrinsic base class, AMDGPUAsyncGlobalLoadToLDS, AMDGPUAsyncGlobalStoreFromLDS
GREP_PATTERNS: AMDGPUCvtScaleIntrinsic, AMDGPUAsyncGlobalLoadToLDS, AMDGPUAsyncGlobalStoreFromLDS, IntrinsicsAMDGPU.td
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: __SHORT_FILE__ macro generation now skipped for Visual Studio generators to prevent build parallelization issues
OLD_API: __SHORT_FILE__ generated for all generators via set_source_files_properties
NEW_API: __SHORT_FILE__ only generated for non-Visual Studio generators using set_property with APPEND
GREP_PATTERNS: __SHORT_FILE__, CMAKE_GENERATOR, Visual Studio, LLVMProcessSources.cmake
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ArmSME and ArmSVE intrinsic ops now require requiresArgAndResultAttrs parameter
OLD_API: ArmSME_IntrOp and ArmSVE_IntrOp without requiresArgAndResultAttrs
NEW_API: ArmSME_IntrOp and ArmSVE_IntrOp with /*bit requiresArgAndResultAttrs=*/0
GREP_PATTERNS: requiresArgAndResultAttrs, ArmSMEIntrinsicOps.td, ArmSVE.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Async execute op now includes AutomaticAllocationScope trait
OLD_API: Async_ExecuteOp without AutomaticAllocationScope
NEW_API: Async_ExecuteOp with AutomaticAllocationScope trait
GREP_PATTERNS: AutomaticAllocationScope, Async_ExecuteOp, AsyncOps.td
---