# LLVM Changelog Analysis
**From:** 76bebb5be9da
**To:** b63a9b7a3cdc

## Breaking Changes

- **[mlir]** LLVM IR intrinsic call attributes now require arg_attrs and res_attrs in LLVMOpBase
  - Old: `OptionalAttr<ArrayAttr>:$op_bundle_tags`
  - New: `(ins OptionalAttr<DictArrayAttr>:$arg_attrs, OptionalAttr<DictArrayAttr>:$res_attrs), OptionalAttr<ArrayAttr>:$op_bundle_tags`
  - Grep patterns: LLVMOpBase, op_bundle_tags
- **[mlir]** SPIRV struct decorations API extended with StructDecorationInfo
  - Old: `ArrayRef<MemberDecorationInfo> memberDecorations = {}`
  - New: `ArrayRef<MemberDecorationInfo> memberDecorations = {}, ArrayRef<StructDecorationInfo> structDecorations = {}`
  - Grep patterns: StructDecorationInfo, memberDecorations, structDecorations, getStructDecorations
- **[mlir]** EmitC dialect variable initial_value attribute replaces attrs
  - Old: `OptionalAttr<AnyAttr>:$attrs`
  - New: `OptionalAttr<EmitC_OpaqueOrTypedAttr>:$initial_value`
- **[mlir]** NVVM stmatrix intrinsics now use LdStMatrixEltType enum and require operand translation
  - Old: `int d = getSources().size()`
  - New: `auto operands = moduleTranslation.lookupValues(opInst.getOperands()); auto intId = getStMatrixIntrinsicId($layout, $sources.size(), $shape, $eltType)`
  - Grep patterns: stmatrix, LdStMatrixEltType, getStMatrixIntrinsicId
- **[mlir]** OpenACC private clause lowering API extended with device type support
  - Old: `void addPrivatization(MLIRContext *, mlir::acc::PrivateOp op, ...)`
  - New: `void addPrivatization(MLIRContext *, mlir::acc::PrivateOp op, ...) with LoopParMode getDefaultOrDeviceTypeParallelism(DeviceType)`
  - Grep patterns: addPrivatization, getDefaultOrDeviceTypeParallelism, DeviceTypeAttr
- **[mlir]** Diagnostic registration now requires explicit context registration
  - Old: `(implicit registration)`
  - New: `void registerInContext(MLIRContext *ctx)`
  - Grep patterns: registerInContext, Diagnostics.h
- **[mlir]** Operation stream output now uses OpWithState wrapper for AsmState
  - Old: `raw_ostream &operator<<(raw_ostream &os, Operation *op)`
  - New: `class OpWithState { Operation *op; AsmState &state; }; raw_ostream &operator<<(raw_ostream &os, OpWithState)`
  - Grep patterns: OpWithState, Operation.h, operator<<
- **[llvm]** CMake __SHORT_FILE__ definition disabled for Visual Studio builds
  - Old: `set_source_files_properties(${fn} PROPERTIES COMPILE_DEFINITIONS "__SHORT_FILE__=\"${short_name}\"")`
  - New: `if(NOT CMAKE_GENERATOR MATCHES "Visual Studio") ... set_property(SOURCE ${fn} APPEND PROPERTY COMPILE_DEFINITIONS __SHORT_FILE__="${short_name}")`
  - Grep patterns: __SHORT_FILE__, LLVMProcessSources.cmake, CMAKE_GENERATOR
- **[llvm]** GCStrategy constructor and getGCStrategy now marked with LLVM_ABI
  - Old: `GCStrategy(); std::unique_ptr<GCStrategy> getGCStrategy(const StringRef Name)`
  - New: `LLVM_ABI GCStrategy(); LLVM_ABI std::unique_ptr<GCStrategy> getGCStrategy(const StringRef Name)`
  - Grep patterns: GCStrategy, getGCStrategy, LLVM_ABI, GCStrategy.h
