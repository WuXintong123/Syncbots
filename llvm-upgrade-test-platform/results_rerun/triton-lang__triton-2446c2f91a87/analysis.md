# LLVM Changelog Analysis
**From:** ebf5d9ef7de2
**To:** a992f29451b9

## Breaking Changes

- **[mlir]** DebugCounter API refactored from unsigned IDs to CounterInfo objects
  - Old: `DebugCounter::registerCounter(StringRef Name, StringRef Desc) -> unsigned`
  - New: `DebugCounter::registerCounter(CounterInfo *Info) -> void`
  - Grep patterns: registerCounter, shouldExecute, isCounterSet, getCounterState, setCounterState, getCounterId, getCounterInfo, LLVM_DEBUG_COUNTER_MACRO
- **[mlir]** DebugCounter macro changed from static unsigned to static CounterInfo
  - Old: `LLVM_DEBUG_COUNTER_MACRO(COUNTERNAME, DESC) expands to static unsigned VARNAME`
  - New: `LLVM_DEBUG_COUNTER_MACRO(COUNTERNAME, DESC) expands to static DebugCounter::CounterInfo VARNAME`
  - Grep patterns: LLVM_DEBUG_COUNTER_MACRO, DEBUG_COUNTER_MACRO
- **[llvm]** SetVector::contains() parameter type changed to const_arg_type
  - Old: `bool contains(const key_type &key) const`
  - New: `bool contains(const_arg_type key) const`
  - Grep patterns: SetVector::contains
- **[llvm]** Constants IntrusiveOperandsAllocMarker changed from 4 to 5
  - Old: `constexpr static IntrusiveOperandsAllocMarker AllocMarker{4}`
  - New: `constexpr static IntrusiveOperandsAllocMarker AllocMarker{5}`
  - Grep patterns: IntrusiveOperandsAllocMarker, AllocMarker
- **[llvm]** DIVariable bound type extended to include DIDerivedType
  - Old: `typedef PointerUnion<ConstantInt *, DIVariable *, DIExpression *> BoundType`
  - New: `typedef PointerUnion<ConstantInt *, DIVariable *, DIExpression *, DIDerivedType *> BoundType`
  - Grep patterns: BoundType, DIVariable, DIDerivedType
- **[llvm]** Hexagon intrinsic class definitions moved from IntrinsicsHexagonDep.td to IntrinsicsHexagon.td
  - Old: `Hexagon_custom_v16i32v64i1_v16i32v16i32_Intrinsic in IntrinsicsHexagonDep.td`
  - New: `Hexagon_custom_v16i32v64i1_v16i32v16i32_Intrinsic in IntrinsicsHexagon.td`
  - Grep patterns: Hexagon_custom_v16i32v64i1, Hexagon_custom_v32i32v128i1, Hexagon_widenvec_Intrinsic, IntrinsicsHexagon.td
- **[llvm]** DebugCounter header changed from UniqueVector to MapVector
  - Old: `#include "llvm/ADT/UniqueVector.h"`
  - New: `#include "llvm/ADT/MapVector.h"`
  - Grep patterns: DebugCounter.h, UniqueVector, MapVector
- **[llvm]** LSP Protocol header extended with MessageType and ShowMessageParams
  - Old: `No MessageType or ShowMessageParams in LSP Protocol`
  - New: `enum class MessageType and struct ShowMessageParams with toJSON() overloads`
  - Grep patterns: MessageType, ShowMessageParams, toJSON, LSP/Protocol.h
- **[mlir]** GPUToNVVM convertMMAToLLVMType() return type changed from LLVM::LLVMStructType to Type
  - Old: `LLVM::LLVMStructType convertMMAToLLVMType(gpu::MMAMatrixType type)`
  - New: `Type convertMMAToLLVMType(gpu::MMAMatrixType type)`
  - Grep patterns: convertMMAToLLVMType, GPUToNVVM
