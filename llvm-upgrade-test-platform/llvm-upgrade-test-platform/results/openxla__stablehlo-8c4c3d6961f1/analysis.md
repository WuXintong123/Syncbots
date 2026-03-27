# LLVM Changelog Analysis
**From:** 842377882a3f
**To:** 2c440232e261

## Breaking Changes

- **[llvm-ir]** DebugLoc API changed from DILocation* to DebugLoc in applyMergedLocation
  - Old: `Instruction::applyMergedLocation(DILocation *LocA, DILocation *LocB)`
  - New: `Instruction::applyMergedLocation(DebugLoc LocA, DebugLoc LocB)`
  - Grep patterns: applyMergedLocation
- **[llvm-ir]** ScopedDbgInfoFormatSetter template class removed from DebugProgramInstruction.h
  - Old: `ScopedDbgInfoFormatSetter<T>`
  - New: `N/A (use direct setNewDbgInfoFormatFlag calls)`
  - Grep patterns: ScopedDbgInfoFormatSetter
- **[llvm-ir]** IsNewDbgInfoFormat field and setIsNewDbgInfoFormat method removed from BasicBlock, Function, Module
  - Old: `bool IsNewDbgInfoFormat, void setIsNewDbgInfoFormat(bool)`
  - New: `void setNewDbgInfoFormatFlag(bool)`
  - Grep patterns: IsNewDbgInfoFormat, setIsNewDbgInfoFormat
- **[llvm-ir]** VectorBuilder header removed from llvm/IR/VectorBuilder.h
  - Old: `llvm::VectorBuilder class and all its methods`
  - New: `N/A (class removed entirely)`
  - Grep patterns: VectorBuilder, createVectorInstruction, createSimpleReduction
- **[llvm-ir]** Mangler.h HybridPatchableTargetSuffix changed from string_view to constexpr array
  - Old: `constexpr std::string_view HybridPatchableTargetSuffix = "$hp_target"`
  - New: `constexpr char HybridPatchableTargetSuffixArr[] = "$hp_target", constexpr std::string_view HybridPatchableTargetSuffix`
  - Grep patterns: HybridPatchableTargetSuffix
- **[mlir-transform]** Transform dialect attributes moved to separate TransformAttrs.td and TransformAttrs.h
  - Old: `Attributes defined inline in TransformOps.td`
  - New: `Attributes in TransformAttrs.td with generated TransformAttrs.h.inc`
  - Grep patterns: TransformAttrs.h, TransformAttrs.td, GET_ATTRDEF_CLASSES
- **[mlir-transform]** Transform pass operation now uses DictionaryAttr for options instead of string attributes
  - Old: `Pass options as space-separated string attributes`
  - New: `Pass options via DictionaryAttr with SSA-values or Transform Dialect params`
  - Grep patterns: transform.named_sequence, pass_options
- **[mlir-utils]** ReshapeOpsUtils.h variable name corrected in reshape logic
  - Old: `srcSubShape in reshape condition`
  - New: `resultSubShape in reshape condition`
  - Grep patterns: resultSubShape, srcSubShape
- **[llvm-support]** Compiler.h adds Cygwin to MVS platform check
  - Old: `defined(__MVS__)`
  - New: `defined(__MVS__) || defined(__CYGWIN__)`
  - Grep patterns: __CYGWIN__, __MVS__

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: DebugLoc API changed from DILocation* to DebugLoc in applyMergedLocation
OLD_API: Instruction::applyMergedLocation(DILocation *LocA, DILocation *LocB)
NEW_API: Instruction::applyMergedLocation(DebugLoc LocA, DebugLoc LocB)
GREP_PATTERNS: applyMergedLocation
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: New DebugLoc utility methods for location merging
OLD_API: N/A
NEW_API: DebugLoc::getMergedLocation(DebugLoc LocA, DebugLoc LocB), DebugLoc::getMergedLocations(ArrayRef<DebugLoc> Locs), DebugLoc::orElse(DebugLoc Other)
GREP_PATTERNS: getMergedLocation, getMergedLocations, orElse
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: ScopedDbgInfoFormatSetter template class removed from DebugProgramInstruction.h
OLD_API: ScopedDbgInfoFormatSetter<T>
NEW_API: N/A (use direct setNewDbgInfoFormatFlag calls)
GREP_PATTERNS: ScopedDbgInfoFormatSetter
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: IsNewDbgInfoFormat field and setIsNewDbgInfoFormat method removed from BasicBlock, Function, Module
OLD_API: bool IsNewDbgInfoFormat, void setIsNewDbgInfoFormat(bool)
NEW_API: void setNewDbgInfoFormatFlag(bool)
GREP_PATTERNS: IsNewDbgInfoFormat, setIsNewDbgInfoFormat
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: VectorBuilder header removed from llvm/IR/VectorBuilder.h
OLD_API: llvm::VectorBuilder class and all its methods
NEW_API: N/A (class removed entirely)
GREP_PATTERNS: VectorBuilder, createVectorInstruction, createSimpleReduction
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: AutoConvert.h API refactored with new function names and error handling
OLD_API: disablezOSAutoConversion, enablezOSAutoConversion, restorezOSStdHandleAutoConversion
NEW_API: disableAutoConversion, enableAutoConversion, restoreStdHandleAutoConversion, setFileTag, needConversion
GREP_PATTERNS: disablezOSAutoConversion, enablezOSAutoConversion, restorezOSStdHandleAutoConversion
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Mangler.h HybridPatchableTargetSuffix changed from string_view to constexpr array
OLD_API: constexpr std::string_view HybridPatchableTargetSuffix = "$hp_target"
NEW_API: constexpr char HybridPatchableTargetSuffixArr[] = "$hp_target", constexpr std::string_view HybridPatchableTargetSuffix
GREP_PATTERNS: HybridPatchableTargetSuffix
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Function::getVScaleValue() method added
OLD_API: N/A
NEW_API: unsigned Function::getVScaleValue() const
GREP_PATTERNS: getVScaleValue
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: NVVMIntrinsicUtils.h adds CTAGroupKind enum
OLD_API: N/A
NEW_API: enum class CTAGroupKind : uint8_t
GREP_PATTERNS: CTAGroupKind
---

