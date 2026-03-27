# LLVM Changelog Analysis
**From:** 03f616eb3acf
**To:** 1506ba95d7c3

## Breaking Changes

- **[llvm-ir]** Removed IsNewDbgInfoFormat field and related methods from BasicBlock
  - Old: `BasicBlock::IsNewDbgInfoFormat, BasicBlock::setIsNewDbgInfoFormat, BasicBlock::setNewDbgInfoFormatFlag`
  - New: `(removed - debug info format now handled differently)`
  - Grep patterns: IsNewDbgInfoFormat, setIsNewDbgInfoFormat, setNewDbgInfoFormatFlag
- **[llvm-ir]** Removed IsNewDbgInfoFormat field and related methods from Function
  - Old: `Function::IsNewDbgInfoFormat, Function::setIsNewDbgInfoFormat, Function::setNewDbgInfoFormatFlag`
  - New: `(removed - debug info format now handled differently)`
  - Grep patterns: IsNewDbgInfoFormat, setIsNewDbgInfoFormat, setNewDbgInfoFormatFlag
- **[llvm-ir]** Removed IsNewDbgInfoFormat field and related methods from Module
  - Old: `Module::IsNewDbgInfoFormat, Module::setIsNewDbgInfoFormat, Module::setNewDbgInfoFormatFlag`
  - New: `(removed - debug info format now handled differently)`
  - Grep patterns: IsNewDbgInfoFormat, setIsNewDbgInfoFormat, setNewDbgInfoFormatFlag
- **[llvm-ir]** Removed ScopedDbgInfoFormatSetter template class
  - Old: `ScopedDbgInfoFormatSetter<T>`
  - New: `(removed - use alternative debug info format management)`
  - Grep patterns: ScopedDbgInfoFormatSetter
- **[llvm-ir]** Changed applyMergedLocation signature to use DebugLoc instead of DILocation pointers
  - Old: `Instruction::applyMergedLocation(DILocation *LocA, DILocation *LocB)`
  - New: `Instruction::applyMergedLocation(DebugLoc LocA, DebugLoc LocB)`
  - Grep patterns: applyMergedLocation
- **[llvm-ir]** Changed CreateVScale signature to take Type instead of Constant
  - Old: `IRBuilder::CreateVScale(Constant *Scaling, const Twine &Name)`
  - New: `IRBuilder::CreateVScale(Type *Ty, const Twine &Name)`
  - Grep patterns: CreateVScale
- **[llvm-ir]** Renamed CreateElementCount and CreateTypeSize parameter from DstType to Ty
  - Old: `IRBuilder::CreateElementCount(Type *DstType, ElementCount EC), IRBuilder::CreateTypeSize(Type *DstType, TypeSize Size)`
  - New: `IRBuilder::CreateElementCount(Type *Ty, ElementCount EC), IRBuilder::CreateTypeSize(Type *Ty, TypeSize Size)`
  - Grep patterns: CreateElementCount, CreateTypeSize
- **[llvm-ir]** Moved getAlignment from GlobalObject to GlobalVariable
  - Old: `GlobalObject::getAlignment()`
  - New: `GlobalVariable::getAlignment()`
  - Grep patterns: getAlignment
- **[llvm-ir]** Changed HybridPatchableTargetSuffix from constexpr string_view to array-based definition
  - Old: `constexpr std::string_view HybridPatchableTargetSuffix = "$hp_target"`
  - New: `constexpr char HybridPatchableTargetSuffixArr[], constexpr std::string_view HybridPatchableTargetSuffix`
  - Grep patterns: HybridPatchableTargetSuffix
- **[llvm-ir]** Removed VectorBuilder header and class
  - Old: `llvm/IR/VectorBuilder.h, VectorBuilder class`
  - New: `(removed - use IRBuilder directly or alternative)`
  - Grep patterns: VectorBuilder, llvm/IR/VectorBuilder.h
- **[llvm-support]** Renamed z/OS auto-conversion functions to generic names
  - Old: `disablezOSAutoConversion, enablezOSAutoConversion, restorezOSStdHandleAutoConversion`
  - New: `disableAutoConversion, enableAutoConversion, restoreStdHandleAutoConversion`
  - Grep patterns: disablezOSAutoConversion, enablezOSAutoConversion, restorezOSStdHandleAutoConversion