- **[llvm]** IntrinsicInst deprecated alignment accessors removed
  - Old: `unsigned getDestAlignment() const; unsigned getSourceAlignment() const`
  - New: `(use getDestAlign() and getSourceAlign() instead)`
  - Grep patterns: getDestAlignment, getSourceAlignment, getDestAlign, getSourceAlign, IntrinsicInst.h
- **[llvm]** NVVM denormal mode function name corrected from GetNVVMDenromMode to GetNVVMDenormMode
  - Old: `inline DenormalMode GetNVVMDenromMode(bool ShouldFTZ)`
  - New: `inline DenormalMode GetNVVMDenormMode(bool ShouldFTZ)`
  - Grep patterns: GetNVVMDenromMode, GetNVVMDenormMode, NVVMIntrinsicUtils.h
- **[llvm]** RuntimeLibcalls getSupportedLibcallImpl now marked with LLVM_ABI
  - Old: `RTLIB::LibcallImpl getSupportedLibcallImpl(StringRef FuncName) const`
  - New: `LLVM_ABI RTLIB::LibcallImpl getSupportedLibcallImpl(StringRef FuncName) const`
  - Grep patterns: getSupportedLibcallImpl, LLVM_ABI, RuntimeLibcalls.h
- **[llvm]** DebugLog raw_ldbg_ostream constructor signature changed to support HasPendingNewline parameter
  - Old: `explicit raw_ldbg_ostream(std::string Prefix, raw_ostream &Os) : Prefix(std::move(Prefix)), Os(Os) { HasPendingNewline = true; }`
  - New: `explicit raw_ldbg_ostream(std::string Prefix, raw_ostream &Os, bool HasPendingNewline = true) : Prefix(std::move(Prefix)), Os(Os), HasPendingNewline(HasPendingNewline) {}`
  - Grep patterns: raw_ldbg_ostream, HasPendingNewline, RAIINewLineStream, DebugLog.h
- **[llvm]** VirtualFileSystem overlay now takes IntrusiveRefCntPtr<FileSystem> instead of reference
  - Old: `bool UseExternalNames, FileSystem &ExternalFS`
  - New: `bool UseExternalNames, IntrusiveRefCntPtr<FileSystem> ExternalFS`
  - Grep patterns: ExternalFS, IntrusiveRefCntPtr, VirtualFileSystem.h
- **[mlir]** ArmSME and ArmSVE intrinsic ops now require requiresArgAndResultAttrs parameter
  - Old: `requiresFastmath=*/0, requiresOpBundles=*/0`
  - New: `requiresFastmath=*/0, requiresArgAndResultAttrs=*/0, requiresOpBundles=*/0`
  - Grep patterns: requiresArgAndResultAttrs, ArmSMEIntrinsicOps.td, ArmSVE.td
- **[mlir]** Async execute operation now includes AutomaticAllocationScope trait
  - Old: `AttrSizedOperandSegments]>`
  - New: `AttrSizedOperandSegments, AutomaticAllocationScope]>`
  - Grep patterns: Async_ExecuteOp, AutomaticAllocationScope, AsyncOps.td