CATEGORY: breaking
COMPONENT: mlir-llvm
SUMMARY: New ConvertOpInterfaceToLLVMPattern class for interface-based LLVM conversion
OLD_API: N/A
NEW_API: ConvertOpInterfaceToLLVMPattern<SourceOp>
GREP_PATTERNS: ConvertOpInterfaceToLLVMPattern
---

CATEGORY: breaking
COMPONENT: mlir-amdgpu
SUMMARY: New AMDGPU_ScaledExtPackedOp and AMDGPU_PackedScaledTruncOp operations added
OLD_API: N/A
NEW_API: amdgpu.scaled_ext_packed, amdgpu.packed_scaled_trunc
GREP_PATTERNS: scaled_ext_packed, PackedScaledTrunc
---

CATEGORY: breaking
COMPONENT: mlir-spirv
SUMMARY: SPIRV dialect adds new GL operations for bit manipulation and packing
OLD_API: N/A
NEW_API: spirv.GL.FindILsb, spirv.GL.FindSMsb, spirv.GL.PackHalf2x16, spirv.GL.UnpackHalf2x16
GREP_PATTERNS: FindILsb, FindSMsb, PackHalf2x16, UnpackHalf2x16
---

CATEGORY: breaking
COMPONENT: mlir-spirv
SUMMARY: SPIRV ImageRead operation definition added
OLD_API: N/A
NEW_API: spirv.ImageRead
GREP_PATTERNS: ImageRead
---

CATEGORY: breaking
COMPONENT: mlir-transform
SUMMARY: Transform dialect attributes moved to separate TransformAttrs.td and TransformAttrs.h
OLD_API: Attributes defined inline in TransformOps.td
NEW_API: Attributes in TransformAttrs.td with generated TransformAttrs.h.inc
GREP_PATTERNS: TransformAttrs.h, TransformAttrs.td, GET_ATTRDEF_CLASSES
---

CATEGORY: breaking
COMPONENT: mlir-transform
SUMMARY: Transform pass operation now uses DictionaryAttr for options instead of string attributes
OLD_API: Pass options as space-separated string attributes
NEW_API: Pass options via DictionaryAttr with SSA-values or Transform Dialect params
GREP_PATTERNS: transform.named_sequence, pass_options
---

CATEGORY: breaking
COMPONENT: mlir-amx
SUMMARY: AMX dialect conversion interface registration function added
OLD_API: N/A
NEW_API: registerConvertAMXToLLVMInterface(DialectRegistry &registry)
GREP_PATTERNS: registerConvertAMXToLLVMInterface
---

CATEGORY: breaking
COMPONENT: mlir-openacc
SUMMARY: OpenACC dialect adds utility functions for compute operations
OLD_API: N/A
NEW_API: getEnclosingComputeOp(mlir::Region &region), hasParallelismFlag(DeviceType), hasDefaultGangWorkerVector()
GREP_PATTERNS: getEnclosingComputeOp, hasParallelismFlag, hasDefaultGangWorkerVector
---

CATEGORY: breaking
COMPONENT: mlir-tosa
SUMMARY: TOSA utility function for checking unique constant scatter indices
OLD_API: N/A
NEW_API: hasUniqueConstantScatterIndices(ShapedType indicesType, ...)
GREP_PATTERNS: hasUniqueConstantScatterIndices
---

CATEGORY: breaking
COMPONENT: mlir-utils
SUMMARY: ReshapeOpsUtils.h variable name corrected in reshape logic
OLD_API: srcSubShape in reshape condition
NEW_API: resultSubShape in reshape condition
GREP_PATTERNS: resultSubShape, srcSubShape
---

CATEGORY: breaking
COMPONENT: mlir-xegpu
SUMMARY: XeGPU utility function for flattening values added
OLD_API: N/A
NEW_API: SmallVector<Value> flattenValues(ArrayRef<ValueRange> values)
GREP_PATTERNS: flattenValues
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: CMake option LLVM_ENABLE_DEBUGLOC_COVERAGE_TRACKING_COVERAGE_AND_ORIGIN added
OLD_API: LLVM_ENABLE_DEBUGLOC_COVERAGE_TRACKING set to COVERAGE only
NEW_API: LLVM_ENABLE_DEBUGLOC_COVERAGE_TRACKING can be COVERAGE_AND_ORIGIN to enable both coverage and origin tracking
GREP_PATTERNS: LLVM_ENABLE_DEBUGLOC_COVERAGE_TRACKING, LLVM_ENABLE_DEBUGLOC_ORIGIN_TRACKING
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: Compiler.h adds Cygwin to MVS platform check
OLD_API: defined(__MVS__)
NEW_API: defined(__MVS__) || defined(__CYGWIN__)
GREP_PATTERNS: __CYGWIN__, __MVS__
---