- **[llvm-support]** Changed AutoConvert header include from ErrorOr to Error
  - Old: `#include "llvm/Support/ErrorOr.h"`
  - New: `#include "llvm/Support/Error.h"`
  - Grep patterns: AutoConvert.h
- **[llvm-support]** Removed kValue > 0 check from MathExtras static_assert
  - Old: `static_assert(kValue > 0 && llvm::isPowerOf2_64(kValue), ...)`
  - New: `static_assert(llvm::isPowerOf2_64(kValue), ...)`
  - Grep patterns: isPowerOf2_64
- **[llvm-cmake]** Removed PURE_WINDOWS CMake variable, replaced with WIN32
  - Old: `PURE_WINDOWS CMake variable`
  - New: `WIN32 CMake variable`
  - Grep patterns: PURE_WINDOWS
- **[mlir-transform]** Changed Transform pass options from string attributes to DictionaryAttr
  - Old: `Pass options as space-separated string attributes`
  - New: `Pass options via DictionaryAttr with SSA values or attributes`
  - Grep patterns: DictionaryAttr
- **[mlir-scf]** Renamed tileSize parameter to tileSizes in TileUsingInterface
  - Old: `ArrayRef<OpFoldResult> tileSize`
  - New: `ArrayRef<OpFoldResult> tileSizes`
  - Grep patterns: tileSize