- **[mlir]** NVVM dialect extended with mbarrier and fence operations
  - Old: `Limited mbarrier support`
  - New: `MBarrierArriveExpectTxOp, MBarrierArriveDropExpectTxOp, MBarrierTryWaitOp with getIntrinsicIDAndArgs()`
  - Grep patterns: MBarrierArriveExpectTxOp, MBarrierArriveDropExpectTxOp, MBarrierTryWaitOp, getIntrinsicIDAndArgs, NVVMOps.td
- **[mlir]** OpenACC kernels operation extended with privatization and reduction support
  - Old: `Limited privatization in acc.kernels`
  - New: `addPrivatization(), addFirstPrivatization(), addReduction() methods`
  - Grep patterns: addPrivatization, addFirstPrivatization, addReduction, acc.kernels, OpenACCOps.td
- **[mlir]** OpenMP dialect extended with byref_element_type attribute
  - Old: `No byref_element_type in OpenMP ops`
  - New: `OptionalAttr<TypeAttr> byref_element_type and getDataPtrPtrRegionArg() method`
  - Grep patterns: byref_element_type, getDataPtrPtrRegionArg, OpenMPOps.td
- **[mlir]** XeGPU dialect renamed getLayoutAttr() to getDescLayoutAttr()
  - Old: `xegpu::DistributeLayoutAttr getLayoutAttr()`
  - New: `xegpu::DistributeLayoutAttr getDescLayoutAttr()`
  - Grep patterns: getLayoutAttr, getDescLayoutAttr, XeGPUOps.td
- **[mlir]** XeGPU load_nd, store_nd, prefetch_nd operations extended with optional layout attribute
  - Old: `No layout attribute in load_nd/store_nd/prefetch_nd`
  - New: `OptionalAttr<DistributeLayoutAttr> layout parameter`
  - Grep patterns: load_nd, store_nd, prefetch_nd, layout, XeGPUOps.td
- **[mlir]** PatternMatch replaceUsesWithIf() changed from non-virtual to virtual method
  - Old: `void replaceUsesWithIf(Value from, Value to, bool *allUsesReplaced = nullptr)`
  - New: `virtual void replaceUsesWithIf(Value from, Value to, bool *allUsesReplaced = nullptr)`
  - Grep patterns: replaceUsesWithIf, PatternMatch.h
