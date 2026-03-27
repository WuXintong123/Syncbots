# LLVM Changelog Analysis
**From:** 813f7c3820d0
**To:** e2402615a5a7

## Breaking Changes

- **[llvm]** APFloat PPC double-double conversion methods renamed with Legacy suffix
  - Old: `APFloat::convertPPCDoubleDoubleAPFloatToAPInt`
  - New: `APFloat::convertPPCDoubleDoubleLegacyAPFloatToAPInt`
  - Grep patterns: convertPPCDoubleDoubleAPFloatToAPInt, convertPPCDoubleDoubleLegacy
- **[llvm]** APFloat PPC double-double initialization methods renamed with Legacy suffix
  - Old: `APFloat::initFromPPCDoubleDoubleAPInt`
  - New: `APFloat::initFromPPCDoubleDoubleLegacyAPInt`
  - Grep patterns: initFromPPCDoubleDoubleAPInt, initFromPPCDoubleDoubleLegacy
- **[llvm]** SmallPtrSet internal storage refactored from SmallArray to IsSmall flag
  - Old: `SmallPtrSetImplBase::SmallArray, SmallPtrSetImplBase::isSmall()`
  - New: `SmallPtrSetImplBase::IsSmall, SmallPtrSetImplBase::isSmall()`
  - Grep patterns: SmallArray, isSmall, CopyFrom, MoveFrom
- **[llvm]** SmallPtrSet swap/copy/move methods now require SmallStorage parameters
  - Old: `void swap(SmallPtrSetImplBase &RHS)`
  - New: `void swap(const void **SmallStorage, const void **RHSSmallStorage, SmallPtrSetImplBase &RHS)`
  - Grep patterns: copyFrom, moveFrom, moveHelper, copyHelper
- **[llvm]** IRBuilder FMFSource parameter type changed from Instruction* to FMFSource class
  - Old: `CreateFAddFMF(Value *L, Value *R, Instruction *FMFSource, ...)`
  - New: `CreateFAddFMF(Value *L, Value *R, FMFSource FMFSource, ...)`
  - Grep patterns: CreateFAddFMF, CreateFSubFMF, CreateFMulFMF, CreateFDivFMF, CreateFRemFMF, CreateFNegFMF, FMFSource
- **[llvm]** IRBuilder masked load/store operations now require MaybeAlign parameter
  - Old: `CreateMaskedExpandLoad(Type *Ty, Value *Ptr, Value *Mask = nullptr, ...)`
  - New: `CreateMaskedExpandLoad(Type *Ty, Value *Ptr, MaybeAlign Align, Value *Mask = nullptr, ...)`
  - Grep patterns: CreateMaskedExpandLoad, CreateMaskedCompressStore
- **[llvm]** IRBuilder FP cast methods now support FMFSource parameter
  - Old: `CreateFPTrunc(Value *V, Type *DestTy, const Twine &Name = "")`
  - New: `CreateFPTrunc(Value *V, Type *DestTy, const Twine &Name = "", FMFSource FMFSource = {})`
  - Grep patterns: CreateFPTrunc, CreateFPTruncFMF, CreateFPExt, CreateFPExtFMF, CreateFPCast
- **[llvm]** IRBuilder CreateFCmpFMF now requires FMFSource parameter
  - Old: `CreateFCmp(CmpInst::Predicate P, Value *LHS, Value *RHS, bool IsSignaling)`
  - New: `CreateFCmpFMF(CmpInst::Predicate P, Value *LHS, Value *RHS, FMFSource FMFSource, bool IsSignaling)`
  - Grep patterns: CreateFCmp, CreateFCmpFMF
- **[llvm]** CmpInst predicate methods moved to CmpPredicate class
  - Old: `CmpInst::getSignedPredicate, CmpInst::getUnsignedPredicate, CmpInst::getFlippedSignednessPredicate`
  - New: `CmpPredicate::getSignedPredicate, CmpPredicate::getUnsignedPredicate, CmpPredicate::getFlippedSignednessPredicate`
  - Grep patterns: getSignedPredicate, getUnsignedPredicate, getFlippedSignednessPredicate, isImpliedTrueByMatchingCmp, isImpliedFalseByMatchingCmp
- **[llvm]** PatternMatch m_Cmp/m_ICmp/m_FCmp now use CmpPredicate instead of raw predicates
  - Old: `m_Cmp(CmpInst::Predicate &Pred, ...), m_ICmp(ICmpInst::Predicate &Pred, ...)`
  - New: `m_Cmp(CmpPredicate &Pred, ...), m_ICmp(CmpPredicate &Pred, ...)`
  - Grep patterns: m_ICmp, m_FCmp, m_SpecificCmp, m_SpecificICmp, m_SpecificFCmp, m_c_ICmp, CmpClass_match, SpecificCmpClass_match
- **[llvm]** PatternMatch m_SpecificMask now uses Val instead of MaskRef
  - Old: `m_SpecificMask(ArrayRef<int> &MaskRef)`
  - New: `m_SpecificMask(ArrayRef<int> Val)`
  - Grep patterns: m_SpecificMask, MaskRef