- **[mlir-reshape]** Fixed variable name in ReshapeOpsUtils from srcSubShape to resultSubShape
  - Old: `llvm::count_if(srcSubShape, ShapedType::isDynamic)`
  - New: `llvm::count_if(resultSubShape, ShapedType::isDynamic)`
  - Grep patterns: srcSubShape, resultSubShape

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Removed IsNewDbgInfoFormat field and related methods from BasicBlock
OLD_API: BasicBlock::IsNewDbgInfoFormat, BasicBlock::setIsNewDbgInfoFormat, BasicBlock::setNewDbgInfoFormatFlag
NEW_API: (removed - debug info format now handled differently)
GREP_PATTERNS: IsNewDbgInfoFormat, setIsNewDbgInfoFormat, setNewDbgInfoFormatFlag
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Removed IsNewDbgInfoFormat field and related methods from Function
OLD_API: Function::IsNewDbgInfoFormat, Function::setIsNewDbgInfoFormat, Function::setNewDbgInfoFormatFlag
NEW_API: (removed - debug info format now handled differently)
GREP_PATTERNS: IsNewDbgInfoFormat, setIsNewDbgInfoFormat, setNewDbgInfoFormatFlag
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Removed IsNewDbgInfoFormat field and related methods from Module
OLD_API: Module::IsNewDbgInfoFormat, Module::setIsNewDbgInfoFormat, Module::setNewDbgInfoFormatFlag
NEW_API: (removed - debug info format now handled differently)
GREP_PATTERNS: IsNewDbgInfoFormat, setIsNewDbgInfoFormat, setNewDbgInfoFormatFlag
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Removed ScopedDbgInfoFormatSetter template class
OLD_API: ScopedDbgInfoFormatSetter<T>
NEW_API: (removed - use alternative debug info format management)
GREP_PATTERNS: ScopedDbgInfoFormatSetter
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Changed applyMergedLocation signature to use DebugLoc instead of DILocation pointers
OLD_API: Instruction::applyMergedLocation(DILocation *LocA, DILocation *LocB)
NEW_API: Instruction::applyMergedLocation(DebugLoc LocA, DebugLoc LocB)
GREP_PATTERNS: applyMergedLocation
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Added new DebugLoc utility methods getMergedLocation and getMergedLocations
OLD_API: (none - new methods)
NEW_API: DebugLoc::getMergedLocation, DebugLoc::getMergedLocations, DebugLoc::orElse
GREP_PATTERNS: getMergedLocation, getMergedLocations, orElse
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Changed CreateVScale signature to take Type instead of Constant
OLD_API: IRBuilder::CreateVScale(Constant *Scaling, const Twine &Name)
NEW_API: IRBuilder::CreateVScale(Type *Ty, const Twine &Name)
GREP_PATTERNS: CreateVScale
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Renamed CreateElementCount and CreateTypeSize parameter from DstType to Ty
OLD_API: IRBuilder::CreateElementCount(Type *DstType, ElementCount EC), IRBuilder::CreateTypeSize(Type *DstType, TypeSize Size)
NEW_API: IRBuilder::CreateElementCount(Type *Ty, ElementCount EC), IRBuilder::CreateTypeSize(Type *Ty, TypeSize Size)
GREP_PATTERNS: CreateElementCount, CreateTypeSize
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Moved getAlignment from GlobalObject to GlobalVariable
OLD_API: GlobalObject::getAlignment()
NEW_API: GlobalVariable::getAlignment()
GREP_PATTERNS: getAlignment
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Added getAlign, setAlignment methods to Function
OLD_API: (none - new methods)
NEW_API: Function::getAlign(), Function::setAlignment(Align), Function::setAlignment(MaybeAlign)
GREP_PATTERNS: getAlign, setAlignment
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Added getAlign, setAlignment methods to GlobalVariable
OLD_API: (none - new methods)
NEW_API: GlobalVariable::getAlign(), GlobalVariable::setAlignment(Align), GlobalVariable::setAlignment(MaybeAlign)
GREP_PATTERNS: getAlign, setAlignment
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Changed HybridPatchableTargetSuffix from constexpr string_view to array-based definition
OLD_API: constexpr std::string_view HybridPatchableTargetSuffix = "$hp_target"
NEW_API: constexpr char HybridPatchableTargetSuffixArr[], constexpr std::string_view HybridPatchableTargetSuffix
GREP_PATTERNS: HybridPatchableTargetSuffix
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Removed VectorBuilder header and class
OLD_API: llvm/IR/VectorBuilder.h, VectorBuilder class
NEW_API: (removed - use IRBuilder directly or alternative)
GREP_PATTERNS: VectorBuilder, llvm/IR/VectorBuilder.h
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: Renamed z/OS auto-conversion functions to generic names
OLD_API: disablezOSAutoConversion, enablezOSAutoConversion, restorezOSStdHandleAutoConversion
NEW_API: disableAutoConversion, enableAutoConversion, restoreStdHandleAutoConversion
GREP_PATTERNS: disablezOSAutoConversion, enablezOSAutoConversion, restorezOSStdHandleAutoConversion
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: Added new file tag function to AutoConvert header
OLD_API: (none - new function)
NEW_API: setFileTag(int FD, int CCSID, bool Text)
GREP_PATTERNS: setFileTag
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: Added needConversion function to AutoConvert header
OLD_API: (none - new function)
NEW_API: needConversion(const char *FileName, const int FD)
GREP_PATTERNS: needConversion
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: Changed AutoConvert header include from ErrorOr to Error
OLD_API: #include "llvm/Support/ErrorOr.h"
NEW_API: #include "llvm/Support/Error.h"
GREP_PATTERNS: AutoConvert.h
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: Removed kValue > 0 check from MathExtras static_assert
OLD_API: static_assert(kValue > 0 && llvm::isPowerOf2_64(kValue), ...)
NEW_API: static_assert(llvm::isPowerOf2_64(kValue), ...)
GREP_PATTERNS: isPowerOf2_64
---

CATEGORY: breaking
COMPONENT: llvm-cmake
SUMMARY: Removed PURE_WINDOWS CMake variable, replaced with WIN32
OLD_API: PURE_WINDOWS CMake variable
NEW_API: WIN32 CMake variable
GREP_PATTERNS: PURE_WINDOWS
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: Added Cygwin to compiler detection macro
OLD_API: defined(__MVS__)
NEW_API: defined(__MVS__) || defined(__CYGWIN__)
GREP_PATTERNS: __CYGWIN__
---

