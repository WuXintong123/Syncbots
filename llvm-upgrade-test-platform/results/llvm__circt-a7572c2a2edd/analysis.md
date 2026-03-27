# LLVM Changelog Analysis
**From:** c6c2e21028ca
**To:** 4425b513f3f6

## Breaking Changes

- **[llvm]** APFloat and APInt now require LLVM_ABI annotations on public methods
  - Old: `void print(raw_ostream &OS) const;`
  - New: `LLVM_ABI void print(raw_ostream &OS) const;`
  - Grep patterns: APFloat::, APInt::, APFixedPoint::, APSInt::
- **[llvm]** APFloat constructors and conversion methods now require LLVM_ABI annotations
  - Old: `IEEEFloat(const fltSemantics &);`
  - New: `LLVM_ABI IEEEFloat(const fltSemantics &);`
  - Grep patterns: IEEEFloat::, DoubleAPFloat::, convertToDouble, convertToFloat
- **[llvm]** APInt arithmetic operations now require LLVM_ABI annotations
  - Old: `APInt udiv(const APInt &RHS) const;`
  - New: `LLVM_ABI APInt udiv(const APInt &RHS) const;`
  - Grep patterns: APInt::udiv, APInt::sdiv, APInt::urem, APInt::srem
- **[llvm]** ADT container classes now require LLVM_ABI annotations
  - Old: `explicit FoldingSetBase(unsigned Log2InitSize = 6);`
  - New: `LLVM_ABI explicit FoldingSetBase(unsigned Log2InitSize = 6);`
  - Grep patterns: FoldingSetBase::, SmallPtrSetImplBase::, StringMapImpl::