- **[llvm]** PatternMatch signum pattern refactored to use m_Deferred and m_c_Or
  - Old: `m_AShr(m_Value(OpL), ...), m_LShr(m_Neg(m_Value(OpR)), ...), m_Or(LHS, RHS)`
  - New: `m_AShr(m_Value(Op), ...), m_LShr(m_Neg(m_Deferred(Op)), ...), m_c_Or(LHS, RHS)`
  - Grep patterns: m_Deferred, m_c_Or, signum pattern
- **[llvm]** DIBuilder createObjectPointerType now requires Implicit parameter
  - Old: `DIBuilder::createObjectPointerType(DIType *Ty)`
  - New: `DIBuilder::createObjectPointerType(DIType *Ty, bool Implicit)`
  - Grep patterns: createObjectPointerType
- **[llvm]** ConstantRangeList getBitWidth now returns actual range bitwidth instead of hardcoded 64
  - Old: `uint32_t getBitWidth() const { return 64; }`
  - New: `uint32_t getBitWidth() const { return Ranges.front().getBitWidth(); }`
  - Grep patterns: ConstantRangeList, getBitWidth
- **[llvm]** LLVMContext emitError with LocCookie parameter removed
  - Old: `void emitError(uint64_t LocCookie, const Twine &ErrorStr)`
  - New: `N/A (removed)`
  - Grep patterns: emitError, LocCookie
- **[llvm]** Intrinsics lookupLLVMIntrinsicByName function removed
  - Old: `int lookupLLVMIntrinsicByName(ArrayRef<const char *> NameTable, StringRef Name, StringRef Target = "")`
  - New: `N/A (removed)`
  - Grep patterns: lookupLLVMIntrinsicByName
- **[llvm]** Value stripAndAccumulateConstantOffsets now accepts ExternalAnalysis callback
  - Old: `Value *stripAndAccumulateConstantOffsets(const DataLayout &DL, APInt &Offset, bool AllowNonInbounds, bool AllowInvariantGroup = false)`
  - New: `Value *stripAndAccumulateConstantOffsets(const DataLayout &DL, APInt &Offset, bool AllowNonInbounds, bool AllowInvariantGroup = false, function_ref<bool(Value &Value, APInt &Offset)> ExternalAnalysis = {})`
  - Grep patterns: stripAndAccumulateConstantOffsets, ExternalAnalysis
- **[llvm]** ICmpInst isCommutative now static method taking Predicate parameter
  - Old: `bool isCommutative() const { return isEquality(); }`
  - New: `static bool isCommutative(Predicate P) { return isEquality(P); }`
  - Grep patterns: isCommutative, ICmpInst
- **[llvm]** FCmpInst isCommutative now static method taking Predicate parameter
  - Old: `bool isCommutative() const { ... }`
  - New: `static bool isCommutative(Predicate Pred) { ... }`
  - Grep patterns: isCommutative, FCmpInst
- **[llvm]** DebugLoc methods isAnchor, isEntry, isLoop now const
  - Old: `bool isAnchor(), bool isEntry(), bool isLoop()`
  - New: `bool isAnchor() const, bool isEntry() const, bool isLoop() const`
  - Grep patterns: isAnchor, isEntry, isLoop
- **[llvm]** ModuleSummaryIndex BitcodeSummaryVersion incremented to 12
  - Old: `static constexpr uint64_t BitcodeSummaryVersion = 11`
  - New: `static constexpr uint64_t BitcodeSummaryVersion = 12`
  - Grep patterns: BitcodeSummaryVersion, ModuleSummaryIndex
- **[llvm]** DepthFirstIterator iterator_category now uses type_traits
  - Old: `using iterator_category = std::forward_iterator_tag`
  - New: `using iterator_category = std::conditional_t<...>`
  - Grep patterns: DepthFirstIterator, iterator_category
- **[llvm]** IntervalMap Capacity changed from enum to static constexpr
  - Old: `enum { Capacity = N }`
  - New: `static constexpr unsigned Capacity = N`
  - Grep patterns: IntervalMap
- **[llvm]** PointerUnion is/get methods now template-less
  - Old: `template <typename T> inline bool is() const, template <typename T> inline T get() const`
  - New: `inline bool is() const, inline T get() const`
  - Grep patterns: PointerUnion
- **[llvm]** PostOrderIterator iterator_category now uses type_traits
  - Old: `using iterator_category = std::forward_iterator_tag`
  - New: `using iterator_category = std::conditional_t<...>`
  - Grep patterns: PostOrderIterator, iterator_category
- **[llvm]** function_ref now marked with LLVM_GSL_POINTER attribute
  - Old: `class function_ref<Ret(Params...)>`
  - New: `class LLVM_GSL_POINTER function_ref<Ret(Params...)>`
  - Grep patterns: function_ref, LLVM_GSL_POINTER
- **[llvm]** RuntimeLibcalls corrects F128 minimum/maximum function names
  - Old: `FMINIMUM_F128 -> fminmuml, FMAXIMUM_F128 -> fmaxmuml, FMINIMUMNUM_F128 -> fminmum_numl, FMAXIMUMNUM_F128 -> fmaxmum_numl`
  - New: `FMINIMUM_F128 -> fminimuml, FMAXIMUM_F128 -> fmaximuml, FMINIMUMNUM_F128 -> fminimum_numl, FMAXIMUMNUM_F128 -> fmaximum_numl`
  - Grep patterns: fminmuml, fmaxmuml, fminmum_numl, fmaxmum_numl, RuntimeLibcalls