CATEGORY: breaking
COMPONENT: mlir-llvm
SUMMARY: Added ConvertOpInterfaceToLLVMPattern class for interface-based LLVM conversion
OLD_API: (none - new class)
NEW_API: ConvertOpInterfaceToLLVMPattern
GREP_PATTERNS: ConvertOpInterfaceToLLVMPattern
---

CATEGORY: breaking
COMPONENT: mlir-amdgpu
SUMMARY: Added scaled_ext_packed operation to AMDGPU dialect
OLD_API: (none - new op)
NEW_API: amdgpu.scaled_ext_packed
GREP_PATTERNS: scaled_ext_packed, ScaledExtPackedOp
---

CATEGORY: breaking
COMPONENT: mlir-amdgpu
SUMMARY: Added packed_scaled_trunc operation to AMDGPU dialect
OLD_API: (none - new op)
NEW_API: amdgpu.packed_scaled_trunc
GREP_PATTERNS: packed_scaled_trunc, PackedScaledTruncOp
---

CATEGORY: breaking
COMPONENT: mlir-arith
SUMMARY: Added upcast and downcast operations with scaling to Arith dialect
OLD_API: (none - new ops)
NEW_API: arith.upcast_scaled, arith.downcast_scaled
GREP_PATTERNS: upcast_scaled, downcast_scaled
---

CATEGORY: breaking
COMPONENT: mlir-arith
SUMMARY: Added populateExpandScalingExtTruncPatterns to Arith transforms
OLD_API: (none - new function)
NEW_API: populateExpandScalingExtTruncPatterns
GREP_PATTERNS: populateExpandScalingExtTruncPatterns
---

CATEGORY: breaking
COMPONENT: mlir-amx
SUMMARY: Added registerConvertAMXToLLVMInterface function
OLD_API: (none - new function)
NEW_API: registerConvertAMXToLLVMInterface
GREP_PATTERNS: registerConvertAMXToLLVMInterface
---

CATEGORY: breaking
COMPONENT: mlir-spirv
SUMMARY: Added CooperativeMatrixType methods for shape and element type
OLD_API: (none - new methods)
NEW_API: CooperativeMatrixType::getShape, CooperativeMatrixType::hasRank, CooperativeMatrixType::cloneWith
GREP_PATTERNS: getShape, hasRank, cloneWith
---

CATEGORY: breaking
COMPONENT: mlir-spirv
SUMMARY: Added operator ShapedType to CooperativeMatrixType
OLD_API: (none - new operator)
NEW_API: CooperativeMatrixType::operator ShapedType()
GREP_PATTERNS: operator ShapedType
---

CATEGORY: breaking
COMPONENT: mlir-spirv
SUMMARY: Added OpImageRead definition to SPIRV dialect
OLD_API: (none - new op)
NEW_API: spirv.ImageRead
GREP_PATTERNS: ImageRead
---

CATEGORY: breaking
COMPONENT: mlir-spirv
SUMMARY: Added GL Pack/UnpackHalf2x16 operations to SPIRV dialect
OLD_API: (none - new ops)
NEW_API: spirv.GL.PackHalf2x16, spirv.GL.UnpackHalf2x16
GREP_PATTERNS: PackHalf2x16, UnpackHalf2x16
---

CATEGORY: breaking
COMPONENT: mlir-spirv
SUMMARY: Added GL FindILsb and FindSMsb operations to SPIRV dialect
OLD_API: (none - new ops)
NEW_API: spirv.GL.FindILsb, spirv.GL.FindSMsb
GREP_PATTERNS: FindILsb, FindSMsb
---

CATEGORY: breaking
COMPONENT: mlir-spirv
SUMMARY: Added bfloat16 support to SPIRV dialect
OLD_API: (none - new support)
NEW_API: (bfloat16 type support in SPIRV)
GREP_PATTERNS: bfloat16
---

CATEGORY: breaking
COMPONENT: mlir-transform
SUMMARY: Added Transform dialect attributes with TableGen generation
OLD_API: (none - new attributes)
NEW_API: TransformAttrs.h.inc, TransformAttrs.cpp.inc, Transform_Attr base class
GREP_PATTERNS: TransformAttrs, Transform_Attr
---