- **[mlir]** CallInterfaces now properly declare getCallableRegion method
  - Old: `"::mlir::Region *", "getCallableRegion">`
  - New: `"::mlir::Region *", "getCallableRegion">`
  - Grep patterns: getCallableRegion, CallInterfaces.td

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM IR intrinsic call attributes now require arg_attrs and res_attrs in LLVMOpBase
OLD_API: OptionalAttr<ArrayAttr>:$op_bundle_tags
NEW_API: (ins OptionalAttr<DictArrayAttr>:$arg_attrs, OptionalAttr<DictArrayAttr>:$res_attrs), OptionalAttr<ArrayAttr>:$op_bundle_tags
GREP_PATTERNS: LLVMOpBase, arg_attrs, res_attrs, op_bundle_tags
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV struct decorations API extended with StructDecorationInfo
OLD_API: ArrayRef<MemberDecorationInfo> memberDecorations = {}
NEW_API: ArrayRef<MemberDecorationInfo> memberDecorations = {}, ArrayRef<StructDecorationInfo> structDecorations = {}
GREP_PATTERNS: StructDecorationInfo, memberDecorations, structDecorations, getStructDecorations
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: EmitC dialect variable initial_value attribute replaces attrs
OLD_API: OptionalAttr<AnyAttr>:$attrs
NEW_API: OptionalAttr<EmitC_OpaqueOrTypedAttr>:$initial_value
GREP_PATTERNS: EmitC, initial_value, attrs
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM dialect adds module-level asm attribute accessor
OLD_API: (no getModuleLevelAsmAttrName method)
NEW_API: static StringRef getModuleLevelAsmAttrName() { return "llvm.module_asm"; }
GREP_PATTERNS: getModuleLevelAsmAttrName, llvm.module_asm
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM stmatrix intrinsics now use LdStMatrixEltType enum and require operand translation
OLD_API: int d = getSources().size()
NEW_API: auto operands = moduleTranslation.lookupValues(opInst.getOperands()); auto intId = getStMatrixIntrinsicId($layout, $sources.size(), $shape, $eltType)
GREP_PATTERNS: stmatrix, LdStMatrixEltType, getStMatrixIntrinsicId
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU dialect operations now support raw pointer sources and chunk_size attribute
OLD_API: (no chunk_size, limited source type support)
NEW_API: Optional<XeGPU_OffsetType>: $offsets, OptionalAttr<I64Attr>: $chunk_size, Type getSourceType(), TypedValue<xegpu::TensorDescType> getTensorDesc()
GREP_PATTERNS: XeGPU_GatherScatterSourceType, chunk_size, getSourceType, getTensorDesc
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SCF execute_region operation now supports no_inline attribute
OLD_API: (no no_inline attribute)
NEW_API: scf.execute_region -> i32 no_inline { ... }
GREP_PATTERNS: execute_region, no_inline
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC private clause lowering API extended with device type support
OLD_API: void addPrivatization(MLIRContext *, mlir::acc::PrivateOp op, ...)
NEW_API: void addPrivatization(MLIRContext *, mlir::acc::PrivateOp op, ...) with LoopParMode getDefaultOrDeviceTypeParallelism(DeviceType)
GREP_PATTERNS: addPrivatization, getDefaultOrDeviceTypeParallelism, DeviceTypeAttr
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Diagnostic registration now requires explicit context registration
OLD_API: (implicit registration)
NEW_API: void registerInContext(MLIRContext *ctx)
GREP_PATTERNS: registerInContext, Diagnostics.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Operation stream output now uses OpWithState wrapper for AsmState
OLD_API: raw_ostream &operator<<(raw_ostream &os, Operation *op)
NEW_API: class OpWithState { Operation *op; AsmState &state; }; raw_ostream &operator<<(raw_ostream &os, OpWithState)
GREP_PATTERNS: OpWithState, Operation.h, operator<<
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tool utilities now support buffer splitting with custom handlers
OLD_API: (no splitAndProcessBuffer)
NEW_API: LogicalResult splitAndProcessBuffer(std::unique_ptr<llvm::MemoryBuffer> originalBuffer, llvm::StringRef inputSplitMarker = kDefaultSplitMarker, llvm::StringRef outputSplitMarker = "")
GREP_PATTERNS: splitAndProcessBuffer, NoSourceChunkBufferHandler, ToolUtilities.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: CMake __SHORT_FILE__ definition disabled for Visual Studio builds
OLD_API: set_source_files_properties(${fn} PROPERTIES COMPILE_DEFINITIONS "__SHORT_FILE__=\"${short_name}\"")
NEW_API: if(NOT CMAKE_GENERATOR MATCHES "Visual Studio") ... set_property(SOURCE ${fn} APPEND PROPERTY COMPILE_DEFINITIONS __SHORT_FILE__="${short_name}")
GREP_PATTERNS: __SHORT_FILE__, LLVMProcessSources.cmake, CMAKE_GENERATOR
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: GCStrategy constructor and getGCStrategy now marked with LLVM_ABI
OLD_API: GCStrategy(); std::unique_ptr<GCStrategy> getGCStrategy(const StringRef Name)
NEW_API: LLVM_ABI GCStrategy(); LLVM_ABI std::unique_ptr<GCStrategy> getGCStrategy(const StringRef Name)
GREP_PATTERNS: GCStrategy, getGCStrategy, LLVM_ABI, GCStrategy.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IntrinsicInst deprecated alignment accessors removed
OLD_API: unsigned getDestAlignment() const; unsigned getSourceAlignment() const
NEW_API: (use getDestAlign() and getSourceAlign() instead)
GREP_PATTERNS: getDestAlignment, getSourceAlignment, getDestAlign, getSourceAlign, IntrinsicInst.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: NVVM denormal mode function name corrected from GetNVVMDenromMode to GetNVVMDenormMode
OLD_API: inline DenormalMode GetNVVMDenromMode(bool ShouldFTZ)
NEW_API: inline DenormalMode GetNVVMDenormMode(bool ShouldFTZ)
GREP_PATTERNS: GetNVVMDenromMode, GetNVVMDenormMode, NVVMIntrinsicUtils.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: RuntimeLibcalls getSupportedLibcallImpl now marked with LLVM_ABI
OLD_API: RTLIB::LibcallImpl getSupportedLibcallImpl(StringRef FuncName) const
NEW_API: LLVM_ABI RTLIB::LibcallImpl getSupportedLibcallImpl(StringRef FuncName) const
GREP_PATTERNS: getSupportedLibcallImpl, LLVM_ABI, RuntimeLibcalls.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DebugLog raw_ldbg_ostream constructor signature changed to support HasPendingNewline parameter
OLD_API: explicit raw_ldbg_ostream(std::string Prefix, raw_ostream &Os) : Prefix(std::move(Prefix)), Os(Os) { HasPendingNewline = true; }
NEW_API: explicit raw_ldbg_ostream(std::string Prefix, raw_ostream &Os, bool HasPendingNewline = true) : Prefix(std::move(Prefix)), Os(Os), HasPendingNewline(HasPendingNewline) {}
GREP_PATTERNS: raw_ldbg_ostream, HasPendingNewline, RAIINewLineStream, DebugLog.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: VirtualFileSystem overlay now takes IntrusiveRefCntPtr<FileSystem> instead of reference
OLD_API: bool UseExternalNames, FileSystem &ExternalFS
NEW_API: bool UseExternalNames, IntrusiveRefCntPtr<FileSystem> ExternalFS
GREP_PATTERNS: ExternalFS, IntrusiveRefCntPtr, VirtualFileSystem.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: any_isa template function now declared as friend in Any.h
OLD_API: (no friend declaration)
NEW_API: template <typename T> friend bool any_isa(const Any &Value)
GREP_PATTERNS: any_isa, Any.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ArmSME and ArmSVE intrinsic ops now require requiresArgAndResultAttrs parameter
OLD_API: requiresFastmath=*/0, requiresOpBundles=*/0
NEW_API: requiresFastmath=*/0, requiresArgAndResultAttrs=*/0, requiresOpBundles=*/0
GREP_PATTERNS: requiresArgAndResultAttrs, ArmSMEIntrinsicOps.td, ArmSVE.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Async execute operation now includes AutomaticAllocationScope trait
OLD_API: AttrSizedOperandSegments]>
NEW_API: AttrSizedOperandSegments, AutomaticAllocationScope]>
GREP_PATTERNS: Async_ExecuteOp, AutomaticAllocationScope, AsyncOps.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV conversion now includes emulateUnsupportedFloatTypes option
OLD_API: (no emulateUnsupportedFloatTypes field)
NEW_API: bool emulateUnsupportedFloatTypes{true}
GREP_PATTERNS: emulateUnsupportedFloatTypes, SPIRVConversion.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: CallInterfaces now properly declare getCallableRegion method
OLD_API: "::mlir::Region *", "getCallableRegion">
NEW_API: "::mlir::Region *", "getCallableRegion">
GREP_PATTERNS: getCallableRegion, CallInterfaces.td
---