- **[llvm]** Debug.h DEBUG_WITH_TYPE and LLVM_DEBUG now use variadic macros
  - Old: `#define DEBUG_WITH_TYPE(TYPE, X), #define LLVM_DEBUG(X)`
  - New: `#define DEBUG_WITH_TYPE(TYPE, ...), #define LLVM_DEBUG(...)`
  - Grep patterns: DEBUG_WITH_TYPE, LLVM_DEBUG
- **[llvm]** Error.h ErrorAsOutParameter constructor now initializes Err member
  - Old: `ErrorAsOutParameter(Error &Err)`
  - New: `ErrorAsOutParameter(Error &Err) : Err(&Err)`
  - Grep patterns: ErrorAsOutParameter
- **[llvm]** FileSystem.h removes sys/stat.h include
  - Old: `#include <sys/stat.h>`
  - New: `N/A (removed)`
  - Grep patterns: FileSystem, sys/stat.h
- **[llvm]** MathExtras.h corrects Euler's number constant precision
  - Old: `constexpr double e = 2.7182818284590452354 (0x1.5bf0a8b145749P+1)`
  - New: `constexpr double e = 2.7182818284590452354 (0x1.5bf0a8b145769P+1)`
  - Grep patterns: MathExtras
- **[llvm]** Path.h functions now marked with LLVM_LIFETIME_BOUND
  - Old: `const_iterator begin(StringRef path, Style style = Style::native)`
  - New: `const_iterator begin(StringRef path LLVM_LIFETIME_BOUND, Style style = Style::native)`
  - Grep patterns: LLVM_LIFETIME_BOUND, rbegin, remove_leading_dotslash, root_name, root_directory, root_path, relative_path, parent_path, filename, extension
- **[llvm]** TimeProfiler TimeTraceScope constructors now use member initializers
  - Old: `TimeTraceScope(StringRef Name) { Entry = timeTraceProfilerBegin(Name, StringRef("")); }`
  - New: `TimeTraceScope(StringRef Name) : Entry(timeTraceProfilerBegin(Name, StringRef())) {}`
  - Grep patterns: TimeTraceScope, timeTraceProfilerBegin
- **[llvm]** Timer.h refactors TimerGroup API with acquireTimerGlobals
  - Old: `static std::unique_ptr<TimerGroup> aquireDefaultGroup()`
  - New: `static void *acquireTimerGlobals()`
  - Grep patterns: acquireTimerGlobals, aquireDefaultGroup, TimerGlobals, yieldTo
- **[llvm]** TypeName.h refactors getTypeName with detail namespace
  - Old: `inline StringRef getTypeName()`
  - New: `namespace detail { template <typename DesiredTypeName> inline StringRef getTypeNameImpl() }, template <typename DesiredTypeName> inline StringRef getTypeName()`
  - Grep patterns: getTypeName, getTypeNameImpl, detail
- **[mlir]** DataFlow SparseAnalysis getAnchor now uses cast instead of get
  - Old: `Value getAnchor() const { return AnalysisState::getAnchor().get<Value>(); }`
  - New: `Value getAnchor() const { return cast<Value>(AnalysisState::getAnchor()); }`
  - Grep patterns: getAnchor, SparseAnalysis
- **[mlir]** DataFlowFramework refactors analysisStates storage structure
  - Old: `DenseMap<std::pair<LatticeAnchor, TypeID>, std::unique_ptr<AnalysisState>>`
  - New: `DenseMap<LatticeAnchor, DenseMap<TypeID, std::unique_ptr<AnalysisState>>, DenseMapInfo<LatticeAnchor::ParentTy>>`
  - Grep patterns: analysisStates, LatticeAnchor, eraseAllStates
- **[mlir]** GPUCommonPass now includes GPU utils header and typeCheckKernelArgs parameter
  - Old: `#include "mlir/Dialect/GPU/Transforms/Utils.h"`
  - New: `#include "mlir/Dialect/GPU/Utils/GPUUtils.h", bool typeCheckKernelArgs = false`
  - Grep patterns: GPUCommonPass, GPUUtils, typeCheckKernelArgs
- **[mlir]** LLVMCommon Pattern refactored for OneToN conversion support
  - Old: `rewrite(cast<SourceOp>(op), OpAdaptor(operands, cast<SourceOp>(op)), ...)`
  - New: `OneToNOpAdaptor, rewrite(Operation *op, ArrayRef<ValueRange> operands, ...), virtual void rewrite(SourceOp op, OneToNOpAdaptor adaptor, ...)`
  - Grep patterns: OneToNOpAdaptor, LLVMCommon, Pattern
- **[mlir]** LLVMCommon TypeConverter getMemRefDescriptorFields now public
  - Old: `private SmallVector<Type, 5> getMemRefDescriptorFields(MemRefType type, bool unpackAggregates) const`
  - New: `public SmallVector<Type, 5> getMemRefDescriptorFields(MemRefType type, bool unpackAggregates) const`
  - Grep patterns: getMemRefDescriptorFields, getUnrankedMemRefDescriptorFields
