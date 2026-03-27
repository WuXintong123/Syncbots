# LLVM Changelog Analysis
**From:** 47f99c8d32e7
**To:** 95d993a83886

## Breaking Changes

- **[mlir]** GPU to LLVM conversion pattern signature changed
  - Old: `populateGpuToLLVMConversionPatterns(LLVMTypeConverter &converter, bool kernelBarePtrCallConv, bool typeCheckKernelArgs)`
  - New: `populateGpuToLLVMConversionPatterns(bool kernelBarePtrCallConv, bool kernelIntersperseSizeCallConv)`
  - Grep patterns: populateGpuToLLVMConversionPatterns, typeCheckKernelArgs, kernelIntersperseSizeCallConv
- **[mlir]** GPU to Vulkan conversion pass header removed
  - Old: `mlir/Conversion/GPUToVulkan/ConvertGPUToVulkanPass.h`
  - New: `(header removed, functionality consolidated)`
  - Grep patterns: ConvertGPUToVulkanPass.h, CONVERTVULKANLAUNCHFUNCTOVULKANCALLSPASS, CONVERTGPULAUNCHFUNCTOVULKANLAUNCHFUNC
- **[mlir]** MemRefType stride/offset methods moved from utility functions to member functions
  - Old: `getStridesAndOffset(MemRefType t, SmallVectorImpl<int64_t> &strides), isStrided(MemRefType t), isLastMemrefDimUnitStride(MemRefType type), trailingNDimsContiguous(MemRefType type, int64_t n)`
  - New: `memrefType.getStridesAndOffset(), memrefType.isStrided(), memrefType.isLastDimUnitStride(), memrefType.areTrailingDimsContiguous(int64_t n)`
  - Grep patterns: getStridesAndOffset, isLastMemrefDimUnitStride, trailingNDimsContiguous, canonicalizeStridedLayout
- **[mlir]** XeGPU memref stride/offset accessor changed
  - Old: `getStridesAndOffset(memrefType)`
  - New: `memrefType.getStridesAndOffset()`
  - Grep patterns: getStridesAndOffset
- **[mlir]** NVVM CpAsyncOp intrinsic generation refactored
  - Old: `hasIntrinsic(), getAsmValues(RewriterBase &rewriter, llvm::SmallVectorImpl<std::pair<mlir::Value, mlir::NVVM::PTXRegisterMod>> &asmValues)`
  - New: `getIntrinsicIDAndArgs(Operation &op, LLVM::ModuleTranslation &mt, llvm::SmallVector<llvm::Value *> &args)`
  - Grep patterns: CpAsyncOp, hasIntrinsic, getAsmValues, getIntrinsicIDAndArgs, translatedOperands
- **[mlir]** Math dialect expand floor pattern function removed
  - Old: `populateExpandFloorFPattern(RewritePatternSet &patterns)`
  - New: `(function removed)`
  - Grep patterns: populateExpandFloorFPattern
- **[mlir]** TOSA PadOp padding attribute changed to shape type
  - Old: `PadOp with tensor padding attribute`
  - New: `PadOp with tosa.shape padding attribute`
  - Grep patterns: padding, tosa.shape
- **[mlir]** OperationState append method now inline
  - Old: `void append(StringRef name, Attribute attr);`
  - New: `void append(StringRef name, Attribute attr) { ... }`
  - Grep patterns: OperationState::append
- **[mlir]** Type float methods removed from Type class
  - Old: `isFloat4E2M1FN(), isFloat6E2M3FN(), isFloat6E3M2FN(), isFloat8E5M2(), isFloat8E4M3(), isFloat8E4M3FN(), isFloat8E5M2FNUZ(), isFloat8E4M3FNUZ(), isFloat8E4M3B11FNUZ(), isFloat8E3M4(), isFloat8E8M0FNU()`
  - New: `(use isa<Float8Type> or TypeSwitch instead)`
  - Grep patterns: isFloat4E2M1FN, isFloat6E2M3FN, isFloat6E3M2FN, isFloat8E5M2, isFloat8E4M3, isFloat8E4M3FN, isFloat8E5M2FNUZ, isFloat8E4M3FNUZ, isFloat8E4M3B11FNUZ, isFloat8E3M4, isFloat8E8M0FNU
- **[llvm]** PointerType::get signature changed for opaque pointers
  - Old: `PointerType::get(Ty, AddressSpace)`
  - New: `PointerType::get(Ty->getContext(), AddressSpace)`
  - Grep patterns: PointerType::get
