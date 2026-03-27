# LLVM Changelog Analysis
**From:** 41cece8c8639
**To:** 5e26fb169936

## Breaking Changes

- **[mlir/tosa]** TOSA profile validation moved from Passes.h to separate TargetEnv and ProfileCompliance headers
  - Old: `mlir::tosa::ValidationOptions in Passes.h`
  - New: `mlir::tosa::TargetEnv in TargetEnv.h and mlir::tosa::TosaProfileCompliance in TosaProfileCompliance.h`
  - Grep patterns: ValidationOptions, strictOperationSpecAlignment, enableStrictOperationSpecAlignment, TosaProfileType
- **[mlir/tosa]** TOSA enums and availability interfaces now generated via TableGen
  - Old: `Manual enum definitions in TosaOps.td`
  - New: `TosaEnums.h.inc, TosaEnums.cpp.inc, TosaAvailability.h.inc, TosaAvailability.cpp.inc generated from TosaOpBase.td`
  - Grep patterns: TosaEnums.h.inc, TosaAvailability.h.inc, TosaOpAvailabilityImpl.inc, mlir_tablegen
- **[mlir/linalg]** Linalg structured ops builder signature changed to use std::nullopt and ArrayRef<NamedAttribute>
  - Old: `buildStructuredOp with explicit operand lists`
  - New: `buildStructuredOp with std::nullopt for optional operands and ArrayRef<NamedAttribute> for attributes`
  - Grep patterns: buildStructuredOp, std::nullopt, ArrayRef<NamedAttribute>
- **[mlir/emitc]** EmitC cast operation no longer requires SameOperandsAndResultShape trait
  - Old: `EmitC_CastOp with SameOperandsAndResultShape trait`
  - New: `EmitC_CastOp without SameOperandsAndResultShape trait`
  - Grep patterns: EmitC_CastOp, SameOperandsAndResultShape
- **[mlir/tosa]** TOSA TableGen base classes refactored for profile/extension availability
  - Old: `TosaProfileType I32EnumAttr in Passes.td`
  - New: `Tosa_I32Enum, Tosa_I32EnumAttr, Profile, Extension availability classes in TosaOpBase.td`
  - Grep patterns: Tosa_I32Enum, Tosa_I32EnumAttr, Profile, Extension, queryFnRetType, instanceType

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir/tosa
SUMMARY: TOSA profile validation moved from Passes.h to separate TargetEnv and ProfileCompliance headers
OLD_API: mlir::tosa::ValidationOptions in Passes.h
NEW_API: mlir::tosa::TargetEnv in TargetEnv.h and mlir::tosa::TosaProfileCompliance in TosaProfileCompliance.h
GREP_PATTERNS: ValidationOptions, strictOperationSpecAlignment, enableStrictOperationSpecAlignment, TosaProfileType
---

CATEGORY: breaking
COMPONENT: mlir/tosa
SUMMARY: TOSA enums and availability interfaces now generated via TableGen
OLD_API: Manual enum definitions in TosaOps.td
NEW_API: TosaEnums.h.inc, TosaEnums.cpp.inc, TosaAvailability.h.inc, TosaAvailability.cpp.inc generated from TosaOpBase.td
GREP_PATTERNS: TosaEnums.h.inc, TosaAvailability.h.inc, TosaOpAvailabilityImpl.inc, mlir_tablegen
---

CATEGORY: breaking
COMPONENT: mlir/tosa
SUMMARY: TOSA CMake build system refactored with new tablegen targets
OLD_API: add_public_tablegen_target for TOSA enums and availability
NEW_API: add_public_tablegen_target(MLIRTosaEnumsIncGen), add_public_tablegen_target(MLIRTosaAvailabilityIncGen)
GREP_PATTERNS: MLIRTosaEnumsIncGen, MLIRTosaAvailabilityIncGen, TosaOpAvailabilityImpl.inc
---

CATEGORY: breaking
COMPONENT: mlir/linalg
SUMMARY: Elementwise operation extended with ternary support and new builder/accessor methods
OLD_API: ElementwiseOp with binary-only operations
NEW_API: ElementwiseOp with unary/binary/ternary support, getArityGroup(), hasDynamicIndexingMaps(), regionBuilder(), getDefaultIndexingMaps(), getDpsInitsMutable(), getLibraryCallName()
GREP_PATTERNS: ElementwiseArityGroup, getArityGroup, hasDynamicIndexingMaps, regionBuilder, getDefaultIndexingMaps, getDpsInitsMutable, getLibraryCallName
---