- **[mlir]** SCFToEmitC populateSCFToEmitCConversionPatterns now requires additional parameter
  - Old: `void populateSCFToEmitCConversionPatterns(RewritePatternSet &patterns)`
  - New: `void populateSCFToEmitCConversionPatterns(RewritePatternSet &patterns, ...)`
  - Grep patterns: populateSCFToEmitCConversionPatterns, SCFToEmitC
- **[mlir]** AffineVectorLoadOp and AffineVectorStoreOp now use AnyVectorOfNonZeroRank
  - Old: `let results = (outs AnyVector:$result), let arguments = (ins AnyVector:$value, ...)`
  - New: `let results = (outs AnyVectorOfNonZeroRank:$result), let arguments = (ins AnyVectorOfNonZeroRank:$value, ...)`
  - Grep patterns: AffineVectorLoadOp, AffineVectorStoreOp, AnyVectorOfNonZeroRank
- **[mlir]** Affine Utils delinearizeIndex now requires hasOuterBound parameter
  - Old: `ArrayRef<Value> basis), ArrayRef<OpFoldResult> basis)`
  - New: `ArrayRef<Value> basis, bool hasOuterBound = true), ArrayRef<OpFoldResult> basis, bool hasOuterBound = true)`
  - Grep patterns: delinearizeIndex, hasOuterBound