CATEGORY: breaking
COMPONENT: mlir-transform
SUMMARY: Changed Transform pass options from string attributes to DictionaryAttr
OLD_API: Pass options as space-separated string attributes
NEW_API: Pass options via DictionaryAttr with SSA values or attributes
GREP_PATTERNS: DictionaryAttr
---

CATEGORY: breaking
COMPONENT: mlir-opencc
SUMMARY: Added getEnclosingComputeOp function to OpenACC dialect
OLD_API: (none - new function)
NEW_API: getEnclosingComputeOp(mlir::Region &region)
GREP_PATTERNS: getEnclosingComputeOp
---

CATEGORY: breaking
COMPONENT: mlir-opencc
SUMMARY: Added hasParallelismFlag and hasDefaultGangWorkerVector functions to OpenACC
OLD_API: (none - new functions)
NEW_API: hasParallelismFlag(DeviceType), hasDefaultGangWorkerVector()
GREP_PATTERNS: hasParallelismFlag, hasDefaultGangWorkerVector
---

CATEGORY: breaking
COMPONENT: mlir-scf
SUMMARY: Renamed tileSize parameter to tileSizes in TileUsingInterface
OLD_API: ArrayRef<OpFoldResult> tileSize
NEW_API: ArrayRef<OpFoldResult> tileSizes
GREP_PATTERNS: tileSize
---

CATEGORY: breaking
COMPONENT: mlir-scf
SUMMARY: Added replacements and mergeOps fields to TileUsingInterface result
OLD_API: (none - new fields)
NEW_API: SmallVector<Value> replacements, SmallVector<Operation *> mergeOps
GREP_PATTERNS: replacements, mergeOps
---

CATEGORY: breaking
COMPONENT: mlir-tosa
SUMMARY: Added hasUniqueConstantScatterIndices function to Tosa conversion utils
OLD_API: (none - new function)
NEW_API: hasUniqueConstantScatterIndices(ShapedType indicesType, ...)
GREP_PATTERNS: hasUniqueConstantScatterIndices
---

CATEGORY: breaking
COMPONENT: mlir-xegpu
SUMMARY: Added flattenValues function to XeGPU utils
OLD_API: (none - new function)
NEW_API: flattenValues(ArrayRef<ValueRange> values)
GREP_PATTERNS: flattenValues
---

CATEGORY: breaking
COMPONENT: mlir-ir
SUMMARY: Added getF8E8M0Type to Builders
OLD_API: (none - new method)
NEW_API: Builders::getF8E8M0Type()
GREP_PATTERNS: getF8E8M0Type
---

CATEGORY: breaking
COMPONENT: mlir-lsp
SUMMARY: Added workDoneProgress field to LSP Protocol
OLD_API: (none - new field)
NEW_API: workDoneProgress = false
GREP_PATTERNS: workDoneProgress
---

CATEGORY: breaking
COMPONENT: mlir-llvm
SUMMARY: Added reciprocal_estimates attribute to LLVM dialect ops
OLD_API: (none - new attribute)
NEW_API: OptionalAttr<StrAttr>:$reciprocal_estimates
GREP_PATTERNS: reciprocal_estimates
---

CATEGORY: breaking
COMPONENT: mlir-nvvm
SUMMARY: Added CTAGroupKind enum to NVVMIntrinsicUtils
OLD_API: (none - new enum)
NEW_API: enum class CTAGroupKind : uint8_t
GREP_PATTERNS: CTAGroupKind
---

CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: Added includes function template to STLExtras
OLD_API: (none - new function)
NEW_API: includes(R1 &&Range1, R2 &&Range2), includes(R1 &&Range1, R2 &&Range2, Compare &&C)
GREP_PATTERNS: includes
---

CATEGORY: breaking
COMPONENT: mlir-reshape
SUMMARY: Fixed variable name in ReshapeOpsUtils from srcSubShape to resultSubShape
OLD_API: llvm::count_if(srcSubShape, ShapedType::isDynamic)
NEW_API: llvm::count_if(resultSubShape, ShapedType::isDynamic)
GREP_PATTERNS: srcSubShape, resultSubShape
---