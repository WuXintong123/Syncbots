# LLVM Changelog Analysis
**From:** 6a722c20b272
**To:** 072c320ee174

## Breaking Changes

- **[mlir]** ViewLikeOpInterface parser/printer helper functions removed
  - Old: `printDynamicIndexList, parseDynamicIndexList`
  - New: `custom<DynamicIndexList> in assemblyFormat`
  - Grep patterns: printDynamicIndexList, parseDynamicIndexList
- **[mlir]** PointerUnion type accessor migration from .get<T>() to cast<T>()
  - Old: `PointerUnion::get<T>()`
  - New: `cast<T>(PointerUnion)`
  - Grep patterns: \.get<.*>\(\), getAnchor\(\)\.get
- **[mlir]** CallInterfaceCallable accessor changed from .get<SymbolRefAttr>() to cast<>
  - Old: `callee.get<SymbolRefAttr>()`
  - New: `cast<SymbolRefAttr>(callee)`
  - Grep patterns: CallInterfaceCallable, \.get<SymbolRefAttr>
- **[mlir]** DynamicIndexList custom format requires empty braces parameter
  - Old: `custom<DynamicIndexList>($dynamic_basis, $static_basis, "::mlir::AsmParser::Delimiter::Paren")`
  - New: `custom<DynamicIndexList>($dynamic_basis, $static_basis, "{}", "::mlir::AsmParser::Delimiter::Paren")`
  - Grep patterns: custom<DynamicIndexList>, AffineDelinearizeIndexOp, AffineLinearizeIndexOp
- **[mlir]** OpenACC dialect API refactoring for variable and pointer accessors
  - Old: `getVarPtr, getAccPtr`
  - New: `getVar, getVarPtr, getVarType, getAccVar, getAccPtr`
  - Grep patterns: getVarPtr, getAccPtr, OpenACC_MappableType
- **[mlir]** OpenACC introduces MappableType interface and PointerLikeType
  - Old: `implicit type handling in data clauses`
  - New: `OpenACC_MappableType, OpenACC_AnyPointerOrMappableType, isPointerLikeType, isMappableType`
  - Grep patterns: MappableType, PointerLikeType, isPointerLikeType, isMappableType
- **[mlir]** NVVM dialect header reorganization and intrinsic utilities
  - Old: `llvm/include/llvm/IR/NVVMIntrinsicFlags.h`
  - New: `llvm/include/llvm/IR/NVVMIntrinsicUtils.h with IntrinsicShouldFTZ, IntrinsicConvertsToSignedInteger, IntrinsicGetRoundingMode`
  - Grep patterns: NVVMIntrinsicFlags, NVVMIntrinsicUtils, IntrinsicShouldFTZ, IntrinsicConvertsToSignedInteger
- **[mlir]** NVVM dialect declares InferIntRangeInterface for RangeableRegisterOp
  - Old: `NVVM_SpecialRangeableRegisterOp with traits parameter`
  - New: `NVVM_SpecialRangeableRegisterOp without traits, inferResultRanges method added`
  - Grep patterns: NVVM_SpecialRangeableRegisterOp, inferResultRanges, InferIntRangeInterface
- **[mlir]** TOSA AccType now includes I48 integer type
  - Old: `def Tosa_AccType : AnyTypeOf<[I<32>, SI<32>, F16, F32]>`
  - New: `def Tosa_AccType : AnyTypeOf<[I<32>, I<48>, F16, F32]>`
  - Grep patterns: Tosa_AccType
- **[mlir]** LocationSnapshot pass signature changed
  - Old: `createLocationSnapshotPass(OpPrintingFlags flags, StringRef fileName, StringRef tag)`
  - New: `removed or signature changed`
  - Grep patterns: createLocationSnapshotPass, LocationSnapshot
- **[mlir]** OneToNTypeConversion deprecated functions removed
  - Old: `LLVM_DEPRECATED functions in OneToNTypeConversion.h`
  - New: `use replaceOpWithMultiple() and applyPartialConversion() directly`
  - Grep patterns: OneToNTypeConversion, replaceOpWithMultiple, applyPartialConversion
- **[mlir]** SCF structural type conversion pattern function deprecated
  - Old: `populateSCFStructuralTypeConversions() with LLVM_DEPRECATED`
  - New: `alternative pattern function`
  - Grep patterns: populateSCFStructuralTypeConversions, Transforms