- **[mlir]** Arith CmpIPredicate and CmpFPredicate getPredicateByName removed
  - Old: `static arith::CmpIPredicate getPredicateByName(StringRef name), static arith::CmpFPredicate getPredicateByName(StringRef name)`
  - New: `N/A (removed`

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APFloat PPC double-double conversion methods renamed with Legacy suffix
OLD_API: APFloat::convertPPCDoubleDoubleAPFloatToAPInt
NEW_API: APFloat::convertPPCDoubleDoubleLegacyAPFloatToAPInt
GREP_PATTERNS: convertPPCDoubleDoubleAPFloatToAPInt, convertPPCDoubleDoubleLegacy
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APFloat PPC double-double initialization methods renamed with Legacy suffix
OLD_API: APFloat::initFromPPCDoubleDoubleAPInt
NEW_API: APFloat::initFromPPCDoubleDoubleLegacyAPInt
GREP_PATTERNS: initFromPPCDoubleDoubleAPInt, initFromPPCDoubleDoubleLegacy
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: SmallPtrSet internal storage refactored from SmallArray to IsSmall flag
OLD_API: SmallPtrSetImplBase::SmallArray, SmallPtrSetImplBase::isSmall()
NEW_API: SmallPtrSetImplBase::IsSmall, SmallPtrSetImplBase::isSmall()
GREP_PATTERNS: SmallArray, isSmall, CopyFrom, MoveFrom, swap
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: SmallPtrSet swap/copy/move methods now require SmallStorage parameters
OLD_API: void swap(SmallPtrSetImplBase &RHS)
NEW_API: void swap(const void **SmallStorage, const void **RHSSmallStorage, SmallPtrSetImplBase &RHS)
GREP_PATTERNS: swap, copyFrom, moveFrom, moveHelper, copyHelper
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IRBuilder FMFSource parameter type changed from Instruction* to FMFSource class
OLD_API: CreateFAddFMF(Value *L, Value *R, Instruction *FMFSource, ...)
NEW_API: CreateFAddFMF(Value *L, Value *R, FMFSource FMFSource, ...)
GREP_PATTERNS: CreateFAddFMF, CreateFSubFMF, CreateFMulFMF, CreateFDivFMF, CreateFRemFMF, CreateFNegFMF, FMFSource
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IRBuilder masked load/store operations now require MaybeAlign parameter
OLD_API: CreateMaskedExpandLoad(Type *Ty, Value *Ptr, Value *Mask = nullptr, ...)
NEW_API: CreateMaskedExpandLoad(Type *Ty, Value *Ptr, MaybeAlign Align, Value *Mask = nullptr, ...)
GREP_PATTERNS: CreateMaskedExpandLoad, CreateMaskedCompressStore
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IRBuilder FP cast methods now support FMFSource parameter
OLD_API: CreateFPTrunc(Value *V, Type *DestTy, const Twine &Name = "")
NEW_API: CreateFPTrunc(Value *V, Type *DestTy, const Twine &Name = "", FMFSource FMFSource = {})
GREP_PATTERNS: CreateFPTrunc, CreateFPTruncFMF, CreateFPExt, CreateFPExtFMF, CreateFPCast
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IRBuilder CreateFCmpFMF now requires FMFSource parameter
OLD_API: CreateFCmp(CmpInst::Predicate P, Value *LHS, Value *RHS, bool IsSignaling)
NEW_API: CreateFCmpFMF(CmpInst::Predicate P, Value *LHS, Value *RHS, FMFSource FMFSource, bool IsSignaling)
GREP_PATTERNS: CreateFCmp, CreateFCmpFMF
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: CmpInst predicate methods moved to CmpPredicate class
OLD_API: CmpInst::getSignedPredicate, CmpInst::getUnsignedPredicate, CmpInst::getFlippedSignednessPredicate
NEW_API: CmpPredicate::getSignedPredicate, CmpPredicate::getUnsignedPredicate, CmpPredicate::getFlippedSignednessPredicate
GREP_PATTERNS: getSignedPredicate, getUnsignedPredicate, getFlippedSignednessPredicate, isImpliedTrueByMatchingCmp, isImpliedFalseByMatchingCmp
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: New CmpPredicate class introduced for comparison predicate handling
OLD_API: ICmpInst::Predicate, FCmpInst::Predicate
NEW_API: CmpPredicate
GREP_PATTERNS: CmpPredicate, hasSameSign, getMatching, getPreferredSignedPredicate
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: PatternMatch m_Cmp/m_ICmp/m_FCmp now use CmpPredicate instead of raw predicates
OLD_API: m_Cmp(CmpInst::Predicate &Pred, ...), m_ICmp(ICmpInst::Predicate &Pred, ...)
NEW_API: m_Cmp(CmpPredicate &Pred, ...), m_ICmp(CmpPredicate &Pred, ...)
GREP_PATTERNS: m_Cmp, m_ICmp, m_FCmp, m_SpecificCmp, m_SpecificICmp, m_SpecificFCmp, m_c_ICmp, CmpClass_match, SpecificCmpClass_match
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: PatternMatch m_SpecificMask now uses Val instead of MaskRef
OLD_API: m_SpecificMask(ArrayRef<int> &MaskRef)
NEW_API: m_SpecificMask(ArrayRef<int> Val)
GREP_PATTERNS: m_SpecificMask, MaskRef
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: PatternMatch signum pattern refactored to use m_Deferred and m_c_Or
OLD_API: m_AShr(m_Value(OpL), ...), m_LShr(m_Neg(m_Value(OpR)), ...), m_Or(LHS, RHS)
NEW_API: m_AShr(m_Value(Op), ...), m_LShr(m_Neg(m_Deferred(Op)), ...), m_c_Or(LHS, RHS)
GREP_PATTERNS: m_Deferred, m_c_Or, signum pattern
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIBuilder createObjectPointerType now requires Implicit parameter
OLD_API: DIBuilder::createObjectPointerType(DIType *Ty)
NEW_API: DIBuilder::createObjectPointerType(DIType *Ty, bool Implicit)
GREP_PATTERNS: createObjectPointerType
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ConstantRangeList getBitWidth now returns actual range bitwidth instead of hardcoded 64
OLD_API: uint32_t getBitWidth() const { return 64; }
NEW_API: uint32_t getBitWidth() const { return Ranges.front().getBitWidth(); }
GREP_PATTERNS: ConstantRangeList, getBitWidth
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Type system adds containsNonGlobalTargetExtType and containsNonLocalTargetExtType methods
OLD_API: N/A
NEW_API: Type::containsNonGlobalTargetExtType, Type::containsNonLocalTargetExtType
GREP_PATTERNS: containsNonGlobalTargetExtType, containsNonLocalTargetExtType, SCDB_ContainsNonGlobalTargetExtType
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DiagnosticInfo refactored with new DiagnosticInfoGeneric and DiagnosticInfoRegAllocFailure classes
OLD_API: DiagnosticInfoInlineAsm
NEW_API: DiagnosticInfoGeneric, DiagnosticInfoGenericWithLoc, DiagnosticInfoRegAllocFailure
GREP_PATTERNS: DiagnosticInfoGeneric, DiagnosticInfoRegAllocFailure, DK_Generic, DK_GenericWithLoc
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: LLVMContext emitError with LocCookie parameter removed
OLD_API: void emitError(uint64_t LocCookie, const Twine &ErrorStr)
NEW_API: N/A (removed)
GREP_PATTERNS: emitError, LocCookie
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Intrinsics lookupLLVMIntrinsicByName function removed
OLD_API: int lookupLLVMIntrinsicByName(ArrayRef<const char *> NameTable, StringRef Name, StringRef Target = "")
NEW_API: N/A (removed)
GREP_PATTERNS: lookupLLVMIntrinsicByName
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Value stripAndAccumulateConstantOffsets now accepts ExternalAnalysis callback
OLD_API: Value *stripAndAccumulateConstantOffsets(const DataLayout &DL, APInt &Offset, bool AllowNonInbounds, bool AllowInvariantGroup = false)
NEW_API: Value *stripAndAccumulateConstantOffsets(const DataLayout &DL, APInt &Offset, bool AllowNonInbounds, bool AllowInvariantGroup = false, function_ref<bool(Value &Value, APInt &Offset)> ExternalAnalysis = {})
GREP_PATTERNS: stripAndAccumulateConstantOffsets, ExternalAnalysis
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Instruction now has isFPDivRem and hasNonDebugLocLoopMetadata methods
OLD_API: N/A
NEW_API: Instruction::isFPDivRem, Instruction::hasNonDebugLocLoopMetadata
GREP_PATTERNS: isFPDivRem, hasNonDebugLocLoopMetadata
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ICmpInst isCommutative now static method taking Predicate parameter
OLD_API: bool isCommutative() const { return isEquality(); }
NEW_API: static bool isCommutative(Predicate P) { return isEquality(P); }
GREP_PATTERNS: isCommutative, ICmpInst
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: FCmpInst isCommutative now static method taking Predicate parameter
OLD_API: bool isCommutative() const { ... }
NEW_API: static bool isCommutative(Predicate Pred) { ... }
GREP_PATTERNS: isCommutative, FCmpInst
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IntrinsicInst adds MemSetPatternIntrinsic and MemSetPatternInst classes
OLD_API: N/A
NEW_API: MemSetPatternIntrinsic, MemSetPatternInst
GREP_PATTERNS: MemSetPatternIntrinsic, MemSetPatternInst, isVolatile
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DebugLoc methods isAnchor, isEntry, isLoop now const
OLD_API: bool isAnchor(), bool isEntry(), bool isLoop()
NEW_API: bool isAnchor() const, bool isEntry() const, bool isLoop() const
GREP_PATTERNS: isAnchor, isEntry, isLoop
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Module now has move assignment operator
OLD_API: N/A
NEW_API: Module &operator=(Module &&Other)
GREP_PATTERNS: Module, operator=
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ModuleSummaryIndex BitcodeSummaryVersion incremented to 12
OLD_API: static constexpr uint64_t BitcodeSummaryVersion = 11
NEW_API: static constexpr uint64_t BitcodeSummaryVersion = 12
GREP_PATTERNS: BitcodeSummaryVersion, ModuleSummaryIndex
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ModuleSummaryIndex adds TypeIdSaver and canImportGlobalVar method
OLD_API: N/A
NEW_API: TypeIdSaver, canImportGlobalVar
GREP_PATTERNS: TypeIdSaver, canImportGlobalVar, OidGuidMap
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Metadata adds getMostGenericNoaliasAddrspace, getMergedMemProfMetadata, getMergedCallsiteMetadata
OLD_API: N/A
NEW_API: MDNode::getMostGenericNoaliasAddrspace, MDNode::getMergedMemProfMetadata, MDNode::getMergedCallsiteMetadata
GREP_PATTERNS: getMostGenericNoaliasAddrspace, getMergedMemProfMetadata, getMergedCallsiteMetadata
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APInt adds pow function
OLD_API: N/A
NEW_API: APInt::pow(const APInt &X, int64_t N)
GREP_PATTERNS: APInt::pow
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: BitmaskEnum adds shift operator support
OLD_API: N/A
NEW_API: operator<<, operator>>, operator<<=, operator>>=
GREP_PATTERNS: BitmaskEnum, operator<<, operator>>
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DepthFirstIterator iterator_category now uses type_traits
OLD_API: using iterator_category = std::forward_iterator_tag
NEW_API: using iterator_category = std::conditional_t<...>
GREP_PATTERNS: DepthFirstIterator, iterator_category
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IntervalMap Capacity changed from enum to static constexpr
OLD_API: enum { Capacity = N }
NEW_API: static constexpr unsigned Capacity = N
GREP_PATTERNS: IntervalMap, Capacity
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: PointerUnion is/get methods now template-less
OLD_API: template <typename T> inline bool is() const, template <typename T> inline T get() const
NEW_API: inline bool is() const, inline T get() const
GREP_PATTERNS: PointerUnion, is, get
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: PostOrderIterator iterator_category now uses type_traits
OLD_API: using iterator_category = std::forward_iterator_tag
NEW_API: using iterator_category = std::conditional_t<...>
GREP_PATTERNS: PostOrderIterator, iterator_category
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: function_ref now marked with LLVM_GSL_POINTER attribute
OLD_API: class function_ref<Ret(Params...)>
NEW_API: class LLVM_GSL_POINTER function_ref<Ret(Params...)>
GREP_PATTERNS: function_ref, LLVM_GSL_POINTER
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: SmallVectorExtras adds filter_to_vector template functions
OLD_API: N/A
NEW_API: filter_to_vector<Size, ContainerTy, PredicateFn>, filter_to_vector<ContainerTy, PredicateFn>
GREP_PATTERNS: filter_to_vector
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: SparseSet adds Deleter struct for memory management
OLD_API: N/A
NEW_API: SparseSet::Deleter
GREP_PATTERNS: SparseSet, Deleter
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: New StringTable header with constexpr string table support
OLD_API: N/A
NEW_API: StringTable, StringTable::Offset
GREP_PATTERNS: StringTable, Offset
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Attributes adds getCaptureInfo method
OLD_API: N/A
NEW_API: Attribute::getCaptureInfo
GREP_PATTERNS: getCaptureInfo
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: New SanitizeType enum attribute added
OLD_API: N/A
NEW_API: SanitizeType EnumAttr
GREP_PATTERNS: SanitizeType, sanitize_type
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: New CmpPredicate header for comparison predicate handling
OLD_API: N/A
NEW_API: llvm/IR/CmpPredicate.h, CmpPredicate class
GREP_PATTERNS: CmpPredicate, CmpInst::Predicate
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: RuntimeLibcalls corrects F128 minimum/maximum function names
OLD_API: FMINIMUM_F128 -> fminmuml, FMAXIMUM_F128 -> fmaxmuml, FMINIMUMNUM_F128 -> fminmum_numl, FMAXIMUMNUM_F128 -> fmaxmum_numl
NEW_API: FMINIMUM_F128 -> fminimuml, FMAXIMUM_F128 -> fmaximuml, FMINIMUMNUM_F128 -> fminimum_numl, FMAXIMUMNUM_F128 -> fmaximum_numl
GREP_PATTERNS: fminmuml, fmaxmuml, fminmum_numl, fmaxmum_numl, RuntimeLibcalls
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: StructuralHash adds StructuralHash function for GlobalVariable
OLD_API: N/A
NEW_API: StructuralHash(const GlobalVariable &G)
GREP_PATTERNS: StructuralHash, GlobalVariable
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: New VectorTypeUtils header with vector type conversion utilities
OLD_API: N/A
NEW_API: toVectorTy, toVectorizedStructTy, toScalarizedStructTy, isVectorizedStructTy, canVectorizeStructTy, toVectorizedTy, toScalarizedTy, isVectorizedTy, canVectorizeTy
GREP_PATTERNS: VectorTypeUtils, toVectorTy, toVectorizedStructTy
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: New AutoConvert header for z/OS file conversion support
OLD_API: N/A
NEW_API: getzOSFileTag, needzOSConversion
GREP_PATTERNS: AutoConvert, getzOSFileTag, needzOSConversion
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Debug.h DEBUG_WITH_TYPE and LLVM_DEBUG now use variadic macros
OLD_API: #define DEBUG_WITH_TYPE(TYPE, X), #define LLVM_DEBUG(X)
NEW_API: #define DEBUG_WITH_TYPE(TYPE, ...), #define LLVM_DEBUG(...)
GREP_PATTERNS: DEBUG_WITH_TYPE, LLVM_DEBUG
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Error.h ErrorAsOutParameter constructor now initializes Err member
OLD_API: ErrorAsOutParameter(Error &Err)
NEW_API: ErrorAsOutParameter(Error &Err) : Err(&Err)
GREP_PATTERNS: ErrorAsOutParameter
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: FileSystem.h removes sys/stat.h include
OLD_API: #include <sys/stat.h>
NEW_API: N/A (removed)
GREP_PATTERNS: FileSystem, sys/stat.h
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: MathExtras.h corrects Euler's number constant precision
OLD_API: constexpr double e = 2.7182818284590452354 (0x1.5bf0a8b145749P+1)
NEW_API: constexpr double e = 2.7182818284590452354 (0x1.5bf0a8b145769P+1)
GREP_PATTERNS: MathExtras, Euler
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Memory.h adds utility include
OLD_API: N/A
NEW_API: #include <utility>
GREP_PATTERNS: Memory.h
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: New ModRef.h with CaptureComponents enum and CaptureInfo class
OLD_API: N/A
NEW_API: CaptureComponents, CaptureInfo, capturesNothing, capturesAnything, capturesAddress
GREP_PATTERNS: CaptureComponents, CaptureInfo, capturesNothing
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Path.h functions now marked with LLVM_LIFETIME_BOUND
OLD_API: const_iterator begin(StringRef path, Style style = Style::native)
NEW_API: const_iterator begin(StringRef path LLVM_LIFETIME_BOUND, Style style = Style::native)
GREP_PATTERNS: LLVM_LIFETIME_BOUND, begin, end, rbegin, rend, remove_leading_dotslash, root_name, root_directory, root_path, relative_path, parent_path, filename, stem, extension
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Recycler now has move constructor
OLD_API: N/A
NEW_API: Recycler(Recycler &&Other)
GREP_PATTERNS: Recycler, move constructor
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: TargetOpcodes adds G_ABDS and G_ABDU opcodes
OLD_API: N/A
NEW_API: G_ABDS, G_ABDU
GREP_PATTERNS: G_ABDS, G_ABDU, TargetOpcodes
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: TimeProfiler TimeTraceScope constructors now use member initializers
OLD_API: TimeTraceScope(StringRef Name) { Entry = timeTraceProfilerBegin(Name, StringRef("")); }
NEW_API: TimeTraceScope(StringRef Name) : Entry(timeTraceProfilerBegin(Name, StringRef())) {}
GREP_PATTERNS: TimeTraceScope, timeTraceProfilerBegin
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Timer.h refactors TimerGroup API with acquireTimerGlobals
OLD_API: static std::unique_ptr<TimerGroup> aquireDefaultGroup()
NEW_API: static void *acquireTimerGlobals()
GREP_PATTERNS: acquireTimerGlobals, aquireDefaultGroup, TimerGlobals, yieldTo
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: TypeName.h refactors getTypeName with detail namespace
OLD_API: inline StringRef getTypeName()
NEW_API: namespace detail { template <typename DesiredTypeName> inline StringRef getTypeNameImpl() }, template <typename DesiredTypeName> inline StringRef getTypeName()
GREP_PATTERNS: getTypeName, getTypeNameImpl, detail
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Win64EH.h adds getEpilogOffset method
OLD_API: N/A
NEW_API: uint32_t getEpilogOffset() const
GREP_PATTERNS: getEpilogOffset, Win64EH
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: YAMLTraits.h adds array include and SequenceTraits specialization
OLD_API: N/A
NEW_API: #include <array>, SequenceTraits<std::array<...>>
GREP_PATTERNS: YAMLTraits, SequenceTraits, array
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DataFlow SparseAnalysis getAnchor now uses cast instead of get
OLD_API: Value getAnchor() const { return AnalysisState::getAnchor().get<Value>(); }
NEW_API: Value getAnchor() const { return cast<Value>(AnalysisState::getAnchor()); }
GREP_PATTERNS: getAnchor, SparseAnalysis
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DataFlowFramework refactors analysisStates storage structure
OLD_API: DenseMap<std::pair<LatticeAnchor, TypeID>, std::unique_ptr<AnalysisState>>
NEW_API: DenseMap<LatticeAnchor, DenseMap<TypeID, std::unique_ptr<AnalysisState>>, DenseMapInfo<LatticeAnchor::ParentTy>>
GREP_PATTERNS: analysisStates, LatticeAnchor, eraseAllStates
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: New ConvertToLLVM conversion interface and patterns
OLD_API: N/A
NEW_API: ConvertToLLVMAttrInterface, ConvertToLLVMOpInterface, populateOpConvertToLLVMConversionPatterns
GREP_PATTERNS: ConvertToLLVM, ToLLVMInterface, populateOpConvertToLLVMConversionPatterns
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPUCommonPass now includes GPU utils header and typeCheckKernelArgs parameter
OLD_API: #include "mlir/Dialect/GPU/Transforms/Utils.h"
NEW_API: #include "mlir/Dialect/GPU/Utils/GPUUtils.h", bool typeCheckKernelArgs = false
GREP_PATTERNS: GPUCommonPass, GPUUtils, typeCheckKernelArgs
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: New GPUToLLVM and GPUToNVVM interface registration headers
OLD_API: N/A
NEW_API: registerConvertGpuToLLVMInterface, registerConvertGpuToNVVMInterface
GREP_PATTERNS: GPUToLLVM, GPUToNVVM, registerConvert
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPUToNVVMPass adds configureGpuToNVVMTypeConverter function
OLD_API: N/A
NEW_API: configureGpuToNVVMTypeConverter
GREP_PATTERNS: configureGpuToNVVMTypeConverter, GPUToNVVMPass
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMCommon Pattern refactored for OneToN conversion support
OLD_API: rewrite(cast<SourceOp>(op), OpAdaptor(operands, cast<SourceOp>(op)), ...)
NEW_API: OneToNOpAdaptor, rewrite(Operation *op, ArrayRef<ValueRange> operands, ...), virtual void rewrite(SourceOp op, OneToNOpAdaptor adaptor, ...)
GREP_PATTERNS: OneToNOpAdaptor, LLVMCommon, Pattern
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMCommon TypeConverter getMemRefDescriptorFields now public
OLD_API: private SmallVector<Type, 5> getMemRefDescriptorFields(MemRefType type, bool unpackAggregates) const
NEW_API: public SmallVector<Type, 5> getMemRefDescriptorFields(MemRefType type, bool unpackAggregates) const
GREP_PATTERNS: getMemRefDescriptorFields, getUnrankedMemRefDescriptorFields
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: New MeshToMPI conversion pass
OLD_API: N/A
NEW_API: ConvertMeshToMPIPass, MeshToMPI.h
GREP_PATTERNS: MeshToMPI, ConvertMeshToMPIPass
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SCFToEmitC populateSCFToEmitCConversionPatterns now requires additional parameter
OLD_API: void populateSCFToEmitCConversionPatterns(RewritePatternSet &patterns)
NEW_API: void populateSCFToEmitCConversionPatterns(RewritePatternSet &patterns, ...)
GREP_PATTERNS: populateSCFToEmitCConversionPatterns, SCFToEmitC
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AffineDelinearizeIndexOp refactored with new basis handling
OLD_API: def AffineDelinearizeIndexOp : Affine_Op<"delinearize_index", [Pure, DeclareOpInterfaceMethods<InferTypeOpInterface>]>
NEW_API: def AffineDelinearizeIndexOp : Affine_Op<"delinearize_index", [Pure]>, hasOuterBound, getEffectiveBasis, getPaddedBasis
GREP_PATTERNS: AffineDelinearizeIndexOp, hasOuterBound, getEffectiveBasis, getPaddedBasis
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AffineVectorLoadOp and AffineVectorStoreOp now use AnyVectorOfNonZeroRank
OLD_API: let results = (outs AnyVector:$result), let arguments = (ins AnyVector:$value, ...)
NEW_API: let results = (outs AnyVectorOfNonZeroRank:$result), let arguments = (ins AnyVectorOfNonZeroRank:$value, ...)
GREP_PATTERNS: AffineVectorLoadOp, AffineVectorStoreOp, AnyVectorOfNonZeroRank
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine LoopUtils adds numEnclosingInvariantLoops function
OLD_API: N/A
NEW_API: int64_t numEnclosingInvariantLoops(OpOperand &operand)
GREP_PATTERNS: numEnclosingInvariantLoops, LoopUtils
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine Transforms adds populateAffineExpandIndexOpsAsAffinePatterns
OLD_API: N/A
NEW_API: void populateAffineExpandIndexOpsAsAffinePatterns(RewritePatternSet &patterns)
GREP_PATTERNS: populateAffineExpandIndexOpsAsAffinePatterns, Affine
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine Utils delinearizeIndex now requires hasOuterBound parameter
OLD_API: ArrayRef<Value> basis), ArrayRef<OpFoldResult> basis)
NEW_API: ArrayRef<Value> basis, bool hasOuterBound = true), ArrayRef<OpFoldResult> basis, bool hasOuterBound = true)
GREP_PATTERNS: delinearizeIndex, hasOuterBound
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Arith CmpIPredicate and CmpFPredicate getPredicateByName removed
OLD_API: static arith::CmpIPredicate getPredicateByName(StringRef name), static arith::CmpFPredicate getPredicateByName(StringRef name)
NEW_API: N/A (removed