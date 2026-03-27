# LLVM Changelog Analysis
**From:** 2c440232e261
**To:** af65cb68f553

## Breaking Changes

- **[mlir]** Affine delinearize/linearize index ops lowering functions exposed
  - Old: `(internal implementation only)`
  - New: `lowerAffineDelinearizeIndexOp, lowerAffineLinearizeIndexOp`
  - Grep patterns: lowerAffineDelinearizeIndexOp, lowerAffineLinearizeIndexOp, AffineDelinearizeIndexOp, AffineLinearizeIndexOp
- **[mlir]** EmitC VerbatimOp format arguments now accept LValueType in addition to EmitCType
  - Old: `Variadic<EmitCType>:$fmtArgs`
  - New: `Variadic<AnyTypeOf<[EmitCType, EmitC_LValueType]>>:$fmtArgs`
  - Grep patterns: VerbatimOp, fmtArgs, EmitC_LValueType
- **[llvm]** PURE_WINDOWS CMake variable removed, replaced with WIN32
  - Old: `if(PURE_WINDOWS)`
  - New: `if(WIN32)`
  - Grep patterns: PURE_WINDOWS, config-ix.cmake
- **[llvm]** RuntimeLibcalls.def entries changed from nullptr to LIBCALL_NO_NAME for unnamed libcalls
  - Old: `HANDLE_LIBCALL(SDIVREM_I8, nullptr)`
  - New: `HANDLE_LIBCALL(SDIVREM_I8, LIBCALL_NO_NAME)`
  - Grep patterns: LIBCALL_NO_NAME, SDIVREM, SINCOS, RuntimeLibcalls.def
- **[llvm]** InstVisitor.h refactored debug intrinsic visitor hierarchy
  - Old: `visitDbgDeclareInst, visitDbgValueInst, visitDbgLabelInst`
  - New: `visitDbgVariableIntrinsic, visitDbgInfoIntrinsic`
  - Grep patterns: visitDbgDeclareInst, visitDbgValueInst, visitDbgVariableIntrinsic, visitDbgInfoIntrinsic, visitDbgLabelInst, InstVisitor.h
- **[mlir]** Tensor createPadHighOp signature changed from SmallVector to ValueRange
  - Old: `SmallVector<Value> dynOutDims`
  - New: `ValueRange dynOutDims`
  - Grep patterns: createPadHighOp, dynOutDims, ValueRange, tensor::Utils
- **[mlir]** SPIRV GL ops documentation updated for scalar type requirements
  - Old: `(documentation only change)`
  - New: `Result Type must be a scalar of the same type as the component type of x`
  - Grep patterns: SPIRVGLOps.td, scalar type

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine delinearize/linearize index ops lowering functions exposed
OLD_API: (internal implementation only)
NEW_API: lowerAffineDelinearizeIndexOp, lowerAffineLinearizeIndexOp
GREP_PATTERNS: lowerAffineDelinearizeIndexOp, lowerAffineLinearizeIndexOp, AffineDelinearizeIndexOp, AffineLinearizeIndexOp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: EmitC VerbatimOp format arguments now accept LValueType in addition to EmitCType
OLD_API: Variadic<EmitCType>:$fmtArgs
NEW_API: Variadic<AnyTypeOf<[EmitCType, EmitC_LValueType]>>:$fmtArgs
GREP_PATTERNS: VerbatimOp, fmtArgs, EmitC_LValueType
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: PURE_WINDOWS CMake variable removed, replaced with WIN32
OLD_API: if(PURE_WINDOWS)
NEW_API: if(WIN32)
GREP_PATTERNS: PURE_WINDOWS, config-ix.cmake
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: HAVE_SYS_IOCTL_H CMake configuration variable added for platform detection
OLD_API: (not previously defined)
NEW_API: HAVE_SYS_IOCTL_H
GREP_PATTERNS: HAVE_SYS_IOCTL_H, sys/ioctl.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: RuntimeLibcalls.def entries changed from nullptr to LIBCALL_NO_NAME for unnamed libcalls
OLD_API: HANDLE_LIBCALL(SDIVREM_I8, nullptr)
NEW_API: HANDLE_LIBCALL(SDIVREM_I8, LIBCALL_NO_NAME)
GREP_PATTERNS: LIBCALL_NO_NAME, SDIVREM, SINCOS, BZERO, RuntimeLibcalls.def
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: RuntimeLibcalls.h refactored with new soft float comparison predicates and sincos variants
OLD_API: darwinHasSinCos
NEW_API: darwinHasSinCosStret, hasSinCos, getSoftFloatCmpLibcallPredicate, setSoftFloatCmpLibcallPredicate
GREP_PATTERNS: darwinHasSinCos, darwinHasSinCosStret, hasSinCos, getSoftFloatCmpLibcallPredicate, setSoftFloatCmpLibcallPredicate, initSoftFloatCmpLibcallPredicates
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Module class gains getWinX64EHUnwindV2Mode method
OLD_API: (method not present)
NEW_API: Module::getWinX64EHUnwindV2Mode()
GREP_PATTERNS: getWinX64EHUnwindV2Mode, WinX64EHUnwindV2Mode
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: New WinX64EHUnwindV2Mode enum added to CodeGen.h
OLD_API: (enum not present)
NEW_API: enum class WinX64EHUnwindV2Mode
GREP_PATTERNS: WinX64EHUnwindV2Mode, CodeGen.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: InstVisitor.h refactored debug intrinsic visitor hierarchy
OLD_API: visitDbgDeclareInst, visitDbgValueInst, visitDbgLabelInst
NEW_API: visitDbgVariableIntrinsic, visitDbgInfoIntrinsic
GREP_PATTERNS: visitDbgDeclareInst, visitDbgValueInst, visitDbgVariableIntrinsic, visitDbgInfoIntrinsic, visitDbgLabelInst, InstVisitor.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tensor createPadHighOp signature changed from SmallVector to ValueRange
OLD_API: SmallVector<Value> dynOutDims
NEW_API: ValueRange dynOutDims
GREP_PATTERNS: createPadHighOp, dynOutDims, ValueRange, tensor::Utils
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR Constraints.td refactored with new AttrTypeConstraint class
OLD_API: class AttrConstraint<Pred predicate, string summary = "">
NEW_API: class AttrTypeConstraint<Pred pred, string summary = "">, class AttrConstraint<Pred predicate, string summary = "", ...>
GREP_PATTERNS: AttrTypeConstraint, AttrConstraint, Constraints.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV GL ops documentation updated for scalar type requirements
OLD_API: (documentation only change)
NEW_API: Result Type must be a scalar of the same type as the component type of x
GREP_PATTERNS: SPIRVGLOps.td, scalar type
---