CATEGORY: breaking
COMPONENT: mlir/linalg
SUMMARY: Linalg structured ops builder signature changed to use std::nullopt and ArrayRef<NamedAttribute>
OLD_API: buildStructuredOp with explicit operand lists
NEW_API: buildStructuredOp with std::nullopt for optional operands and ArrayRef<NamedAttribute> for attributes
GREP_PATTERNS: buildStructuredOp, std::nullopt, ArrayRef<NamedAttribute>
---

CATEGORY: breaking
COMPONENT: mlir/linalg
SUMMARY: New enum helper classes for combining I32EnumAttrCase lists in TableGen
OLD_API: Manual list concatenation in LinalgEnums.td
NEW_API: JoinTwoI32EnumAttrCaseList, ConcatI32EnumAtrCaseList helper classes
GREP_PATTERNS: JoinTwoI32EnumAttrCaseList, ConcatI32EnumAtrCaseList
---

CATEGORY: breaking
COMPONENT: mlir/nvvm
SUMMARY: New NVVM tcgen05 shift operation added with intrinsic support
OLD_API: N/A (new operation)
NEW_API: NVVM_Tcgen05ShiftOp with getIntrinsicID() method
GREP_PATTERNS: Tcgen05ShiftOp, nvvm_tcgen05_shift_down_cg1, nvvm_tcgen05_shift_down_cg2
---

CATEGORY: breaking
COMPONENT: mlir/nvvm
SUMMARY: NVVM tcgen05 cp operation extended with format attributes and intrinsic support
OLD_API: NVVM_Tcgen05CpOp without format attributes
NEW_API: NVVM_Tcgen05CpOp with OptionalAttr<Tcgen05CpSrcFormatAttr> and getIntrinsicID() static method
GREP_PATTERNS: Tcgen05CpOp, Tcgen05CpSrcFormatAttr, getIntrinsicID
---

CATEGORY: breaking
COMPONENT: mlir/rocdl
SUMMARY: ROCDL raw buffer load operation now provides getAccessedOperands() method
OLD_API: Rocdl_RawPtrBufferLoadOp without getAccessedOperands
NEW_API: Rocdl_RawPtrBufferLoadOp with getAccessedOperands() returning SmallVector<Value>
GREP_PATTERNS: getAccessedOperands, Rocdl_RawPtrBufferLoadOp
---

CATEGORY: breaking
COMPONENT: mlir/emitc
SUMMARY: EmitC cast operation no longer requires SameOperandsAndResultShape trait
OLD_API: EmitC_CastOp with SameOperandsAndResultShape trait
NEW_API: EmitC_CastOp without SameOperandsAndResultShape trait
GREP_PATTERNS: EmitC_CastOp, SameOperandsAndResultShape
---

CATEGORY: breaking
COMPONENT: llvm/adt
SUMMARY: New set_intersects utility functions added to SetOperations.h
OLD_API: Manual set intersection checking
NEW_API: set_intersects_impl() and set_intersects() template functions in detail namespace
GREP_PATTERNS: set_intersects, set_intersects_impl
---

CATEGORY: breaking
COMPONENT: mlir/tosa
SUMMARY: TOSA TargetEnv class introduced for profile and extension management
OLD_API: N/A (new class)
NEW_API: mlir::tosa::TargetEnv with addProfile(), addExtension(), allows(), allowsAnyOf(), allowsAllOf() methods
GREP_PATTERNS: TargetEnv, addProfile, addExtension, allows, allowsAnyOf, allowsAllOf
---

CATEGORY: breaking
COMPONENT: mlir/tosa
SUMMARY: TOSA profile compliance checking infrastructure added
OLD_API: N/A (new infrastructure)
NEW_API: mlir::tosa::TosaProfileCompliance, ProfileInfoDepot, OpComplianceInfo, checkProfile(), checkExtension()
GREP_PATTERNS: TosaProfileCompliance, ProfileInfoDepot, OpComplianceInfo, checkProfile, checkExtension
---

CATEGORY: breaking
COMPONENT: mlir/tosa
SUMMARY: TOSA TableGen base classes refactored for profile/extension availability
OLD_API: TosaProfileType I32EnumAttr in Passes.td
NEW_API: Tosa_I32Enum, Tosa_I32EnumAttr, Profile, Extension availability classes in TosaOpBase.td
GREP_PATTERNS: Tosa_I32Enum, Tosa_I32EnumAttr, Profile, Extension, queryFnRetType, instanceType
---