- **[llvm]** CMake CrossCompile.cmake updated to properly escape LLVM_TABLEGEN_FLAGS
  - Old: `-DLLVM_TABLEGEN_FLAGS="${LLVM_TABLEGEN_FLAGS}"`
  - New: `-DLLVM_TABLEGEN_FLAGS="${llvm_tablegen_flags}" with string(REPLACE ";" "$<SEMICOLON>" llvm_tablegen_flags "${LLVM_TABLEGEN_FLAGS}")`
  - Grep patterns: LLVM_TABLEGEN_FLAGS, llvm_tablegen_flags, CrossCompile.cmake

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DebugCounter API refactored from unsigned IDs to CounterInfo objects
OLD_API: DebugCounter::registerCounter(StringRef Name, StringRef Desc) -> unsigned
NEW_API: DebugCounter::registerCounter(CounterInfo *Info) -> void
GREP_PATTERNS: registerCounter, shouldExecute, isCounterSet, getCounterState, setCounterState, getCounterId, getCounterInfo, LLVM_DEBUG_COUNTER_MACRO
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DebugCounter macro changed from static unsigned to static CounterInfo
OLD_API: LLVM_DEBUG_COUNTER_MACRO(COUNTERNAME, DESC) expands to static unsigned VARNAME
NEW_API: LLVM_DEBUG_COUNTER_MACRO(COUNTERNAME, DESC) expands to static DebugCounter::CounterInfo VARNAME
GREP_PATTERNS: LLVM_DEBUG_COUNTER_MACRO, DEBUG_COUNTER_MACRO
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: SetVector::contains() parameter type changed to const_arg_type
OLD_API: bool contains(const key_type &key) const
NEW_API: bool contains(const_arg_type key) const
GREP_PATTERNS: SetVector::contains
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: MapVector added [[nodiscard]] keys() and values() methods
OLD_API: MapVector iteration via Vector member
NEW_API: MapVector::keys() and MapVector::values() with [[nodiscard]] attribute
GREP_PATTERNS: MapVector::keys, MapVector::values
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Argument::getParamAlign() deprecation notice added
OLD_API: Argument::getParamAlign() (deprecated)
NEW_API: Use getParamAlign() instead (deprecation message updated)
GREP_PATTERNS: getParamAlign, Argument::
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Constants IntrusiveOperandsAllocMarker changed from 4 to 5
OLD_API: constexpr static IntrusiveOperandsAllocMarker AllocMarker{4}
NEW_API: constexpr static IntrusiveOperandsAllocMarker AllocMarker{5}
GREP_PATTERNS: IntrusiveOperandsAllocMarker, AllocMarker
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIVariable bound type extended to include DIDerivedType
OLD_API: typedef PointerUnion<ConstantInt *, DIVariable *, DIExpression *> BoundType
NEW_API: typedef PointerUnion<ConstantInt *, DIVariable *, DIExpression *, DIDerivedType *> BoundType
GREP_PATTERNS: BoundType, DIVariable, DIDerivedType
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Intrinsics::getOrInsertDeclaration() added with Type and ArrayRef parameters
OLD_API: Intrinsic::getDeclaration(Module *M, ID IID, ArrayRef<Type *> ArgTys)
NEW_API: Intrinsic::getOrInsertDeclaration(Module *M, ID IID, Type *RetTy, ArrayRef<Type *> ArgTys)
GREP_PATTERNS: getOrInsertDeclaration, getDeclaration, Intrinsics::
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Hexagon intrinsic class definitions moved from IntrinsicsHexagonDep.td to IntrinsicsHexagon.td
OLD_API: Hexagon_custom_v16i32v64i1_v16i32v16i32_Intrinsic in IntrinsicsHexagonDep.td
NEW_API: Hexagon_custom_v16i32v64i1_v16i32v16i32_Intrinsic in IntrinsicsHexagon.td
GREP_PATTERNS: Hexagon_custom_v16i32v64i1, Hexagon_custom_v32i32v128i1, Hexagon_widenvec_Intrinsic, IntrinsicsHexagon.td
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: RuntimeLibcalls added darwinHasMemsetPattern() helper function
OLD_API: No darwinHasMemsetPattern function
NEW_API: static bool darwinHasMemsetPattern(const Triple &TT)
GREP_PATTERNS: darwinHasMemsetPattern, RuntimeLibcalls
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: AllocToken support header added with getAllocTokenModeAsString()
OLD_API: No AllocToken.h header
NEW_API: llvm/Support/AllocToken.h with getAllocTokenModeAsString(AllocTokenMode Mode)
GREP_PATTERNS: getAllocTokenModeAsString, AllocTokenMode, AllocToken.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DebugCounter header changed from UniqueVector to MapVector
OLD_API: #include "llvm/ADT/UniqueVector.h"
NEW_API: #include "llvm/ADT/MapVector.h"
GREP_PATTERNS: DebugCounter.h, UniqueVector, MapVector
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Hash.h header added with KCFI hash algorithm support
OLD_API: No Hash.h header with KCFI functions
NEW_API: llvm/Support/Hash.h with KCFIHashAlgorithm enum and getKCFITypeID()
GREP_PATTERNS: KCFIHashAlgorithm, getKCFITypeID, parseKCFIHashAlgorithm, stringifyKCFIHashAlgorithm
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: LSP Protocol header extended with MessageType and ShowMessageParams
OLD_API: No MessageType or ShowMessageParams in LSP Protocol
NEW_API: enum class MessageType and struct ShowMessageParams with toJSON() overloads
GREP_PATTERNS: MessageType, ShowMessageParams, toJSON, LSP/Protocol.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Target opcodes added COPY_LANEMASK
OLD_API: No COPY_LANEMASK opcode
NEW_API: HANDLE_TARGET_OPCODE(COPY_LANEMASK) in TargetOpcodes.def
GREP_PATTERNS: COPY_LANEMASK, TargetOpcodes.def
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IntegerRelation added constraint access methods atConstraint64() and atConstraint()
OLD_API: Direct access to constraint matrix via internal methods
NEW_API: inline int64_t atConstraint64(unsigned i, unsigned j) const and inline DynamicAPInt &atConstraint(unsigned i, unsigned j)
GREP_PATTERNS: atConstraint64, atConstraint, IntegerRelation
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IntegerRelation added removeConstraint() and pruneOrthogonalConstraints()
OLD_API: No removeConstraint or pruneOrthogonalConstraints methods
NEW_API: void removeConstraint(unsigned pos) and void pruneOrthogonalConstraints(unsigned pos)
GREP_PATTERNS: removeConstraint, pruneOrthogonalConstraints, IntegerRelation
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPUToNVVM convertMMAToLLVMType() return type changed from LLVM::LLVMStructType to Type
OLD_API: LLVM::LLVMStructType convertMMAToLLVMType(gpu::MMAMatrixType type)
NEW_API: Type convertMMAToLLVMType(gpu::MMAMatrixType type)
GREP_PATTERNS: convertMMAToLLVMType, GPUToNVVM
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMCommon VectorPattern added isUnsupportedFloatingPointType() helper
OLD_API: getFloatingPointType() static method
NEW_API: bool isUnsupportedFloatingPointType(const TypeConverter &typeConverter, Type type)
GREP_PATTERNS: isUnsupportedFloatingPointType, getFloatingPointType, VectorPattern.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU dialect added type definitions for TDMBase and TDMDescriptor
OLD_API: No AMDGPU type definitions
NEW_API: AMDGPU_TDMBaseType and AMDGPU_TDMDescriptorType with useDefaultTypePrinterParser
GREP_PATTERNS: AMDGPU_TDMBaseType, AMDGPU_TDMDescriptorType, useDefaultTypePrinterParser, AMDGPU.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: EmitC dialect added hasSideEffects() method to operations
OLD_API: No hasSideEffects() in EmitC ops
NEW_API: bool hasSideEffects() method in EmitC.td operations
GREP_PATTERNS: hasSideEffects, EmitC.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM dialect extended with mbarrier and fence operations
OLD_API: Limited mbarrier support
NEW_API: MBarrierArriveExpectTxOp, MBarrierArriveDropExpectTxOp, MBarrierTryWaitOp with getIntrinsicIDAndArgs()
GREP_PATTERNS: MBarrierArriveExpectTxOp, MBarrierArriveDropExpectTxOp, MBarrierTryWaitOp, getIntrinsicIDAndArgs, NVVMOps.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM dialect added PermuteOp and extended ConvertF32x2 operations
OLD_API: Limited permute and convert operations
NEW_API: PermuteOp with getIntrinsicIDAndArgs() and extended ConvertF32x2 with optional random_bits
GREP_PATTERNS: PermuteOp, ConvertF32x2, getIntrinsicIDAndArgs, NVVMOps.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM MMA operations refactored with new intrinsic ID generation
OLD_API: getIntrinsicID() method on MMA ops
NEW_API: static getIntrinsicID() and getIntrinsicIDAndArgs() methods with metadata and kind parameters
GREP_PATTERNS: MmaSpOp, getIntrinsicID, getIntrinsicIDAndArgs, MMA_SP_SYNC, NVVMOps.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ROCDL dialect added getAccessedOperands() method
OLD_API: No getAccessedOperands() in ROCDL ops
NEW_API: ::llvm::SmallVector<::mlir::Value> getAccessedOperands()
GREP_PATTERNS: getAccessedOperands, ROCDLOps.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC dialect refactored routine operation with new attributes and methods
OLD_API: Optional<I1> ifCond, selfCond in acc.routine
NEW_API: UnitAttr selfAttr and combined attribute with addSeq(), addVector(), addWorker(), addGang() methods
GREP_PATTERNS: acc.routine, selfAttr, combined, addSeq, addVector, addWorker, addGang, OpenACCOps.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC kernels operation extended with privatization and reduction support
OLD_API: Limited privatization in acc.kernels
NEW_API: addPrivatization(), addFirstPrivatization(), addReduction() methods
GREP_PATTERNS: addPrivatization, addFirstPrivatization, addReduction, acc.kernels, OpenACCOps.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC routine operation added create() factory method
OLD_API: Standard op construction
NEW_API: static RoutineOp create(OpBuilder &builder, StringRef sym_name, SymbolRefAttr func_name, bool implicit)
GREP_PATTERNS: RoutineOp::create, OpenACCOps.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenMP dialect extended with byref_element_type attribute
OLD_API: No byref_element_type in OpenMP ops
NEW_API: OptionalAttr<TypeAttr> byref_element_type and getDataPtrPtrRegionArg() method
GREP_PATTERNS: byref_element_type, getDataPtrPtrRegionArg, OpenMPOps.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tensor dialect extended empty operation with sizes parameter
OLD_API: tensor.empty without sizes operand
NEW_API: tensor.empty with ArrayRef<OpFoldResult> sizes parameter
GREP_PATTERNS: tensor.empty, sizes, TensorOps.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU dialect renamed getLayoutAttr() to getDescLayoutAttr()
OLD_API: xegpu::DistributeLayoutAttr getLayoutAttr()
NEW_API: xegpu::DistributeLayoutAttr getDescLayoutAttr()
GREP_PATTERNS: getLayoutAttr, getDescLayoutAttr, XeGPUOps.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU load_nd, store_nd, prefetch_nd operations extended with optional layout attribute
OLD_API: No layout attribute in load_nd/store_nd/prefetch_nd
NEW_API: OptionalAttr<DistributeLayoutAttr> layout parameter
GREP_PATTERNS: load_nd, store_nd, prefetch_nd, layout, XeGPUOps.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU dpas operation extended with layout attributes for operands
OLD_API: dpas without layout attributes
NEW_API: OptionalAttr<DistributeLayoutAttr> layout_a, layout_b, layout_cd parameters
GREP_PATTERNS: dpas, layout_a, layout_b, layout_cd, XeGPUOps.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: PatternMatch replaceUsesWithIf() changed from non-virtual to virtual method
OLD_API: void replaceUsesWithIf(Value from, Value to, bool *allUsesReplaced = nullptr)
NEW_API: virtual void replaceUsesWithIf(Value from, Value to, bool *allUsesReplaced = nullptr)
GREP_PATTERNS: replaceUsesWithIf, PatternMatch.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DialectConversion ConversionPatternRewriter added replaceUsesWithIf() override
OLD_API: No replaceUsesWithIf() in ConversionPatternRewriter
NEW_API: void replaceUsesWithIf(Value from, Value to, bool *allUsesReplaced = nullptr) override and void replaceUsesWithIf(Value from, ValueRange to, bool *allUsesReplaced = nullptr)
GREP_PATTERNS: ConversionPatternRewriter, replaceUsesWithIf, DialectConversion.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: CMake CrossCompile.cmake updated to properly escape LLVM_TABLEGEN_FLAGS
OLD_API: -DLLVM_TABLEGEN_FLAGS="${LLVM_TABLEGEN_FLAGS}"
NEW_API: -DLLVM_TABLEGEN_FLAGS="${llvm_tablegen_flags}" with string(REPLACE ";" "$<SEMICOLON>" llvm_tablegen_flags "${LLVM_TABLEGEN_FLAGS}")
GREP_PATTERNS: LLVM_TABLEGEN_FLAGS, llvm_tablegen_flags, CrossCompile.cmake
---