- **[llvm]** BasicBlock::isEHPad() uses getFirstNonPHIIt() instead of getFirstNonPHI()
  - Old: `getFirstNonPHI()->isEHPad()`
  - New: `getFirstNonPHIIt()->isEHPad()`
  - Grep patterns: getFirstNonPHI, getFirstNonPHIIt
- **[llvm]** PassManagerInternal Checker template uses std::remove_cv_t
  - Old: `template <typename T> struct Checker : CheckerBase, T {}`
  - New: `template <typename T> struct Checker : CheckerBase, std::remove_cv_t<T> {}`
  - Grep patterns: PassManagerInternal, Checker, remove_cv_t
- **[llvm]** Support/Threading.h removes ciso646 include
  - Old: `#include <ciso646>`
  - New: `(removed)`
  - Grep patterns: ciso646
- **[llvm]** YAMLTraits error methods now virtual with override
  - Old: `std::error_code error();`
  - New: `virtual std::error_code error() = 0; (base), std::error_code error() override; (derived)`
  - Grep patterns: YAMLTraits, error(), override
- **[cmake]** HAVE_DLFCN_H CMake variable removed
  - Old: `set(HAVE_DLFCN_H 1/0)`
  - New: `(removed, dlopen check still exists)`
  - Grep patterns: HAVE_DLFCN_H, HAVE_DLADDR
- **[cmake]** MLIR Python extension build uses PRE_BUILD removal
  - Old: `add_custom_command(OUTPUT ... PRE_BUILD ...)`
  - New: `add_custom_command(OUTPUT ... COMMENT ...)`
  - Grep patterns: PRE_BUILD, add_custom_command