- **[llvm]** function_ref class marked with LLVM_GSL_POINTER attribute
  - Old: `class function_ref<Ret(Params...)>`
  - New: `class LLVM_GSL_POINTER function_ref<Ret(Params...)>`
  - Grep patterns: function_ref, LLVM_GSL_POINTER
- **[llvm]** CmpInst predicate methods moved from InstrTypes to Instructions
  - Old: `InstrTypes.h isImpliedTrueByMatchingCmp, isImpliedFalseByMatchingCmp with Predicate`
  - New: `Instructions.h with CmpPredicate parameter type`
  - Grep patterns: isImpliedTrueByMatchingCmp, isImpliedFalseByMatchingCmp, CmpPredicate
- **[llvm]** PatternMatch signum pattern refactored to use m_Deferred
  - Old: `m_Value(OpL), m_Value(OpR) with separate variables`
  - New: `m_Value(Op), m_Deferred(Op) with single variable`
  - Grep patterns: m_Deferred, signum, PatternMatch
- **[llvm]** VectorTypeUtils header adds canVectorizeStructTy and canVectorizeTy functions
  - Old: `no canVectorizeStructTy or canVectorizeTy`
  - New: `bool canVectorizeStructTy(StructType *StructTy), inline bool canVectorizeTy(Type *Ty)`
  - Grep patterns: canVectorizeStructTy, canVectorizeTy, VectorTypeUtils

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ViewLikeOpInterface parser/printer helper functions removed
OLD_API: printDynamicIndexList, parseDynamicIndexList
NEW_API: custom<DynamicIndexList> in assemblyFormat
GREP_PATTERNS: printDynamicIndexList, parseDynamicIndexList
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: PointerUnion type accessor migration from .get<T>() to cast<T>()
OLD_API: PointerUnion::get<T>()
NEW_API: cast<T>(PointerUnion)
GREP_PATTERNS: \.get<.*>\(\), getAnchor\(\)\.get
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: CallInterfaceCallable accessor changed from .get<SymbolRefAttr>() to cast<>
OLD_API: callee.get<SymbolRefAttr>()
NEW_API: cast<SymbolRefAttr>(callee)
GREP_PATTERNS: CallInterfaceCallable, \.get<SymbolRefAttr>
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DynamicIndexList custom format requires empty braces parameter
OLD_API: custom<DynamicIndexList>($dynamic_basis, $static_basis, "::mlir::AsmParser::Delimiter::Paren")
NEW_API: custom<DynamicIndexList>($dynamic_basis, $static_basis, "{}", "::mlir::AsmParser::Delimiter::Paren")
GREP_PATTERNS: custom<DynamicIndexList>, AffineDelinearizeIndexOp, AffineLinearizeIndexOp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC dialect API refactoring for variable and pointer accessors
OLD_API: getVarPtr, getAccPtr
NEW_API: getVar, getVarPtr, getVarType, getAccVar, getAccPtr
GREP_PATTERNS: getVarPtr, getAccPtr, OpenACC_MappableType
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC introduces MappableType interface and PointerLikeType
OLD_API: implicit type handling in data clauses
NEW_API: OpenACC_MappableType, OpenACC_AnyPointerOrMappableType, isPointerLikeType, isMappableType
GREP_PATTERNS: MappableType, PointerLikeType, isPointerLikeType, isMappableType
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM dialect header reorganization and intrinsic utilities
OLD_API: llvm/include/llvm/IR/NVVMIntrinsicFlags.h
NEW_API: llvm/include/llvm/IR/NVVMIntrinsicUtils.h with IntrinsicShouldFTZ, IntrinsicConvertsToSignedInteger, IntrinsicGetRoundingMode
GREP_PATTERNS: NVVMIntrinsicFlags, NVVMIntrinsicUtils, IntrinsicShouldFTZ, IntrinsicConvertsToSignedInteger
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM dialect declares InferIntRangeInterface for RangeableRegisterOp
OLD_API: NVVM_SpecialRangeableRegisterOp with traits parameter
NEW_API: NVVM_SpecialRangeableRegisterOp without traits, inferResultRanges method added
GREP_PATTERNS: NVVM_SpecialRangeableRegisterOp, inferResultRanges, InferIntRangeInterface
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA AccType now includes I48 integer type
OLD_API: def Tosa_AccType : AnyTypeOf<[I<32>, SI<32>, F16, F32]>
NEW_API: def Tosa_AccType : AnyTypeOf<[I<32>, I<48>, F16, F32]>
GREP_PATTERNS: Tosa_AccType, I<48>
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LocationSnapshot pass signature changed
OLD_API: createLocationSnapshotPass(OpPrintingFlags flags, StringRef fileName, StringRef tag)
NEW_API: removed or signature changed
GREP_PATTERNS: createLocationSnapshotPass, LocationSnapshot
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OneToNTypeConversion deprecated functions removed
OLD_API: LLVM_DEPRECATED functions in OneToNTypeConversion.h
NEW_API: use replaceOpWithMultiple() and applyPartialConversion() directly
GREP_PATTERNS: OneToNTypeConversion, replaceOpWithMultiple, applyPartialConversion
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SCF structural type conversion pattern function deprecated
OLD_API: populateSCFStructuralTypeConversions() with LLVM_DEPRECATED
NEW_API: alternative pattern function
GREP_PATTERNS: populateSCFStructuralTypeConversions, SCF, Transforms
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpPrintingFlags new methods for controlling output format
OLD_API: OpPrintingFlags without assumeVerified, useLocalScope, printValueUsers, printUniqueSSAIDs
NEW_API: OpPrintingFlags with assumeVerified(), useLocalScope(), printValueUsers(), printUniqueSSAIDs()
GREP_PATTERNS: OpPrintingFlags, assumeVerified, useLocalScope, printValueUsers, printUniqueSSAIDs
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPU dialect ValueBoundsOpInterface implementation header added
OLD_API: no separate header for GPU ValueBoundsOpInterface
NEW_API: mlir/Dialect/GPU/IR/ValueBoundsOpInterfaceImpl.h
GREP_PATTERNS: ValueBoundsOpInterfaceImpl, registerValueBoundsOpInterfaceExternalModels
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM dialect includes InferIntRangeInterface
OLD_API: NVVMDialect.h without InferIntRangeInterface include
NEW_API: NVVMDialect.h includes mlir/Interfaces/InferIntRangeInterface.h
GREP_PATTERNS: NVVMDialect, InferIntRangeInterface
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: function_ref class marked with LLVM_GSL_POINTER attribute
OLD_API: class function_ref<Ret(Params...)>
NEW_API: class LLVM_GSL_POINTER function_ref<Ret(Params...)>
GREP_PATTERNS: function_ref, LLVM_GSL_POINTER
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: CmpInst predicate methods moved from InstrTypes to Instructions
OLD_API: InstrTypes.h isImpliedTrueByMatchingCmp, isImpliedFalseByMatchingCmp with Predicate
NEW_API: Instructions.h with CmpPredicate parameter type
GREP_PATTERNS: isImpliedTrueByMatchingCmp, isImpliedFalseByMatchingCmp, CmpPredicate
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IRBuilder FMFSource intersect method added
OLD_API: no intersect method
NEW_API: static FMFSource intersect(Value *A, Value *B)
GREP_PATTERNS: FMFSource, intersect
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: PatternMatch signum pattern refactored to use m_Deferred
OLD_API: m_Value(OpL), m_Value(OpR) with separate variables
NEW_API: m_Value(Op), m_Deferred(Op) with single variable
GREP_PATTERNS: m_Deferred, signum, PatternMatch
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: VectorTypeUtils header adds canVectorizeStructTy and canVectorizeTy functions
OLD_API: no canVectorizeStructTy or canVectorizeTy
NEW_API: bool canVectorizeStructTy(StructType *StructTy), inline bool canVectorizeTy(Type *Ty)
GREP_PATTERNS: canVectorizeStructTy, canVectorizeTy, VectorTypeUtils
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Recycler class gains move constructor
OLD_API: Recycler without move constructor
NEW_API: Recycler(Recycler &&Other) with FreeList exchange
GREP_PATTERNS: Recycler, move constructor
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Timer class refactored with TimerGlobals and yieldTo method
OLD_API: Timer without yieldTo, aquireDefaultGroup static method
NEW_API: Timer with yieldTo(Timer &), acquireTimerGlobals() static method, TimerGroup friend
GREP_PATTERNS: Timer, yieldTo, acquireTimerGlobals, aquireDefaultGroup, TimerGlobals
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: CMake add_llvm_library macro adds NO_EXPORT option
OLD_API: add_llvm_library without NO_EXPORT parameter
NEW_API: add_llvm_library with NO_EXPORT parameter to skip export registration
GREP_PATTERNS: add_llvm_library, NO_EXPORT, LLVM_EXPORTS
---