- **[llvm]** PatternMatch match() methods now const-qualified
  - Old: `template <typename OpTy> bool match(OpTy *V) {`
  - New: `template <typename OpTy> bool match(OpTy *V) const {`
  - Grep patterns: PatternMatch.h, match(OpTy
- **[llvm]** Value class use list handling changed for ConstantData
  - Old: `bool hasOneUse() const { return hasSingleElement(uses()); }`
  - New: `bool hasOneUse() const { return UseList && hasSingleElement(uses()); }`
  - Grep patterns: Value::hasOneUse, Value::hasUseList, ConstantData
- **[llvm]** Value.def reordered constant value definitions
  - Old: `HANDLE_GLOBAL_VALUE(Function), HANDLE_CONSTANT(BlockAddress), ...`
  - New: `HANDLE_CONSTANT(ConstantArray), ..., HANDLE_GLOBAL_VALUE(Function), ...`
  - Grep patterns: Value.def, ConstantFirstVal, ConstantDataFirstVal
- **[llvm]** Module::getOrInsertGlobal now returns GlobalVariable instead of Constant
  - Old: `Constant *getOrInsertGlobal(StringRef Name, Type *Ty);`
  - New: `GlobalVariable *getOrInsertGlobal(StringRef Name, Type *Ty);`
  - Grep patterns: getOrInsertGlobal
- **[llvm]** DataLayout::StructLayout changed from public to private inheritance
  - Old: `class StructLayout final : public TrailingObjects<StructLayout, TypeSize>`
  - New: `class StructLayout final : private TrailingObjects<StructLayout, TypeSize>`
  - Grep patterns: StructLayout, TrailingObjects
- **[llvm]** IRBuilder memory intrinsic methods removed TBAATag parameter
  - Old: `CallInst *CreateMemCpy(..., bool isVolatile = false, MDNode *TBAATag = nullptr, ...)`
  - New: `CallInst *CreateMemCpy(..., bool isVolatile = false, ...)`
  - Grep patterns: CreateMemCpy, CreateMemSet, CreateMemTransferInst, TBAATag
- **[llvm]** IntrinsicInst atomic memory classes removed; MemSetPatternIntrinsic renamed
  - Old: `class AtomicMemIntrinsic, class MemSetPatternIntrinsic`
  - New: `class MemSetPatternInst (inherits from MemSetBase<MemIntrinsic>)`
  - Grep patterns: AtomicMemIntrinsic, AtomicMemSetInst, MemSetPatternIntrinsic, MemSetPatternInst
- **[llvm]** Intrinsics.td vector type classes consolidated
  - Old: `class LLVMHalfElementsVectorType, class LLVMOneThirdElementsVectorType, class LLVMOneFifthElementsVectorType`
  - New: `class LLVMOneNthElementsVectorType<int idx, int n>`
  - Grep patterns: LLVMHalfElementsVectorType, LLVMOneThirdElementsVectorType, LLVMOneFifthElementsVectorType, LLVMOneNthElementsVectorType
- **[llvm]** DiagnosticInfo constructors now use LLVM_LIFETIME_BOUND for Twine parameters
  - Old: `DiagnosticInfoGeneric(const Twine &MsgStr, ...)`
  - New: `DiagnosticInfoGeneric(const Twine &MsgStr LLVM_LIFETIME_BOUND, ...)`
  - Grep patterns: DiagnosticInfoGeneric, DiagnosticInfoInlineAsm, DiagnosticInfoSampleProfile, LLVM_LIFETIME_BOUND
- **[llvm]** DiagnosticInfoPGOProfile CodeRegion parameter changed from Value* to BasicBlock
  - Old: `const Value *CodeRegion = nullptr`
  - New: `const BasicBlock *CodeRegion = nullptr`
  - Grep patterns: DiagnosticInfoPGOProfile, getCodeRegion, CodeRegion
- **[llvm]** DebugInfo::processVariable signature changed
  - Old: `void processVariable(const Module &M, const DILocalVariable *DVI);`
  - New: `void processVariable(DILocalVariable *DVI); void processImportedEntity(DIImportedEntity *Import);`
  - Grep patterns: processVariable, processImportedEntity
- **[llvm]** Metadata bitfield types changed from bool to unsigned with LLVM_PREFERRED_TYPE
  - Old: `bool IsResizable : 1; bool IsLarge : 1;`
  - New: `LLVM_PREFERRED_TYPE(bool) unsigned IsResizable : 1; LLVM_PREFERRED_TYPE(bool) unsigned IsLarge : 1;`
  - Grep patterns: LLVM_PREFERRED_TYPE, IsResizable, IsLarge
- **[llvm]** ModuleSummaryIndex bitfield types changed from bool to unsigned with LLVM_PREFERRED_TYPE
  - Old: `bool HasTailCall : 1;`
  - New: `LLVM_PREFERRED_TYPE(bool) unsigned HasTailCall : 1;`
  - Grep patterns: ModuleSummaryIndex, LLVM_PREFERRED_TYPE, HasTailCall
- **[llvm]** User bitfield types changed from bool to unsigned with LLVM_PREFERRED_TYPE
  - Old: `const bool HasHungOffUses : 1; const bool HasDescriptor : 1;`
  - New: `LLVM_PREFERRED_TYPE(bool) const unsigned HasHungOffUses : 1; LLVM_PREFERRED_TYPE(bool) const unsigned HasDescriptor : 1;`
  - Grep patterns: LLVM_PREFERRED_TYPE, HasHungOffUses, HasDescriptor
- **[llvm]** ImmutableSet bitfield types changed from bool to unsigned with LLVM_PREFERRED_TYPE
  - Old: `bool IsMutable : 1; bool IsDigestCached : 1; bool IsCanonicalized : 1;`
  - New: `LLVM_PREFERRED_TYPE(bool) unsigned IsMutable : 1; LLVM_PREFERRED_TYPE(bool) unsigned IsDigestCached : 1; LLVM_PREFERRED_TYPE(bool) unsigned IsCanonicalized : 1;`
  - Grep patterns: ImmutableSet, LLVM_PREFERRED_TYPE, IsMutable, IsDigestCached, IsCanonicalized
- **[llvm]** Use destructor made implicit
  - Old: `~Use() { ... }`
  - New: `(implicit destructor)`
  - Grep patterns: Use::~Use
- **[llvm]** ConstantFolder and NoFolder anchor() methods removed
  - Old: `virtual void anchor();`
  - New: `(removed)`
  - Grep patterns: ConstantFolder::anchor, NoFolder::anchor
- **[llvm]** Operator classof() method removed for ConstantExpr
  - Old: `static bool classof(const ConstantExpr *CE) { ... }`
  - New: `(removed)`
  - Grep patterns: Operator::classof
- **[llvm]** PassManagerImpl uses structured binding instead of std::tie
  - Old: `bool Inserted; std::tie(RI, Inserted) = AnalysisResults.insert(...)`
  - New: `auto [RI, Inserted] = AnalysisResults.try_emplace(...)`
  - Grep patterns: PassManagerImpl, try_emplace
- **[llvm]** APInt abds() and abdu() return type changed from const APInt to APInt
  - Old: `inline const APInt abds(const APInt &A, const APInt &B)`
  - New: `inline APInt abds(const APInt &A, const APInt &B)`
- **[llvm]** APInt arithmetic helper functions now require LLVM_ABI
  - Old: `APInt RoundDoubleToAPInt(double Double, unsigned width);`
  - New: `LLVM_ABI APInt RoundDoubleToAPInt(double Double, unsigned width);`
  - Grep patterns: RoundDoubleToAPInt, RoundingSDiv, RoundingUDiv, SolveQuadraticEquationWrap, GetMostSignificantDifferentBit, ScaleBitMask
- **[llvm]** APInt slow case methods now require LLVM_ABI
  - Old: `void initSlowCase(uint64_t val, bool isSigned);`
  - New: `LLVM_ABI void initSlowCase(uint64_t val, bool isSigned);`
  - Grep patterns: initSlowCase, shlSlowCase, lshrSlowCase, ashrSlowCase, assignSlowCase, equalSlowCase, countLeadingZerosSlowCase
- **[llvm]** APInt concatSlowCase() removed from public API
  - Old: `APInt concatSlowCase(const APInt &NewLSB) const;`
  - New: `(removed or made private)`
  - Grep patterns: concatSlowCase
- **[llvm]** APInt static helper functions now require LLVM_ABI
  - Old: `static void tcSet(WordType *, WordType, unsigned);`
  - New: `LLVM_ABI static void tcSet(WordType *, WordType, unsigned);`
  - Grep patterns: tcAssign, tcIsZero, tcExtractBit, tcExtract, tcSetBit, tcClearBit, tcNegate, tcAddPart, tcSubtract, tcSubtractPart, tcMultiplyPart, tcMultiply, tcFullMultiply, tcDivide, tcShiftLeft, tcShiftRight, tcCompare
- **[llvm]** APFloat friend functions now use LLVM_ABI_FRIEND
  - Old: `friend int ilogb(const IEEEFloat &Arg);`
  - New: `LLVM_ABI_FRIEND friend int ilogb(const IEEEFloat &Arg);`
  - Grep patterns: LLVM_ABI_FRIEND, scalbn
- **[llvm]** APFloat getExactLog2Abs() now marked LLVM_READONLY
  - Old: `int getExactLog2Abs() const;`
  - New: `LLVM_ABI LLVM_READONLY int getExactLog2Abs() const;`
  - Grep patterns: getExactLog2Abs, LLVM_READONLY
- **[llvm]** APFloat dump() now marked LLVM_DUMP_METHOD
  - Old: `void dump() const;`
  - New: `LLVM_DUMP_METHOD void dump() const;`
  - Grep patterns: LLVM_DUMP_METHOD
- **[llvm]** APFixedPoint methods now require LLVM_ABI
  - Old: `void print(llvm::raw_ostream& OS) const;`
  - New: `LLVM_ABI void print(llvm::raw_ostream &OS) const;`
  - Grep patterns: APFixedPoint::, fitsInFloatSemantics, toOpaqueInt, getFromOpaqueInt, convert, negate, convertToInt, convertToFloat, toString, compare, getMax, getMin, getEpsilon, promoteFloatSemantics, getFromIntValue, getFromFloatValue
- **[llvm]** APFixedPoint getFromIntValue() and getFromFloatValue() signature changed
  - Old: `static APFixedPoint getFromIntValue(const APSInt &Value, bool *Overflow = nullptr);`
  - New: `LLVM_ABI static APFixedPoint getFromIntValue(const APSInt &Value, const FixedPointSemantics &DstFXSema, bool *Overflow = nullptr);`
  - Grep patterns: getFromIntValue, getFromFloatValue
- **[llvm]** APSInt constructor now requires LLVM_ABI
  - Old: `explicit APSInt(StringRef Str);`
  - New: `LLVM_ABI explicit APSInt(StringRef Str);`
  - Grep patterns: APSInt::APSInt, Profile
- **[llvm]** BitmaskEnum operator! now explicitly defined
  - Old: `(implicit via operator overload)`
  - New: `using ::llvm::BitmaskEnumDetail::operator!; constexpr bool operator!(E Val) { ... }`
  - Grep patterns: BitmaskEnum, operator!
- **[llvm]** DAGDeltaAlgorithm and DeltaAlgorithm now require LLVM_ABI
  - Old: `class DAGDeltaAlgorithm { ... }`
  - New: `class LLVM_ABI DAGDeltaAlgorithm { ... }`
  - Grep patterns: DAGDeltaAlgorithm, DeltaAlgorithm, LLVM_ABI
- **[llvm]** DeltaTree methods now require LLVM_ABI
  - Old: `DeltaTree(); int getDeltaAt(unsigned FileIndex) const;`
  - New: `LLVM_ABI DeltaTree(); LLVM_ABI int getDeltaAt(unsigned FileIndex) const;`
  - Grep patterns: DeltaTree::, LLVM_ABI
- **[llvm]** DynamicAPInt static_assert_layout() now requires LLVM_ABI
  - Old: `void static_assert_layout();`
  - New: `LLVM_ABI void static_assert_layout();`
  - Grep patterns: DynamicAPInt::static_assert_layout, LLVM_ABI
- **[llvm]** FloatingPointMode functions removed or changed
  - Old: `FPClassTest fneg(FPClassTest Mask); FPClassTest inverse_fabs(FPClassTest Mask); FPClassTest unknown_sign(FPClassTest Mask);`
  - New: `(removed or moved)`
  - Grep patterns: inverse_fabs, unknown_sign, FloatingPointMode
- **[llvm]** IntEqClasses methods now require LLVM_ABI
  - Old: `void grow(unsigned N); unsigned join(unsigned a, unsigned b);`
  - New: `LLVM_ABI void grow(unsigned N); LLVM_ABI unsigned join(unsigned a, unsigned b);`
  - Grep patterns: IntEqClasses::, LLVM_ABI
- **[llvm]** IntervalMap distribute() and related methods now require LLVM_ABI
  - Old: `IdxPair distribute(unsigned Nodes, unsigned Elements, unsigned Capacity, const unsigned *CurSize, unsigned NewSize[], unsigned Position, bool Grow);`
  - New: `LLVM_ABI IdxPair distribute(unsigned Nodes, unsigned Elements, unsigned Capacity, const unsigned *CurSize, unsigned NewSize[], unsigned Position, bool Grow);`
  - Grep patterns: IntervalMap::distribute, replaceRoot, getLeftSibling, moveLeft, getRightSibling, moveRight, LLVM_ABI
- **[llvm]** RewriteBuffer methods now require LLVM_ABI
  - Old: `void RemoveText(unsigned OrigOffset, unsigned Size, bool removeLineIfEmpty = false);`
  - New: `LLVM_ABI void RemoveText(unsigned OrigOffset, unsigned Size, bool removeLineIfEmpty = false);`
  - Grep patterns: RewriteBuffer::, RemoveText, InsertText, ReplaceText, LLVM_ABI
- **[llvm]** RewriteRope methods now require LLVM_ABI
  - Old: `RopePieceBTreeIterator(const void *N); void MoveToNextPiece();`
  - New: `LLVM_ABI RopePieceBTreeIterator(const void *N); LLVM_ABI void MoveToNextPiece();`
  - Grep patterns: RewriteRope, RopePieceBTree, LLVM_ABI
- **[llvm]** SlowDynamicAPInt methods now require LLVM_ABI
  - Old: `explicit SlowDynamicAPInt(int64_t Val); bool operator==(const SlowDynamicAPInt &O) const;`
  - New: `LLVM_ABI explicit SlowDynamicAPInt(int64_t Val); LLVM_ABI bool operator==(const SlowDynamicAPInt &O) const;`
  - Grep patterns: SlowDynamicAPInt::, LLVM_ABI, LLVM_ABI_FRIEND
- **[llvm]** SmallPtrSetImplBase methods now require LLVM_ABI
  - Old: `SmallPtrSetImplBase(const void **SmallStorage, unsigned SmallSize);`
  - New: `LLVM_ABI SmallPtrSetImplBase(const void **SmallStorage, unsigned SmallSize);`
  - Grep patterns: SmallPtrSetImplBase::, LLVM_ABI
- **[llvm]** SmallVector mallocForGrow() and grow_pod() now require LLVM_ABI
  - Old: `void *mallocForGrow(void *FirstEl, size_t MinSize, size_t TSize, size_t &Capacity);`
  - New: `LLVM_ABI void *mallocForGrow(void *FirstEl, size_t MinSize, size_t TSize, size_t &Capacity);`
  - Grep patterns: SmallVector::mallocForGrow, grow_pod, LLVM_ABI
- **[llvm]** Statistic functions now require LLVM_ABI
  - Old: `void RegisterStatistic(); void EnableStatistics(bool DoPrintOnExit = true);`
  - New: `LLVM_ABI void RegisterStatistic(); LLVM_ABI void EnableStatistics(bool DoPrintOnExit = true);`
  - Grep patterns: Statistic::, RegisterStatistic, EnableStatistics, AreStatisticsEnabled, PrintStatistics, PrintStatisticsJSON, GetStatistics, ResetStatistics, LLVM_ABI
- **[llvm]** StringExtras functions now require LLVM_ABI
  - Old: `StringRef::size_type StrInStrNoCase(StringRef s1, StringRef s2);`
  - New: `LLVM_ABI StringRef::size_type StrInStrNoCase(StringRef s1, StringRef s2);`
  - Grep patterns: StrInStrNoCase, getToken, SplitString, printEscapedString, printHTMLEscaped, printLowerCase, convertToSnakeFromCamelCase, convertToCamelFromSnakeCase, LLVM_ABI
- **[llvm]** StringMapImpl methods now require LLVM_ABI
  - Old: `StringMapImpl(unsigned InitSize, unsigned ItemSize); unsigned RehashTable(unsigned BucketNo = 0);`
  - New: `LLVM_ABI StringMapImpl(unsigned InitSize, unsigned ItemSize); LLVM_ABI unsigned RehashTable(unsigned BucketNo = 0);`
  - Grep patterns: StringMapImpl::, LLVM_ABI
- **[mlir]** DataFlow analysis buildOperationEquivalentLatticeAnchor() return type changed
  - Old: `virtual void buildOperationEquivalentLatticeAnchor(Operation *op) { return; }`
  - New: `virtual void buildOperationEquivalentLatticeAnchor(Operation *op) {}`
  - Grep patterns: buildOperationEquivalentLatticeAnchor, DenseAnalysis
- **[mlir]** DataFlowFramework initializeEquivalentLatticeAnchor() return type changed
  - Old: `virtual void initializeEquivalentLatticeAnchor(Operation *top) { return; }`
  - New: `virtual void initializeEquivalentLatticeAnchor(Operation *top) {}`
  - Grep patterns: initializeEquivalentLatticeAnchor, DataFlowFramework
- **[mlir]** SliceAnalysis getBackwardSlice() now returns LogicalResult
  - Old: `void getBackwardSlice(Operation *op, SetVector<Operation *> *backwardSlice, const BackwardSliceOptions &options = BackwardSliceOptions());`
  - New: `LogicalResult getBackwardSlice(Operation *op, SetVector<Operation *> *backwardSlice, const BackwardSliceOptions &options = BackwardSliceOptions());`
  - Grep patterns: getBackwardSlice, SliceAnalysis
- **[mlir]** LLVMCommon Pattern intrinsicRewrite() and getStridedElementPtr() signature changed
  - Old: `Value getStridedElementPtr(Location loc, MemRefType type, Value memRefDesc, ValueRange indices, ...);`
  - New: `Value getStridedElementPtr(ConversionPatternRewriter &rewriter, Location loc, MemRefType type, Value memRefDesc, ValueRange indices, ...);`
  - Grep patterns: getStridedElementPtr, intrinsicRewrite, LLVMCommon
- **[mlir]** AMX dialect now uses interfaces instead of conversions
  - Old: `set(LLVM_TARGET_DEFINITIONS AMX.td) mlir_tablegen(AMXConversions.inc -gen-llvmir-conversions)`
  - New: `add_mlir_interface(AMXInterfaces)`
  - Grep patterns: AMXInterfaces, AMXConversions
- **[mlir]** Affine Passes.td documentation updated
  - Old: `(old documentation)`
  - New: `to optimize those loads and stores (forwarding them or eliminating them).`
  - Grep patterns: Affine, Passes.td
- **[mlir]** ArmSVE dialect documentation updated for unsigned matrix multiply
  - Old: `(old documentation)`
  - New: `The unsigned by`

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APFloat and APInt now require LLVM_ABI annotations on public methods
OLD_API: void print(raw_ostream &OS) const;
NEW_API: LLVM_ABI void print(raw_ostream &OS) const;
GREP_PATTERNS: APFloat::, APInt::, APFixedPoint::, APSInt::
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APFloat constructors and conversion methods now require LLVM_ABI annotations
OLD_API: IEEEFloat(const fltSemantics &);
NEW_API: LLVM_ABI IEEEFloat(const fltSemantics &);
GREP_PATTERNS: IEEEFloat::, DoubleAPFloat::, convertToDouble, convertToFloat
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APInt arithmetic operations now require LLVM_ABI annotations
OLD_API: APInt udiv(const APInt &RHS) const;
NEW_API: LLVM_ABI APInt udiv(const APInt &RHS) const;
GREP_PATTERNS: APInt::udiv, APInt::sdiv, APInt::urem, APInt::srem
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ADT container classes now require LLVM_ABI annotations
OLD_API: explicit FoldingSetBase(unsigned Log2InitSize = 6);
NEW_API: LLVM_ABI explicit FoldingSetBase(unsigned Log2InitSize = 6);
GREP_PATTERNS: FoldingSetBase::, SmallPtrSetImplBase::, StringMapImpl::
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DenseMap gains new utility methods keys(), values(), lookup_or(), emplace_or_assign()
OLD_API: N/A
NEW_API: auto keys(), auto values(), ValueT lookup_or(), std::pair<iterator, bool> emplace_or_assign()
GREP_PATTERNS: DenseMap::keys, DenseMap::values, DenseMap::lookup_or, DenseMap::emplace_or_assign
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: SmallVector now has DenseMapInfo specialization
OLD_API: N/A
NEW_API: template<> struct DenseMapInfo<llvm::SmallVector<T, N>>
GREP_PATTERNS: DenseMapInfo, SmallVector
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: PatternMatch match() methods now const-qualified
OLD_API: template <typename OpTy> bool match(OpTy *V) {
NEW_API: template <typename OpTy> bool match(OpTy *V) const {
GREP_PATTERNS: PatternMatch.h, match(OpTy
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Value class use list handling changed for ConstantData
OLD_API: bool hasOneUse() const { return hasSingleElement(uses()); }
NEW_API: bool hasOneUse() const { return UseList && hasSingleElement(uses()); }
GREP_PATTERNS: Value::hasOneUse, Value::hasUseList, ConstantData
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Value.def reordered constant value definitions
OLD_API: HANDLE_GLOBAL_VALUE(Function), HANDLE_CONSTANT(BlockAddress), ...
NEW_API: HANDLE_CONSTANT(ConstantArray), ..., HANDLE_GLOBAL_VALUE(Function), ...
GREP_PATTERNS: Value.def, ConstantFirstVal, ConstantDataFirstVal
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Module::getOrInsertGlobal now returns GlobalVariable instead of Constant
OLD_API: Constant *getOrInsertGlobal(StringRef Name, Type *Ty);
NEW_API: GlobalVariable *getOrInsertGlobal(StringRef Name, Type *Ty);
GREP_PATTERNS: getOrInsertGlobal
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DataLayout::StructLayout changed from public to private inheritance
OLD_API: class StructLayout final : public TrailingObjects<StructLayout, TypeSize>
NEW_API: class StructLayout final : private TrailingObjects<StructLayout, TypeSize>
GREP_PATTERNS: StructLayout, TrailingObjects
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IRBuilder memory intrinsic methods removed TBAATag parameter
OLD_API: CallInst *CreateMemCpy(..., bool isVolatile = false, MDNode *TBAATag = nullptr, ...)
NEW_API: CallInst *CreateMemCpy(..., bool isVolatile = false, ...)
GREP_PATTERNS: CreateMemCpy, CreateMemSet, CreateMemTransferInst, TBAATag
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IntrinsicInst atomic memory classes removed; MemSetPatternIntrinsic renamed
OLD_API: class AtomicMemIntrinsic, class MemSetPatternIntrinsic
NEW_API: class MemSetPatternInst (inherits from MemSetBase<MemIntrinsic>)
GREP_PATTERNS: AtomicMemIntrinsic, AtomicMemSetInst, MemSetPatternIntrinsic, MemSetPatternInst
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Intrinsics.td vector type classes consolidated
OLD_API: class LLVMHalfElementsVectorType, class LLVMOneThirdElementsVectorType, class LLVMOneFifthElementsVectorType
NEW_API: class LLVMOneNthElementsVectorType<int idx, int n>
GREP_PATTERNS: LLVMHalfElementsVectorType, LLVMOneThirdElementsVectorType, LLVMOneFifthElementsVectorType, LLVMOneNthElementsVectorType
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Intrinsics.h added getVectorDivisor() method
OLD_API: static_assert(OneFifthVecArgument == OneThirdVecArgument + 1 && ...)
NEW_API: unsigned getVectorDivisor() const { ... }
GREP_PATTERNS: getVectorDivisor, OneFifthVecArgument
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DiagnosticInfo constructors now use LLVM_LIFETIME_BOUND for Twine parameters
OLD_API: DiagnosticInfoGeneric(const Twine &MsgStr, ...)
NEW_API: DiagnosticInfoGeneric(const Twine &MsgStr LLVM_LIFETIME_BOUND, ...)
GREP_PATTERNS: DiagnosticInfoGeneric, DiagnosticInfoInlineAsm, DiagnosticInfoSampleProfile, LLVM_LIFETIME_BOUND
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DiagnosticInfoPGOProfile CodeRegion parameter changed from Value* to BasicBlock*
OLD_API: const Value *CodeRegion = nullptr
NEW_API: const BasicBlock *CodeRegion = nullptr
GREP_PATTERNS: DiagnosticInfoPGOProfile, getCodeRegion, CodeRegion
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIBuilder::createVariantMemberType added new method
OLD_API: N/A
NEW_API: DIDerivedType *createVariantMemberType(DIScope *Scope, DINodeArray Elements, Constant *Discriminant, DIType *Ty)
GREP_PATTERNS: createVariantMemberType
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DataLayout added address space query methods
OLD_API: N/A
NEW_API: unsigned getAddressSize(unsigned AS), unsigned getAddressSizeInBits(unsigned AS), IntegerType *getAddressType(LLVMContext &C, unsigned AddressSpace)
GREP_PATTERNS: getAddressSize, getAddressSizeInBits, getAddressType
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DebugInfo::processVariable signature changed
OLD_API: void processVariable(const Module &M, const DILocalVariable *DVI);
NEW_API: void processVariable(DILocalVariable *DVI); void processImportedEntity(DIImportedEntity *Import);
GREP_PATTERNS: processVariable, processImportedEntity
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DebugLoc added isSameSourceLocation() method
OLD_API: N/A
NEW_API: bool isSameSourceLocation(const DebugLoc &Other) const
GREP_PATTERNS: isSameSourceLocation
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DerivedTypes added getWithSizeAndScalar() static method
OLD_API: N/A
NEW_API: static VectorType *getWithSizeAndScalar(VectorType *SizeTy, Type *EltTy)
GREP_PATTERNS: getWithSizeAndScalar
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: InlineAsm added getAsmString() and getConstraintString() accessors
OLD_API: N/A
NEW_API: StringRef getAsmString() const, StringRef getConstraintString() const
GREP_PATTERNS: getAsmString, getConstraintString
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: LLVMContext added DILocation atom group tracking methods
OLD_API: N/A
NEW_API: void updateDILocationAtomGroupWaterline(uint64_t G), uint64_t incNextDILocationAtomGroup()
GREP_PATTERNS: updateDILocationAtomGroupWaterline, incNextDILocationAtomGroup
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Mangler added HybridPatchableTargetSuffix constant
OLD_API: N/A
NEW_API: constexpr std::string_view HybridPatchableTargetSuffix = "$hp_target"
GREP_PATTERNS: HybridPatchableTargetSuffix
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Metadata bitfield types changed from bool to unsigned with LLVM_PREFERRED_TYPE
OLD_API: bool IsResizable : 1; bool IsLarge : 1;
NEW_API: LLVM_PREFERRED_TYPE(bool) unsigned IsResizable : 1; LLVM_PREFERRED_TYPE(bool) unsigned IsLarge : 1;
GREP_PATTERNS: LLVM_PREFERRED_TYPE, IsResizable, IsLarge
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ModuleSummaryIndex bitfield types changed from bool to unsigned with LLVM_PREFERRED_TYPE
OLD_API: bool HasTailCall : 1;
NEW_API: LLVM_PREFERRED_TYPE(bool) unsigned HasTailCall : 1;
GREP_PATTERNS: ModuleSummaryIndex, LLVM_PREFERRED_TYPE, HasTailCall
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: User bitfield types changed from bool to unsigned with LLVM_PREFERRED_TYPE
OLD_API: const bool HasHungOffUses : 1; const bool HasDescriptor : 1;
NEW_API: LLVM_PREFERRED_TYPE(bool) const unsigned HasHungOffUses : 1; LLVM_PREFERRED_TYPE(bool) const unsigned HasDescriptor : 1;
GREP_PATTERNS: User, LLVM_PREFERRED_TYPE, HasHungOffUses, HasDescriptor
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ImmutableSet bitfield types changed from bool to unsigned with LLVM_PREFERRED_TYPE
OLD_API: bool IsMutable : 1; bool IsDigestCached : 1; bool IsCanonicalized : 1;
NEW_API: LLVM_PREFERRED_TYPE(bool) unsigned IsMutable : 1; LLVM_PREFERRED_TYPE(bool) unsigned IsDigestCached : 1; LLVM_PREFERRED_TYPE(bool) unsigned IsCanonicalized : 1;
GREP_PATTERNS: ImmutableSet, LLVM_PREFERRED_TYPE, IsMutable, IsDigestCached, IsCanonicalized
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Use destructor made implicit
OLD_API: ~Use() { ... }
NEW_API: (implicit destructor)
GREP_PATTERNS: Use::~Use
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ConstantFolder and NoFolder anchor() methods removed
OLD_API: virtual void anchor();
NEW_API: (removed)
GREP_PATTERNS: ConstantFolder::anchor, NoFolder::anchor
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Operator classof() method removed for ConstantExpr
OLD_API: static bool classof(const ConstantExpr *CE) { ... }
NEW_API: (removed)
GREP_PATTERNS: Operator::classof
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: PassManagerImpl uses structured binding instead of std::tie
OLD_API: bool Inserted; std::tie(RI, Inserted) = AnalysisResults.insert(...)
NEW_API: auto [RI, Inserted] = AnalysisResults.try_emplace(...)
GREP_PATTERNS: PassManagerImpl, try_emplace
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APInt abds() and abdu() return type changed from const APInt to APInt
OLD_API: inline const APInt abds(const APInt &A, const APInt &B)
NEW_API: inline APInt abds(const APInt &A, const APInt &B)
GREP_PATTERNS: abds, abdu
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APInt arithmetic helper functions now require LLVM_ABI
OLD_API: APInt RoundDoubleToAPInt(double Double, unsigned width);
NEW_API: LLVM_ABI APInt RoundDoubleToAPInt(double Double, unsigned width);
GREP_PATTERNS: RoundDoubleToAPInt, RoundingSDiv, RoundingUDiv, SolveQuadraticEquationWrap, GetMostSignificantDifferentBit, ScaleBitMask
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APInt slow case methods now require LLVM_ABI
OLD_API: void initSlowCase(uint64_t val, bool isSigned);
NEW_API: LLVM_ABI void initSlowCase(uint64_t val, bool isSigned);
GREP_PATTERNS: initSlowCase, shlSlowCase, lshrSlowCase, ashrSlowCase, assignSlowCase, equalSlowCase, countLeadingZerosSlowCase
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APInt clearBitsSlowCase() method added
OLD_API: N/A
NEW_API: LLVM_ABI void clearBitsSlowCase(unsigned LoBit, unsigned HiBit);
GREP_PATTERNS: clearBitsSlowCase
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APInt clearBits() inline method added
OLD_API: N/A
NEW_API: void clearBits(unsigned LoBit, unsigned HiBit) { ... }
GREP_PATTERNS: clearBits
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APInt concatSlowCase() removed from public API
OLD_API: APInt concatSlowCase(const APInt &NewLSB) const;
NEW_API: (removed or made private)
GREP_PATTERNS: concatSlowCase
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APInt static helper functions now require LLVM_ABI
OLD_API: static void tcSet(WordType *, WordType, unsigned);
NEW_API: LLVM_ABI static void tcSet(WordType *, WordType, unsigned);
GREP_PATTERNS: tcSet, tcAssign, tcIsZero, tcExtractBit, tcExtract, tcSetBit, tcClearBit, tcLSB, tcMSB, tcNegate, tcAdd, tcAddPart, tcSubtract, tcSubtractPart, tcMultiplyPart, tcMultiply, tcFullMultiply, tcDivide, tcShiftLeft, tcShiftRight, tcCompare
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APFloat friend functions now use LLVM_ABI_FRIEND
OLD_API: friend int ilogb(const IEEEFloat &Arg);
NEW_API: LLVM_ABI_FRIEND friend int ilogb(const IEEEFloat &Arg);
GREP_PATTERNS: LLVM_ABI_FRIEND, ilogb, scalbn, frexp
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APFloat getExactLog2Abs() now marked LLVM_READONLY
OLD_API: int getExactLog2Abs() const;
NEW_API: LLVM_ABI LLVM_READONLY int getExactLog2Abs() const;
GREP_PATTERNS: getExactLog2Abs, LLVM_READONLY
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APFloat dump() now marked LLVM_DUMP_METHOD
OLD_API: void dump() const;
NEW_API: LLVM_DUMP_METHOD void dump() const;
GREP_PATTERNS: LLVM_DUMP_METHOD, dump
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APFixedPoint methods now require LLVM_ABI
OLD_API: void print(llvm::raw_ostream& OS) const;
NEW_API: LLVM_ABI void print(llvm::raw_ostream &OS) const;
GREP_PATTERNS: APFixedPoint::, fitsInFloatSemantics, toOpaqueInt, getFromOpaqueInt, convert, add, sub, mul, div, shl, negate, convertToInt, convertToFloat, toString, print, dump, compare, getMax, getMin, getEpsilon, promoteFloatSemantics, getFromIntValue, getFromFloatValue
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APFixedPoint getFromIntValue() and getFromFloatValue() signature changed
OLD_API: static APFixedPoint getFromIntValue(const APSInt &Value, bool *Overflow = nullptr);
NEW_API: LLVM_ABI static APFixedPoint getFromIntValue(const APSInt &Value, const FixedPointSemantics &DstFXSema, bool *Overflow = nullptr);
GREP_PATTERNS: getFromIntValue, getFromFloatValue
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APSInt constructor now requires LLVM_ABI
OLD_API: explicit APSInt(StringRef Str);
NEW_API: LLVM_ABI explicit APSInt(StringRef Str);
GREP_PATTERNS: APSInt::APSInt, Profile
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: BitmaskEnum operator! now explicitly defined
OLD_API: (implicit via operator overload)
NEW_API: using ::llvm::BitmaskEnumDetail::operator!; constexpr bool operator!(E Val) { ... }
GREP_PATTERNS: BitmaskEnum, operator!
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DAGDeltaAlgorithm and DeltaAlgorithm now require LLVM_ABI
OLD_API: class DAGDeltaAlgorithm { ... }
NEW_API: class LLVM_ABI DAGDeltaAlgorithm { ... }
GREP_PATTERNS: DAGDeltaAlgorithm, DeltaAlgorithm, LLVM_ABI
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DeltaTree methods now require LLVM_ABI
OLD_API: DeltaTree(); int getDeltaAt(unsigned FileIndex) const;
NEW_API: LLVM_ABI DeltaTree(); LLVM_ABI int getDeltaAt(unsigned FileIndex) const;
GREP_PATTERNS: DeltaTree::, LLVM_ABI
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DynamicAPInt static_assert_layout() now requires LLVM_ABI
OLD_API: void static_assert_layout();
NEW_API: LLVM_ABI void static_assert_layout();
GREP_PATTERNS: DynamicAPInt::static_assert_layout, LLVM_ABI
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: FloatingPointMode functions removed or changed
OLD_API: FPClassTest fneg(FPClassTest Mask); FPClassTest inverse_fabs(FPClassTest Mask); FPClassTest unknown_sign(FPClassTest Mask);
NEW_API: (removed or moved)
GREP_PATTERNS: fneg, inverse_fabs, unknown_sign, FloatingPointMode
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IntEqClasses methods now require LLVM_ABI
OLD_API: void grow(unsigned N); unsigned join(unsigned a, unsigned b);
NEW_API: LLVM_ABI void grow(unsigned N); LLVM_ABI unsigned join(unsigned a, unsigned b);
GREP_PATTERNS: IntEqClasses::, LLVM_ABI
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IntervalMap distribute() and related methods now require LLVM_ABI
OLD_API: IdxPair distribute(unsigned Nodes, unsigned Elements, unsigned Capacity, const unsigned *CurSize, unsigned NewSize[], unsigned Position, bool Grow);
NEW_API: LLVM_ABI IdxPair distribute(unsigned Nodes, unsigned Elements, unsigned Capacity, const unsigned *CurSize, unsigned NewSize[], unsigned Position, bool Grow);
GREP_PATTERNS: IntervalMap::distribute, replaceRoot, getLeftSibling, moveLeft, getRightSibling, moveRight, LLVM_ABI
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: MapVector added getArrayRef() method
OLD_API: N/A
NEW_API: ArrayRef<value_type> getArrayRef() const { return Vector; }
GREP_PATTERNS: getArrayRef
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: RewriteBuffer methods now require LLVM_ABI
OLD_API: void RemoveText(unsigned OrigOffset, unsigned Size, bool removeLineIfEmpty = false);
NEW_API: LLVM_ABI void RemoveText(unsigned OrigOffset, unsigned Size, bool removeLineIfEmpty = false);
GREP_PATTERNS: RewriteBuffer::, RemoveText, InsertText, ReplaceText, LLVM_ABI
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: RewriteRope methods now require LLVM_ABI
OLD_API: RopePieceBTreeIterator(const void *N); void MoveToNextPiece();
NEW_API: LLVM_ABI RopePieceBTreeIterator(const void *N); LLVM_ABI void MoveToNextPiece();
GREP_PATTERNS: RewriteRope, RopePieceBTree, LLVM_ABI
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: STLExtras added uninitialized_copy() function
OLD_API: N/A
NEW_API: auto uninitialized_copy(R &&Src, IterTy Dst)
GREP_PATTERNS: uninitialized_copy
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: SlowDynamicAPInt methods now require LLVM_ABI
OLD_API: explicit SlowDynamicAPInt(int64_t Val); bool operator==(const SlowDynamicAPInt &O) const;
NEW_API: LLVM_ABI explicit SlowDynamicAPInt(int64_t Val); LLVM_ABI bool operator==(const SlowDynamicAPInt &O) const;
GREP_PATTERNS: SlowDynamicAPInt::, LLVM_ABI, LLVM_ABI_FRIEND
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: SlowDynamicAPInt default constructor added
OLD_API: (no default constructor)
NEW_API: LLVM_ABI SlowDynamicAPInt();
GREP_PATTERNS: SlowDynamicAPInt::SlowDynamicAPInt
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: SmallPtrSetImplBase methods now require LLVM_ABI
OLD_API: SmallPtrSetImplBase(const void **SmallStorage, unsigned SmallSize);
NEW_API: LLVM_ABI SmallPtrSetImplBase(const void **SmallStorage, unsigned SmallSize);
GREP_PATTERNS: SmallPtrSetImplBase::, LLVM_ABI
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: SmallVector mallocForGrow() and grow_pod() now require LLVM_ABI
OLD_API: void *mallocForGrow(void *FirstEl, size_t MinSize, size_t TSize, size_t &Capacity);
NEW_API: LLVM_ABI void *mallocForGrow(void *FirstEl, size_t MinSize, size_t TSize, size_t &Capacity);
GREP_PATTERNS: SmallVector::mallocForGrow, grow_pod, LLVM_ABI
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: SmallVector now has DenseMapInfo specialization
OLD_API: N/A
NEW_API: template<typename T, unsigned N> struct DenseMapInfo<llvm::SmallVector<T, N>>
GREP_PATTERNS: DenseMapInfo, SmallVector
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Statistic functions now require LLVM_ABI
OLD_API: void RegisterStatistic(); void EnableStatistics(bool DoPrintOnExit = true);
NEW_API: LLVM_ABI void RegisterStatistic(); LLVM_ABI void EnableStatistics(bool DoPrintOnExit = true);
GREP_PATTERNS: Statistic::, RegisterStatistic, EnableStatistics, AreStatisticsEnabled, PrintStatistics, PrintStatisticsJSON, GetStatistics, ResetStatistics, LLVM_ABI
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: StringExtras functions now require LLVM_ABI
OLD_API: StringRef::size_type StrInStrNoCase(StringRef s1, StringRef s2);
NEW_API: LLVM_ABI StringRef::size_type StrInStrNoCase(StringRef s1, StringRef s2);
GREP_PATTERNS: StrInStrNoCase, getToken, SplitString, printEscapedString, printHTMLEscaped, printLowerCase, convertToSnakeFromCamelCase, convertToCamelFromSnakeCase, LLVM_ABI
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: StringMapImpl methods now require LLVM_ABI
OLD_API: StringMapImpl(unsigned InitSize, unsigned ItemSize); unsigned RehashTable(unsigned BucketNo = 0);
NEW_API: LLVM_ABI StringMapImpl(unsigned InitSize, unsigned ItemSize); LLVM_ABI unsigned RehashTable(unsigned BucketNo = 0);
GREP_PATTERNS: StringMapImpl::, LLVM_ABI
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DataFlow analysis buildOperationEquivalentLatticeAnchor() return type changed
OLD_API: virtual void buildOperationEquivalentLatticeAnchor(Operation *op) { return; }
NEW_API: virtual void buildOperationEquivalentLatticeAnchor(Operation *op) {}
GREP_PATTERNS: buildOperationEquivalentLatticeAnchor, DenseAnalysis
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DataFlowFramework initializeEquivalentLatticeAnchor() return type changed
OLD_API: virtual void initializeEquivalentLatticeAnchor(Operation *top) { return; }
NEW_API: virtual void initializeEquivalentLatticeAnchor(Operation *top) {}
GREP_PATTERNS: initializeEquivalentLatticeAnchor, DataFlowFramework
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SliceAnalysis getBackwardSlice() now returns LogicalResult
OLD_API: void getBackwardSlice(Operation *op, SetVector<Operation *> *backwardSlice, const BackwardSliceOptions &options = BackwardSliceOptions());
NEW_API: LogicalResult getBackwardSlice(Operation *op, SetVector<Operation *> *backwardSlice, const BackwardSliceOptions &options = BackwardSliceOptions());
GREP_PATTERNS: getBackwardSlice, SliceAnalysis
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMCommon Pattern intrinsicRewrite() and getStridedElementPtr() signature changed
OLD_API: Value getStridedElementPtr(Location loc, MemRefType type, Value memRefDesc, ValueRange indices, ...);
NEW_API: Value getStridedElementPtr(ConversionPatternRewriter &rewriter, Location loc, MemRefType type, Value memRefDesc, ValueRange indices, ...);
GREP_PATTERNS: getStridedElementPtr, intrinsicRewrite, LLVMCommon
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMX dialect now uses interfaces instead of conversions
OLD_API: set(LLVM_TARGET_DEFINITIONS AMX.td) mlir_tablegen(AMXConversions.inc -gen-llvmir-conversions)
NEW_API: add_mlir_interface(AMXInterfaces)
GREP_PATTERNS: AMX, AMXInterfaces, AMXConversions
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMX dialect includes LLVMInterfaces
OLD_API: (no LLVMInterfaces include)
NEW_API: #include "mlir/Dialect/LLVMIR/LLVMInterfaces.h"
GREP_PATTERNS: AMXDialect.h, LLVMInterfaces
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine Passes now forward-declare memref::MemRefDialect
OLD_API: (no forward declaration)
NEW_API: namespace memref { class MemRefDialect; }
GREP_PATTERNS: Affine, MemRefDialect
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine Passes.td documentation updated
OLD_API: (old documentation)
NEW_API: to optimize those loads and stores (forwarding them or eliminating them).
GREP_PATTERNS: Affine, Passes.td
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Arith Transforms added populateExpandF8E8M0Patterns()
OLD_API: N/A
NEW_API: void populateExpandF8E8M0Patterns(RewritePatternSet &patterns);
GREP_PATTERNS: populateExpandF8E8M0Patterns, Arith
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Arith Transforms added ArithUnsignedWhenEquivalentPass
OLD_API: N/A
NEW_API: def ArithUnsignedWhenEquivalentPass : Pass<"arith-unsigned-when-equivalent">
GREP_PATTERNS: ArithUnsignedWhenEquivalentPass
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ArmSVE dialect documentation updated for unsigned matrix multiply
OLD_API: (old documentation)
NEW_API: The unsigned by