- **[arith]** Arith integer operations now support index type
  - Old: `Arguments<(ins SignlessIntegerLike:$lhs, SignlessIntegerLike:$rhs)>`
  - New: `Arguments<(ins SignlessIntegerOrIndexLike:$lhs, SignlessIntegerOrIndexLike:$rhs)>`
  - Grep patterns: SignlessIntegerLike, SignlessIntegerOrIndexLike, Arith_IntBinaryOp

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPU to LLVM conversion pattern signature changed
OLD_API: populateGpuToLLVMConversionPatterns(LLVMTypeConverter &converter, bool kernelBarePtrCallConv, bool typeCheckKernelArgs)
NEW_API: populateGpuToLLVMConversionPatterns(bool kernelBarePtrCallConv, bool kernelIntersperseSizeCallConv)
GREP_PATTERNS: populateGpuToLLVMConversionPatterns, typeCheckKernelArgs, kernelIntersperseSizeCallConv
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPU to Vulkan conversion pass header removed
OLD_API: mlir/Conversion/GPUToVulkan/ConvertGPUToVulkanPass.h
NEW_API: (header removed, functionality consolidated)
GREP_PATTERNS: ConvertGPUToVulkanPass.h, CONVERTVULKANLAUNCHFUNCTOVULKANCALLSPASS, CONVERTGPULAUNCHFUNCTOVULKANLAUNCHFUNC
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRefType stride/offset methods moved from utility functions to member functions
OLD_API: getStridesAndOffset(MemRefType t, SmallVectorImpl<int64_t> &strides), isStrided(MemRefType t), isLastMemrefDimUnitStride(MemRefType type), trailingNDimsContiguous(MemRefType type, int64_t n)
NEW_API: memrefType.getStridesAndOffset(), memrefType.isStrided(), memrefType.isLastDimUnitStride(), memrefType.areTrailingDimsContiguous(int64_t n)
GREP_PATTERNS: getStridesAndOffset, isLastMemrefDimUnitStride, trailingNDimsContiguous, canonicalizeStridedLayout
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU memref stride/offset accessor changed
OLD_API: getStridesAndOffset(memrefType)
NEW_API: memrefType.getStridesAndOffset()
GREP_PATTERNS: getStridesAndOffset, XeGPU
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM CpAsyncOp intrinsic generation refactored
OLD_API: hasIntrinsic(), getAsmValues(RewriterBase &rewriter, llvm::SmallVectorImpl<std::pair<mlir::Value, mlir::NVVM::PTXRegisterMod>> &asmValues)
NEW_API: getIntrinsicIDAndArgs(Operation &op, LLVM::ModuleTranslation &mt, llvm::SmallVector<llvm::Value *> &args)
GREP_PATTERNS: CpAsyncOp, hasIntrinsic, getAsmValues, getIntrinsicIDAndArgs, translatedOperands
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Math dialect expand floor pattern function removed
OLD_API: populateExpandFloorFPattern(RewritePatternSet &patterns)
NEW_API: (function removed)
GREP_PATTERNS: populateExpandFloorFPattern
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA dialect adds shape type and shape operations
OLD_API: (no shape type support)
NEW_API: TosaShapeType, TosaShapeOps, isa_tosa_shape_type(), TosaResolvableShapeOperands trait, TosaShapeOperator trait, TosaShapeOperatorWithSameRanks trait
GREP_PATTERNS: TosaShapeType, TosaShapeOps, isa_tosa_shape_type, TosaResolvableShapeOperands, TosaShapeOperator
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA dialect adds shape utility functions
OLD_API: (no shape conversion utilities)
NEW_API: getTosaConstShape(), convertFromMlirShape(), getConstShapeValue()
GREP_PATTERNS: getTosaConstShape, convertFromMlirShape, getConstShapeValue
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA PadOp padding attribute changed to shape type
OLD_API: PadOp with tensor padding attribute
NEW_API: PadOp with tosa.shape padding attribute
GREP_PATTERNS: PadOp, padding, tosa.shape
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA dialect adds NaN propagation mode support
OLD_API: (no nan_mode attribute)
NEW_API: NanPropagationModeAttr, NanPropagationMode enum
GREP_PATTERNS: NanPropagationMode, nan_mode, PROPAGATE
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenMP dialect adds exclusive/inclusive clause support
OLD_API: (no exclusive/inclusive clause handling)
NEW_API: OpenMP_ExclusiveClauseSkip, OpenMP_InclusiveClauseSkip, hasExclusiveVars(), hasInclusiveVars()
GREP_PATTERNS: ExclusiveClause, InclusiveClause, hasExclusiveVars, hasInclusiveVars
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenMP reduction modifier attribute added
OLD_API: reduction_vars without reduction_mod
NEW_API: reduction_mod attribute added alongside reduction_vars
GREP_PATTERNS: reduction_mod, ReductionModifierAttr
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ROCDL dialect adds new MFMA and LDS operations
OLD_API: (limited MFMA/LDS operations)
NEW_API: ROCDL_Mfma_OO_IntrOp, ROCDL_LDS_Read_Tr_IntrOp
GREP_PATTERNS: ROCDL_Mfma_OO_IntrOp, ROCDL_LDS_Read_Tr_IntrOp, Mfma_OO, LDS_Read_Tr
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV dialect primitive ops header guard added
OLD_API: (no header guard)
NEW_API: #define MLIR_DIALECT_SPIRV_PRIMITIVE_OPS
GREP_PATTERNS: MLIR_DIALECT_SPIRV_PRIMITIVE_OPS
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tosa dialect typedef generation added to CMake
OLD_API: (no typedef generation)
NEW_API: mlir_tablegen(TosaOpsTypesBase.h.inc -gen-typedef-decls), mlir_tablegen(TosaOpsTypesBase.cpp.inc -gen-typedef-defs)
GREP_PATTERNS: TosaOpsTypesBase.h.inc, TosaOpsTypesBase.cpp.inc, gen-typedef-decls, gen-typedef-defs
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: VectorToLLVM conversion pass includes vector transforms header
OLD_API: (no vector transforms dependency)
NEW_API: #include "mlir/Dialect/Vector/Transforms/VectorTransforms.h"
GREP_PATTERNS: VectorToLLVMPass.h, VectorTransforms.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM dialect includes module translation header
OLD_API: (no module translation dependency)
NEW_API: #include "mlir/Target/LLVMIR/ModuleTranslation.h"
GREP_PATTERNS: NVVMDialect.h, ModuleTranslation.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NamedAttribute constructor added taking StringRef
OLD_API: (no StringRef constructor)
NEW_API: NamedAttribute(StringRef name, Attribute value)
GREP_PATTERNS: NamedAttribute, StringRef constructor
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OperationState append method now inline
OLD_API: void append(StringRef name, Attribute attr);
NEW_API: void append(StringRef name, Attribute attr) { ... }
GREP_PATTERNS: OperationState::append
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Type float methods removed from Type class
OLD_API: isFloat4E2M1FN(), isFloat6E2M3FN(), isFloat6E3M2FN(), isFloat8E5M2(), isFloat8E4M3(), isFloat8E4M3FN(), isFloat8E5M2FNUZ(), isFloat8E4M3FNUZ(), isFloat8E4M3B11FNUZ(), isFloat8E3M4(), isFloat8E8M0FNU()
NEW_API: (use isa<Float8Type> or TypeSwitch instead)
GREP_PATTERNS: isFloat4E2M1FN, isFloat6E2M3FN, isFloat6E3M2FN, isFloat8E5M2, isFloat8E4M3, isFloat8E4M3FN, isFloat8E5M2FNUZ, isFloat8E4M3FNUZ, isFloat8E4M3B11FNUZ, isFloat8E3M4, isFloat8E8M0FNU
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: PointerType::get signature changed for opaque pointers
OLD_API: PointerType::get(Ty, AddressSpace)
NEW_API: PointerType::get(Ty->getContext(), AddressSpace)
GREP_PATTERNS: PointerType::get
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Instruction insertion methods added to Instruction class
OLD_API: (no insertAfter, moveBefore, moveAfter on Instruction)
NEW_API: void insertAfter(InstListType::iterator InsertPos), void moveBefore(InstListType::iterator InsertPos), void moveBeforePreserving(InstListType::iterator I), void moveAfter(InstListType::iterator MovePos)
GREP_PATTERNS: Instruction::insertAfter, Instruction::moveBefore, Instruction::moveAfter
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DebugProgramInstruction insertion/movement methods added
OLD_API: (no insertBefore, insertAfter, moveBefore, moveAfter)
NEW_API: void insertBefore(self_iterator InsertBefore), void insertAfter(self_iterator InsertAfter), void moveBefore(self_iterator MoveBefore), void moveAfter(self_iterator MoveAfter)
GREP_PATTERNS: DebugProgramInstruction::insertBefore, DebugProgramInstruction::insertAfter, DebugProgramInstruction::moveBefore, DebugProgramInstruction::moveAfter
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: BasicBlock::isEHPad() uses getFirstNonPHIIt() instead of getFirstNonPHI()
OLD_API: getFirstNonPHI()->isEHPad()
NEW_API: getFirstNonPHIIt()->isEHPad()
GREP_PATTERNS: getFirstNonPHI, getFirstNonPHIIt
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: PassManagerInternal Checker template uses std::remove_cv_t
OLD_API: template <typename T> struct Checker : CheckerBase, T {}
NEW_API: template <typename T> struct Checker : CheckerBase, std::remove_cv_t<T> {}
GREP_PATTERNS: PassManagerInternal, Checker, remove_cv_t
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: StringTable iterator and comparison operators added
OLD_API: (no iterator support)
NEW_API: class Iterator, operator==, operator!=, begin(), end()
GREP_PATTERNS: StringTable::Iterator, StringTable::begin, StringTable::end
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Support/Threading.h removes ciso646 include
OLD_API: #include <ciso646>
NEW_API: (removed)
GREP_PATTERNS: ciso646
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: YAMLTraits error methods now virtual with override
OLD_API: std::error_code error();
NEW_API: virtual std::error_code error() = 0; (base), std::error_code error() override; (derived)
GREP_PATTERNS: YAMLTraits, error(), override
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: AArch64BuildAttributes header added with vendor/subsection/type enums
OLD_API: (no AArch64BuildAttributes.h)
NEW_API: AArch64BuildAttributes.h with VendorID, SubsectionOptional, SubsectionType, PauthABITags, FeatureAndBitsTags, FeatureAndBitsFlag enums and accessor functions
GREP_PATTERNS: AArch64BuildAttributes.h, VendorID, SubsectionOptional, SubsectionType, PauthABITags, FeatureAndBitsTags
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: HAVE_DLFCN_H CMake variable removed
OLD_API: set(HAVE_DLFCN_H 1/0)
NEW_API: (removed, dlopen check still exists)
GREP_PATTERNS: HAVE_DLFCN_H, HAVE_DLADDR
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: MLIR Python extension build uses PRE_BUILD removal
OLD_API: add_custom_command(OUTPUT ... PRE_BUILD ...)
NEW_API: add_custom_command(OUTPUT ... COMMENT ...)
GREP_PATTERNS: PRE_BUILD, add_custom_command
---

CATEGORY: breaking
COMPONENT: arith
SUMMARY: Arith integer operations now support index type
OLD_API: Arguments<(ins SignlessIntegerLike:$lhs, SignlessIntegerLike:$rhs)>
NEW_API: Arguments<(ins SignlessIntegerOrIndexLike:$lhs, SignlessIntegerOrIndexLike:$rhs)>
GREP_PATTERNS: SignlessIntegerLike, SignlessIntegerOrIndexLike, Arith_IntBinaryOp
---