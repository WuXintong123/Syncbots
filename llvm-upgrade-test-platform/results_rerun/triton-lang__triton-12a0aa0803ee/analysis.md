# LLVM Changelog Analysis
**From:** 064f02dac0c8
**To:** 0a83e96f6616

## Breaking Changes

- **[mlir]** CopyOpInterface removed from MLIR
  - Old: `mlir::CopyOpInterface`
  - New: `(removed - use dialect-specific patterns)`
  - Grep patterns: CopyOpInterface, #include "mlir/Interfaces/CopyOpInterface.h"
- **[mlir]** CMake macro rename for dialect tablegen targets
  - Old: `add_public_tablegen_target`
  - New: `add_mlir_dialect_tablegen_target`
  - Grep patterns: add_public_tablegen_target, add_dependencies.*mlir-headers
- **[mlir]** CMake macro rename for generic tablegen targets
  - Old: `add_public_tablegen_target (for generic targets)`
  - New: `add_mlir_generic_tablegen_target`
  - Grep patterns: add_public_tablegen_target, add_dependencies.*mlir-generic-headers
- **[mlir]** XeGPU LayoutAttr renamed to DistributeLayoutAttr
  - Old: `xegpu::LayoutAttr`
  - New: `xegpu::DistributeLayoutAttr`
  - Grep patterns: LayoutAttr, LayoutTrait
- **[mlir]** XeGPU layout query methods return SmallVector instead of optional
  - Old: `getSgLayoutAsInt() -> std::optional<SmallVector<int64_t>>`
  - New: `getSgLayoutAsInt() -> SmallVector<int64_t>`
  - Grep patterns: getSgLayoutAsInt, getSgDataAsInt, getInstDataAsInt, getLaneLayoutAsInt, getLaneDataAsInt
- **[mlir]** XeGPU layout predicate methods renamed
  - Old: `isWgLayout, isSgLayout`
  - New: `isForWorkgroup, isForSubgroup`
  - Grep patterns: isWgLayout, isSgLayout
- **[mlir]** XeGPU utility function renames
  - Old: `getLayoutAttr, setLayoutAttr, setLayoutAttrs`
  - New: `getDistributeLayoutAttr, setDistributeLayoutAttr, setDistributeLayoutAttrs`
  - Grep patterns: getLayoutAttr, setLayoutAttr, setLayoutAttrs
- **[mlir]** GPU dialect GpuOpsToROCDLOps pass interface refactored
  - Old: `createLowerGpuOpsToROCDLOpsPass with indexBitwidth parameter`
  - New: `createLowerGpuOpsToROCDLOpsPass signature changed`
  - Grep patterns: createLowerGpuOpsToROCDLOpsPass, indexBitwidth, useBarePtrCallConv
- **[mlir]** Linalg pattern function renames
  - Old: `populateLinalgNamedOpConversionPatterns`
  - New: `populateSimplifyDepthwiseConvPatterns`
  - Grep patterns: populateLinalgNamedOpConversionPatterns
- **[mlir]** Math dialect expansion patterns consolidated
  - Old: `populateExpandCtlzPattern, populateExpandTanPattern, etc (individual functions)`
  - New: `math::populateExpansionPatterns with opMnemonics parameter`
  - Grep patterns: populateExpandCtlzPattern, populateExpandTanPattern, populateExpandSinhPattern, populateExpandCoshPattern, populateExpandTanhPattern, populateExpandAsinhPattern, populateExpandAcoshPattern, populateExpandAtanhPattern, populateExpandFmaFPattern, populateExpandCeilFPattern, populateExpandExp2FPattern, populateExpandPowFPattern, populateExpandFPowIPattern, populateExpandRoundFPattern, populateExpandRoundEvenPattern, populateExpandRsqrtPattern
- **[mlir]** Vector dialect alignment attribute constraint changed
  - Old: `ConfinedAttr<OptionalAttr<I64Attr>, [...]>`
  - New: `OptionalAttr<IntValidAlignment<I64Attr>>`
  - Grep patterns: ConfinedAttr.*alignment, IntValidAlignment
- **[mlir]** Vector load/store index operand name changed
  - Old: `getIndexVec()`
  - New: `getIndices()`
  - Grep patterns: getIndexVec
- **[mlir]** SPIRV memory ops alignment attribute constraint changed
  - Old: `ConfinedAttr<OptionalAttr<I32Attr>, [...]>`
  - New: `OptionalAttr<IntValidAlignment<I32Attr>>`
  - Grep patterns: ConfinedAttr.*alignment, IntValidAlignment
- **[mlir]** NVVM intrinsic ID and args API refactored
  - Old: `getIntrinsicID() returning llvm::Intrinsic::ID`
  - New: `getIntrinsicIDAndArgs() returning mlir::NVVM::IDArgPair`
  - Grep patterns: getIntrinsicID, getIntrinsicIDAndArgs, IDArgPair
- **[mlir]** NVVM PtxBuilder insertValue return type changed
  - Old: `void insertValue(Value v, PTXRegisterMod itype)`
  - New: `LogicalResult insertValue(Value v, PTXRegisterMod itype)`
  - Grep patterns: insertValue, PtxBuilder
- **[mlir]** NVVM PtxBuilder constructor signature changed
  - Old: `PtxBuilder(Operation *op, PatternRewriter &rewriter)`
  - New: `PtxBuilder(Operation *op, PatternRewriter &rewriter, bool needsManualRegisterMapping)`
  - Grep patterns: PtxBuilder::PtxBuilder, needsManualRegisterMapping
- **[mlir]** NVVM Tcgen05GroupKind renamed to CTAGroupKind
  - Old: `NVVM::Tcgen05GroupKind`
  - New: `NVVM::CTAGroupKind`
  - Grep patterns: Tcgen05GroupKind, CTAGroupKind
- **[mlir]** Ptr dialect MemorySpaceInterfaces enum types changed
  - Old: `enum class AtomicBinOp : uint64_t, enum class AtomicOrdering : uint64_t`
  - New: `enum class AtomicBinOp : uint32_t, enum class AtomicOrdering : uint32_t`
  - Grep patterns: AtomicBinOp, AtomicOrdering, MemorySpaceInterfaces
- **[mlir]** Ptr dialect attributes header reorganized
  - Old: `#include "mlir/Dialect/Ptr/IR/PtrOpsEnums.h.inc"`
  - New: `#include "mlir/Dialect/Ptr/IR/PtrEnums.h"`
  - Grep patterns: PtrOpsEnums.h.inc, PtrEnums.h
- **[mlir]** Affine dialect init function signature changed
  - Old: `bool init()`
  - New: `bool init(bool fullAffineDependences = true)`
  - Grep patterns: init.*fullAffineDependences
- **[mlir]** GPU promote shuffle patterns function signature changed
  - Old: `void populateGpuPromoteShuffleToAMDGPUPatterns(RewritePatternSet &patterns)`
  - New: `void populateGpuPromoteShuffleToAMDGPUPatterns(...) signature changed`
  - Grep patterns: populateGpuPromoteShuffleToAMDGPUPatterns
- **[mlir]** XeVM to LLVM conversion pattern signature changed
  - Old: `void populateXeVMToLLVMConversionPatterns(RewritePatternSet &patterns)`
  - New: `void populateXeVMToLLVMConversionPatterns(ConversionTarget &target, RewritePatternSet &patterns)`
  - Grep patterns: populateXeVMToLLVMConversionPatterns
- **[mlir]** OpenACC op documentation updated for bounds and regions
  - Old: `(old documentation)`
  - New: `Updated bounds and region documentation`
  - Grep patterns: bounds arguments, init region, destroy region
- **[mlir]** IR BuiltinTypes FunctionType refactored
  - Old: `FunctionType clone(...), getWithArgsAndResults, getWithoutArgsAndResults`
  - New: `Builtin_FunctionLike base class, method signatures changed`
  - Grep patterns: FunctionType, Builtin_FunctionLike, getWithArgsAndResults
- **[mlir]** IR PatternMatch replaceAllUsesWith made virtual
  - Old: `void replaceAllUsesWith(Value from, Value to)`
  - New: `virtual void replaceAllUsesWith(Value from, Value to)`
  - Grep patterns: replaceAllUsesWith
- **[mlir]** IR Operation operator<< signature changed
  - Old: `inline raw_ostream &operator<<(raw_ostream &os, ...)`
  - New: `inline raw_ostream &operator<<(raw_ostream &os, OpWithFlags opWithFlags)`
  - Grep patterns: operator<<.*OpWithFlags
- **[mlir]** IR Block end iterator usage changed
  - Old: `auto endIt = --end()`
  - New: `(use end() directly or rbegin())`
  - Grep patterns: --end()
- **[mlir]** Transforms DialectConversion type conversion callback signature changed
  - Old: `Type, SmallVectorImpl<Type> &`
  - New: `PointerUnion<Type, Value>, SmallVectorImpl<Type> &`
  - Grep patterns: wrapCallback, typeOrValue, PointerUnion.*Type.*Value
- **[mlir]** Transforms DialectConversion replaceUsesOfBlockArgument renamed
  - Old: `void replaceUsesOfBlockArgument(BlockArgument from, ValueRange to)`
  - New: `void replaceAllUsesWith(Value from, ValueRange to)`
  - Grep patterns: replaceUsesOfBlockArgument, replaceAllUsesWith
- **[llvm]** APFloat convertFromSignExtendedInteger and convertFromZeroExtendedInteger removed
  - Old: `opStatus convertFromSignExtendedInteger(...), opStatus convertFromZeroExtendedInteger(...)`
  - New: `opStatus convertFromUnsignedParts(...), opStatus handleOverflow(...)`
  - Grep patterns: convertFromSignExtendedInteger, convertFromZeroExtendedInteger, convertFromUnsignedParts
- **[llvm]** APFloat getExactInverse parameter renamed
  - Old: `bool getExactInverse(APFloat *inv)`
  - New: `bool getExactInverse(APFloat *Inv)`
  - Grep patterns: getExactInverse
- **[llvm]** BitVector find_prev_unset made const
  - Old: `int find_prev_unset(unsigned PriorTo)`
  - New: `int find_prev_unset(unsigned PriorTo) const`
  - Grep patterns: find_prev_unset
- **[llvm]** DenseMap iterator implementation refactored
  - Old: `makeIterator(BucketT *P, BucketT *E, ...), makeConstIterator(const BucketT *P, const BucketT *E, ...)`
  - New: `makeIterator(BucketT *TheBucket), makeConstIterator(const BucketT *TheBucket), makeBegin, makeEnd`
  - Grep patterns: makeIterator, makeConstIterator, makeBegin, makeEnd, DenseMapIterator
- **[llvm]** DenseMap find implementation simplified
  - Old: `iterator find(const_arg_type_t<KeyT> Val), const_iterator find(...)`
  - New: `Both delegate to find_as`
  - Grep patterns: find.*find_as
- **[llvm]** DenseMap end() implementation changed
  - Old: `inline iterator end() { return iterator::makeEnd(buckets(), *this); }`
  - New: `inline iterator end() { return iterator::makeEnd(buckets(), *this); }`
  - Grep patterns: end().*makeEnd
- **[llvm]** DenseMapInfo integer specializations consolidated
  - Old: `Separate specializations for unsigned char, unsigned short, unsigned, unsigned long, unsigned long long, short, int, long, long long`
  - New: `Single template specialization using std::numeric_limits<T>`
  - Grep patterns: DenseMapInfo<unsigned, DenseMapInfo<int, DenseMapInfo<long, getEmptyKey, getTombstoneKey
- **[llvm]** DenseMapInfo tuple helpers simplified
  - Old: `getHashValueImpl with std::false_type/std::true_type, isEqualImpl with std::false_type/std::true_type`
  - New: `getHashValueImpl and isEqualImpl without type dispatch`
  - Grep patterns: getHashValueImpl, isEqualImpl, std::false_type, std::true_type
- **[llvm]** DenseSet iterator refactored
  - Old: `Iterator and ConstIterator separate classes`
  - New: `DenseSetIterator<bool IsConst> template class`
  - Grep patterns: DenseSetIterator, Iterator, ConstIterator
- **[llvm]** DenseSet contains marked nodiscard
  - Old: `bool contains(...)`
  - New: `[[nodiscard]] bool contains(...)`
  - Grep patterns: contains.*nodiscard
- **[llvm]** Hashing get_hashable_data template simplified
  - Old: `get_hashable_data(const T &value) with multiple overloads`
  - New: `template <typename T> auto get_hashable_data(const T &value)`
  - Grep patterns: get_hashable_data
- **[llvm]** MapVector try_emplace_impl refactored
  - Old: `(old implementation)`
  - New: `std::pair<iterator, bool> try_emplace_impl(KeyArgT &&Key, Ts &&...Args)`
  - Grep patterns: try_emplace_impl, MapVector
- **[llvm]** PointerSumType NumTagBits calculation simplified
  - Old: `struct Min with specialization`
  - New: `static constexpr int NumTagBits`
  - Grep patterns: NumTagBits
- **[llvm]** PointerUnion CastInfo refactored
  - Old: `CastInfoPointerUnionImpl<PTs...>`
  - New: `CastInfo<To, From, Enable> friend struct`
  - Grep patterns: CastInfoPointerUnionImpl, CastInfo
- **[llvm]** PriorityWorklist TestAndEraseFromMap removed
  - Old: `class TestAndEraseFromMap`
  - New: `(removed - use lambda or other pattern)`
  - Grep patterns: TestAndEraseFromMap
- **[llvm]** STLExtras TypesAreDistinct simplified
  - Old: `struct TypesAreDistinct with specializations`
  - New: `struct TypesAreDistinct<T, Us...>`
  - Grep patterns: TypesAreDistinct
- **[llvm]** STLExtras fwd_or_bidi_tag simplified
  - Old: `struct fwd_or_bidi_tag_impl, struct fwd_or_bidi_tag`
  - New: `using fwd_or_bidi_tag = std::conditional_t<...>`
  - Grep patterns: fwd_or_bidi_tag, fwd_or_bidi_tag_impl
- **[llvm]** SetVector contains marked nodiscard
  - Old: `bool contains(const key_type &key)`
  - New: `[[nodiscard]] bool contains(const key_type &key)`
  - Grep patterns: contains.*nodiscard
- **[llvm]** SetVector TestAndEraseFromSet removed
  - Old: `class TestAndEraseFromSet`
  - New: `(removed - use lambda or other pattern)`
  - Grep patterns: TestAndEraseFromSet
- **[llvm]** SmallSetVector constructors simplified
  - Old: `SmallSetVector() = default, SmallSetVector(It Start, It End), SmallSetVector(llvm::from_range_t, Range &&R)`
  - New: `using SetVector<T, SmallVector<T, N>, DenseSet<T>, N>::SetVector`
  - Grep patterns: SmallSetVector
- **[llvm]** SmallSet pointer specialization spacing fixed
  - Old: `class SmallSet<PointeeType*, N>`
  - New: `class SmallSet<PointeeType *, N>`
  - Grep patterns: SmallSet.*PointeeType
- **[llvm]** StringMap iterator refactored
  - Old: `StringMapConstIterator, StringMapIterator separate classes`
  - New: `StringMapIterBase<ValueTy, bool IsConst> template class`
  - Grep patterns: StringMapIterator, StringMapConstIterator, StringMapIterBase
- **[llvm]** StringMap begin/end signature changed
  - Old: `iterator begin() { return iterator(TheTable, NumBuckets == 0); }`
  - New: `iterator begin() { return iterator(TheTable, NumBuckets != 0); }`
  - Grep patterns: begin().*NumBuckets
- **[llvm]** StringMap find uses move semantics
  - Old: `auto Iter = this->find(std::move(Val))`
  - New: `auto Iter = this->find(Val)`
  - Grep patterns: find.*std::move
- **[llvm]** StringSet contains uses Base::contains
  - Old: `bool contains(StringRef key) const { return Base::FindKey(key) != -1; }`
  - New: `bool contains(StringRef key) const { return Base::contains(key); }`
  - Grep patterns: contains.*FindKey, contains.*Base::contains
- **[llvm]** Twine class formatting improved
  - Old: `(old formatting)`
  - New: `Improved inline implementations and documentation`
  - Grep patterns: LHSKind, RHSKind
- **[llvm]** Support Debug isCurrentDebugType marked LLVM_ABI
  - Old: `bool isCurrentDebugType(const char *Type, int Level = 0)`
  - New: `LLVM_ABI bool isCurrentDebugType(const char *Type, int Level = 0), LLVM_ABI inline bool isCurrentDebugType(int Level, const char *Type)`
  - Grep patterns: isCurrentDebugType, LLVM_ABI
- **[llvm]** Support Debug setCurrentDebugType marked LLVM_ABI
  - Old: `void setCurrentDebugType(const char *Type)`
  - New: `LLVM_ABI void setCurrentDebugType(const char *Type)`
  - Grep patterns: setCurrentDebugType, LLVM_ABI
- **[llvm]** Support Debug setCurrentDebugTypes marked LLVM_ABI
  - Old: `void setCurrentDebugTypes(const char **Types, unsigned Count)`
  - New: `LLVM_ABI void setCurrentDebugTypes(const char **Types, unsigned Count)`
  - Grep patterns: setCurrentDebugTypes, LLVM_ABI
- **[llvm]** Support DebugLog LDBG_FUNC_CHOOSER macro updated
  - Old: `#define LDBG_FUNC_CHOOSER(_f1, _f2, ...) _f2`
  - New: `#define LDBG_FUNC_CHOOSER(_f1, _f2, _f3, ...) _f3`
  - Grep patterns: LDBG_FUNC_CHOOSER, LDBG_NO_ARG_EXPANDER
- **[llvm]** Support DebugLog raw_ldbg_ostream refactored
  - Old: `bool HasPendingNewline, void flushEol()`
  - New: `bool ShouldPrefixNextString, ~raw_ldbg_ostream() final, computePrefix static method`
  - Grep patterns: HasPendingNewline, ShouldPrefixNextString, flushEol, computePrefix
- **[llvm]** Support FileSystem lockFile signature changed
  - Old: `std::error_code lockFile(int FD)`
  - New: `std::error_code lockFile(int FD, LockKind Kind = LockKind::Exclusive), enum class LockKind`
  - Grep patterns: lockFile, LockKind

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: CopyOpInterface removed from MLIR
OLD_API: mlir::CopyOpInterface
NEW_API: (removed - use dialect-specific patterns)
GREP_PATTERNS: CopyOpInterface, #include "mlir/Interfaces/CopyOpInterface.h"
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: CMake macro rename for dialect tablegen targets
OLD_API: add_public_tablegen_target
NEW_API: add_mlir_dialect_tablegen_target
GREP_PATTERNS: add_public_tablegen_target, add_dependencies.*mlir-headers
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: CMake macro rename for generic tablegen targets
OLD_API: add_public_tablegen_target (for generic targets)
NEW_API: add_mlir_generic_tablegen_target
GREP_PATTERNS: add_public_tablegen_target, add_dependencies.*mlir-generic-headers
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU LayoutAttr renamed to DistributeLayoutAttr
OLD_API: xegpu::LayoutAttr
NEW_API: xegpu::DistributeLayoutAttr
GREP_PATTERNS: LayoutAttr, LayoutTrait
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU layout query methods return SmallVector instead of optional
OLD_API: getSgLayoutAsInt() -> std::optional<SmallVector<int64_t>>
NEW_API: getSgLayoutAsInt() -> SmallVector<int64_t>
GREP_PATTERNS: getSgLayoutAsInt, getSgDataAsInt, getInstDataAsInt, getLaneLayoutAsInt, getLaneDataAsInt
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU layout predicate methods renamed
OLD_API: isWgLayout, isSgLayout
NEW_API: isForWorkgroup, isForSubgroup
GREP_PATTERNS: isWgLayout, isSgLayout
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU utility function renames
OLD_API: getLayoutAttr, setLayoutAttr, setLayoutAttrs
NEW_API: getDistributeLayoutAttr, setDistributeLayoutAttr, setDistributeLayoutAttrs
GREP_PATTERNS: getLayoutAttr, setLayoutAttr, setLayoutAttrs
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPU dialect GpuOpsToROCDLOps pass interface refactored
OLD_API: createLowerGpuOpsToROCDLOpsPass with indexBitwidth parameter
NEW_API: createLowerGpuOpsToROCDLOpsPass signature changed
GREP_PATTERNS: createLowerGpuOpsToROCDLOpsPass, indexBitwidth, useBarePtrCallConv
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg pattern function renames
OLD_API: populateLinalgNamedOpConversionPatterns
NEW_API: populateSimplifyDepthwiseConvPatterns
GREP_PATTERNS: populateLinalgNamedOpConversionPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Math dialect expansion patterns consolidated
OLD_API: populateExpandCtlzPattern, populateExpandTanPattern, etc (individual functions)
NEW_API: math::populateExpansionPatterns with opMnemonics parameter
GREP_PATTERNS: populateExpandCtlzPattern, populateExpandTanPattern, populateExpandSinhPattern, populateExpandCoshPattern, populateExpandTanhPattern, populateExpandAsinhPattern, populateExpandAcoshPattern, populateExpandAtanhPattern, populateExpandFmaFPattern, populateExpandCeilFPattern, populateExpandExp2FPattern, populateExpandPowFPattern, populateExpandFPowIPattern, populateExpandRoundFPattern, populateExpandRoundEvenPattern, populateExpandRsqrtPattern
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector dialect alignment attribute constraint changed
OLD_API: ConfinedAttr<OptionalAttr<I64Attr>, [...]>
NEW_API: OptionalAttr<IntValidAlignment<I64Attr>>
GREP_PATTERNS: ConfinedAttr.*alignment, IntValidAlignment
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector load/store index operand name changed
OLD_API: getIndexVec()
NEW_API: getIndices()
GREP_PATTERNS: getIndexVec
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV memory ops alignment attribute constraint changed
OLD_API: ConfinedAttr<OptionalAttr<I32Attr>, [...]>
NEW_API: OptionalAttr<IntValidAlignment<I32Attr>>
GREP_PATTERNS: ConfinedAttr.*alignment, IntValidAlignment
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM intrinsic ID and args API refactored
OLD_API: getIntrinsicID() returning llvm::Intrinsic::ID
NEW_API: getIntrinsicIDAndArgs() returning mlir::NVVM::IDArgPair
GREP_PATTERNS: getIntrinsicID, getIntrinsicIDAndArgs, IDArgPair
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM PtxBuilder insertValue return type changed
OLD_API: void insertValue(Value v, PTXRegisterMod itype)
NEW_API: LogicalResult insertValue(Value v, PTXRegisterMod itype)
GREP_PATTERNS: insertValue, PtxBuilder
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM PtxBuilder constructor signature changed
OLD_API: PtxBuilder(Operation *op, PatternRewriter &rewriter)
NEW_API: PtxBuilder(Operation *op, PatternRewriter &rewriter, bool needsManualRegisterMapping)
GREP_PATTERNS: PtxBuilder::PtxBuilder, needsManualRegisterMapping
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM Tcgen05GroupKind renamed to CTAGroupKind
OLD_API: NVVM::Tcgen05GroupKind
NEW_API: NVVM::CTAGroupKind
GREP_PATTERNS: Tcgen05GroupKind, CTAGroupKind
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM dialect data layout query API added
OLD_API: (no query method)
NEW_API: FailureOr<Attribute> query(DataLayoutEntryKey key)
GREP_PATTERNS: DataLayoutEntryKey, query
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM dialect target features attribute added
OLD_API: (no features attribute)
NEW_API: OptionalParameter<"TargetFeaturesAttr">:$features
GREP_PATTERNS: TargetFeaturesAttr, llvm.target
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM types isLoadableType and isTypeCompatibleWithAtomicOp functions added
OLD_API: (no such functions)
NEW_API: bool isLoadableType(Type type), bool isTypeCompatibleWithAtomicOp(Type type, const DataLayout &dataLayout)
GREP_PATTERNS: isLoadableType, isTypeCompatibleWithAtomicOp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Ptr dialect MemorySpaceInterfaces enum types changed
OLD_API: enum class AtomicBinOp : uint64_t, enum class AtomicOrdering : uint64_t
NEW_API: enum class AtomicBinOp : uint32_t, enum class AtomicOrdering : uint32_t
GREP_PATTERNS: AtomicBinOp, AtomicOrdering, MemorySpaceInterfaces
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Ptr dialect attributes header reorganized
OLD_API: #include "mlir/Dialect/Ptr/IR/PtrOpsEnums.h.inc"
NEW_API: #include "mlir/Dialect/Ptr/IR/PtrEnums.h"
GREP_PATTERNS: PtrOpsEnums.h.inc, PtrEnums.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Ptr dialect ops added alignment and syncscope attributes
OLD_API: (no alignment/syncscope)
NEW_API: OptionalAttr<StrAttr>:$syncscope, OptionalProp<I64Prop> for alignment
GREP_PATTERNS: syncscope, AlignmentProp, Ptr_ShapedValueType
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tensor dialect extract slice info helper functions added
OLD_API: (no such functions)
NEW_API: getCollapsedExtractSliceInfo, getExpandedExtractSliceInfo
GREP_PATTERNS: getCollapsedExtractSliceInfo, getExpandedExtractSliceInfo
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SCF dialect isPerfectlyNestedForLoops function added
OLD_API: (no such function)
NEW_API: bool isPerfectlyNestedForLoops(MutableArrayRef<LoopLikeOpInterface> loops)
GREP_PATTERNS: isPerfectlyNestedForLoops
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine dialect init function signature changed
OLD_API: bool init()
NEW_API: bool init(bool fullAffineDependences = true)
GREP_PATTERNS: init.*fullAffineDependences
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg extract slice sinking patterns added
OLD_API: (no such function)
NEW_API: void populateExtractSliceSinkingPatterns(RewritePatternSet &patterns)
GREP_PATTERNS: populateExtractSliceSinkingPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPU dialect broadcast type and lane attribute added
OLD_API: (no BroadcastType enum)
NEW_API: gpu::BroadcastType enum, Optional<I32>:$lane attribute
GREP_PATTERNS: BroadcastType, gpu::YieldOp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPU transform ops chipset attribute added
OLD_API: (no chipset attribute)
NEW_API: OptionalAttr<StrAttr>:$chipset
GREP_PATTERNS: chipset, GPUTransformOps
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPU promote shuffle patterns function signature changed
OLD_API: void populateGpuPromoteShuffleToAMDGPUPatterns(RewritePatternSet &patterns)
NEW_API: void populateGpuPromoteShuffleToAMDGPUPatterns(...) signature changed
GREP_PATTERNS: populateGpuPromoteShuffleToAMDGPUPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: EmitC fundamental type check function added
OLD_API: (no such function)
NEW_API: bool isFundamentalType(mlir::Type type)
GREP_PATTERNS: isFundamentalType
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: EmitC op body creation methods added
OLD_API: (no such methods)
NEW_API: bool hasSideEffects(), Block &createBody()
GREP_PATTERNS: hasSideEffects, createBody
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeVM to LLVM conversion pattern signature changed
OLD_API: void populateXeVMToLLVMConversionPatterns(RewritePatternSet &patterns)
NEW_API: void populateXeVMToLLVMConversionPatterns(ConversionTarget &target, RewritePatternSet &patterns)
GREP_PATTERNS: populateXeVMToLLVMConversionPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU to XeVM conversion pass added
OLD_API: (no such pass)
NEW_API: ConvertXeGPUToXeVMPass, populateXeGPUToXeVMConversionPatterns
GREP_PATTERNS: ConvertXeGPUToXeVMPass, XeGPUToXeVM
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Ptr to LLVM conversion header added
OLD_API: (no such header)
NEW_API: mlir/Conversion/PtrToLLVM/PtrToLLVM.h
GREP_PATTERNS: PtrToLLVM, populatePtrToLLVMConversionPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV graph ops added for ARM
OLD_API: (no graph ops)
NEW_API: spirv.ARM.GraphOp, spirv.ARM.GraphEntryPoint, SPIRV_GraphARMOp
GREP_PATTERNS: GraphOp, GraphEntryPoint, SPIRV_GraphARMOp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV ARM vendor ops base class added
OLD_API: (no ARM vendor ops)
NEW_API: SPIRV_ArmVendorOp base class
GREP_PATTERNS: SPIRV_ArmVendorOp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU permlane swap op added
OLD_API: (no permlane_swap op)
NEW_API: amdgpu.permlane_swap op with row_length, fetch_inactive, bound_ctrl
GREP_PATTERNS: permlane_swap, AMDGPU_PermlaneSwapOp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC reduction op interface methods added
OLD_API: (no addReduction methods)
NEW_API: void addReduction(MLIRContext *, mlir::acc::ReductionOp op, ...)
GREP_PATTERNS: addReduction
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC op documentation updated for bounds and regions
OLD_API: (old documentation)
NEW_API: Updated bounds and region documentation
GREP_PATTERNS: bounds arguments, init region, destroy region
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Transform dialect pass includes XeGPUToXeVM
OLD_API: (no XeGPUToXeVM in Passes.h)
NEW_API: #include "mlir/Conversion/XeGPUToXeVM/XeGPUToXeVM.h"
GREP_PATTERNS: XeGPUToXeVM, Conversion/Passes.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR builder GraphType support added
OLD_API: (no getGraphType)
NEW_API: GraphType getGraphType(TypeRange inputs, TypeRange results)
GREP_PATTERNS: getGraphType, GraphType
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR CommonTypeConstraints GraphType added
OLD_API: (no GraphType constraint)
NEW_API: def GraphType : Type<CPred<"::llvm::isa<::mlir::GraphType>($_self)">>
GREP_PATTERNS: GraphType, CommonTypeConstraints
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR BuiltinTypes FunctionType refactored
OLD_API: FunctionType clone(...), getWithArgsAndResults, getWithoutArgsAndResults
NEW_API: Builtin_FunctionLike base class, method signatures changed
GREP_PATTERNS: FunctionType, Builtin_FunctionLike, getWithArgsAndResults
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR AllTypeIDsMatch constraint added
OLD_API: (no AllTypeIDsMatch)
NEW_API: class AllTypeIDsMatch<list<string> names>
GREP_PATTERNS: AllTypeIDsMatch
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR PatternMatch replaceAllUsesWith made virtual
OLD_API: void replaceAllUsesWith(Value from, Value to)
NEW_API: virtual void replaceAllUsesWith(Value from, Value to)
GREP_PATTERNS: replaceAllUsesWith
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR Remarks infrastructure added
OLD_API: (no remarks support)
NEW_API: mlir/IR/Remarks.h with RemarkEngine, OptRemarkAnalysis, etc
GREP_PATTERNS: Remarks.h, RemarkEngine, OptRemarkAnalysis, emitOptimizationRemark
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR MLIRContext setRemarkEngine method added
OLD_API: (no setRemarkEngine)
NEW_API: void setRemarkEngine(std::unique_ptr<remark::detail::RemarkEngine> engine)
GREP_PATTERNS: setRemarkEngine, RemarkEngine
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR Operation operator<< signature changed
OLD_API: inline raw_ostream &operator<<(raw_ostream &os, ...)
NEW_API: inline raw_ostream &operator<<(raw_ostream &os, OpWithFlags opWithFlags)
GREP_PATTERNS: operator<<.*OpWithFlags
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR Block end iterator usage changed
OLD_API: auto endIt = --end()
NEW_API: (use end() directly or rbegin())
GREP_PATTERNS: --end()
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Transforms DialectConversion convertType overloads added
OLD_API: (no convertType for Value)
NEW_API: LogicalResult convertType(Value v, SmallVectorImpl<Type> &results), Type convertType(Value v)
GREP_PATTERNS: convertType.*Value, convertSignatureArg, convertSignatureArgs
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Transforms DialectConversion isLegal overloads added
OLD_API: isLegal(RangeT &&range)
NEW_API: bool isLegal(Value value), bool isLegal(TypeRange range), bool isLegal(ValueRange range)
GREP_PATTERNS: isLegal.*Value, isLegal.*ValueRange
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Transforms DialectConversion type conversion callback signature changed
OLD_API: Type, SmallVectorImpl<Type> &
NEW_API: PointerUnion<Type, Value>, SmallVectorImpl<Type> &
GREP_PATTERNS: wrapCallback, typeOrValue, PointerUnion.*Type.*Value
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Transforms DialectConversion replaceUsesOfBlockArgument renamed
OLD_API: void replaceUsesOfBlockArgument(BlockArgument from, ValueRange to)
NEW_API: void replaceAllUsesWith(Value from, ValueRange to)
GREP_PATTERNS: replaceUsesOfBlockArgument, replaceAllUsesWith
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Transforms DialectConversion hasContextAwareTypeConversions flag added
OLD_API: (no such flag)
NEW_API: bool hasContextAwareTypeConversions
GREP_PATTERNS: hasContextAwareTypeConversions
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APFloat convertFromSignExtendedInteger and convertFromZeroExtendedInteger removed
OLD_API: opStatus convertFromSignExtendedInteger(...), opStatus convertFromZeroExtendedInteger(...)
NEW_API: opStatus convertFromUnsignedParts(...), opStatus handleOverflow(...)
GREP_PATTERNS: convertFromSignExtendedInteger, convertFromZeroExtendedInteger, convertFromUnsignedParts
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APFloat getExactInverse parameter renamed
OLD_API: bool getExactInverse(APFloat *inv)
NEW_API: bool getExactInverse(APFloat *Inv)
GREP_PATTERNS: getExactInverse
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: BitVector find_prev_unset made const
OLD_API: int find_prev_unset(unsigned PriorTo)
NEW_API: int find_prev_unset(unsigned PriorTo) const
GREP_PATTERNS: find_prev_unset
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DenseMap iterator implementation refactored
OLD_API: makeIterator(BucketT *P, BucketT *E, ...), makeConstIterator(const BucketT *P, const BucketT *E, ...)
NEW_API: makeIterator(BucketT *TheBucket), makeConstIterator(const BucketT *TheBucket), makeBegin, makeEnd
GREP_PATTERNS: makeIterator, makeConstIterator, makeBegin, makeEnd, DenseMapIterator
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DenseMap find implementation simplified
OLD_API: iterator find(const_arg_type_t<KeyT> Val), const_iterator find(...)
NEW_API: Both delegate to find_as
GREP_PATTERNS: find.*find_as
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DenseMap end() implementation changed
OLD_API: inline iterator end() { return iterator::makeEnd(buckets(), *this); }
NEW_API: inline iterator end() { return iterator::makeEnd(buckets(), *this); }
GREP_PATTERNS: end().*makeEnd
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DenseMap buckets() method added
OLD_API: (no buckets() method)
NEW_API: iterator_range<const BucketT *> buckets() const
GREP_PATTERNS: buckets()
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DenseMap lookupOrInsertIntoBucket method added
OLD_API: (no such method)
NEW_API: std::pair<BucketT *, bool> lookupOrInsertIntoBucket(KeyArgT &&Key, ...)
GREP_PATTERNS: lookupOrInsertIntoBucket
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DenseMapInfo integer specializations consolidated
OLD_API: Separate specializations for unsigned char, unsigned short, unsigned, unsigned long, unsigned long long, short, int, long, long long
NEW_API: Single template specialization using std::numeric_limits<T>
GREP_PATTERNS: DenseMapInfo<unsigned, DenseMapInfo<int, DenseMapInfo<long, getEmptyKey, getTombstoneKey
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DenseMapInfo tuple helpers simplified
OLD_API: getHashValueImpl with std::false_type/std::true_type, isEqualImpl with std::false_type/std::true_type
NEW_API: getHashValueImpl and isEqualImpl without type dispatch
GREP_PATTERNS: getHashValueImpl, isEqualImpl, std::false_type, std::true_type
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DenseSet iterator refactored
OLD_API: Iterator and ConstIterator separate classes
NEW_API: DenseSetIterator<bool IsConst> template class
GREP_PATTERNS: DenseSetIterator, Iterator, ConstIterator
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DenseSet contains marked nodiscard
OLD_API: bool contains(...)
NEW_API: [[nodiscard]] bool contains(...)
GREP_PATTERNS: contains.*nodiscard
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Hashing get_hashable_data template simplified
OLD_API: get_hashable_data(const T &value) with multiple overloads
NEW_API: template <typename T> auto get_hashable_data(const T &value)
GREP_PATTERNS: get_hashable_data
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: MapVector try_emplace_impl refactored
OLD_API: (old implementation)
NEW_API: std::pair<iterator, bool> try_emplace_impl(KeyArgT &&Key, Ts &&...Args)
GREP_PATTERNS: try_emplace_impl, MapVector
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: PointerSumType NumTagBits calculation simplified
OLD_API: struct Min with specialization
NEW_API: static constexpr int NumTagBits
GREP_PATTERNS: NumTagBits, Min<
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: PointerUnion CastInfo refactored
OLD_API: CastInfoPointerUnionImpl<PTs...>
NEW_API: CastInfo<To, From, Enable> friend struct
GREP_PATTERNS: CastInfoPointerUnionImpl, CastInfo
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: PriorityWorklist TestAndEraseFromMap removed
OLD_API: class TestAndEraseFromMap
NEW_API: (removed - use lambda or other pattern)
GREP_PATTERNS: TestAndEraseFromMap
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: STLExtras TypesAreDistinct simplified
OLD_API: struct TypesAreDistinct with specializations
NEW_API: struct TypesAreDistinct<T, Us...>
GREP_PATTERNS: TypesAreDistinct
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: STLExtras fwd_or_bidi_tag simplified
OLD_API: struct fwd_or_bidi_tag_impl, struct fwd_or_bidi_tag
NEW_API: using fwd_or_bidi_tag = std::conditional_t<...>
GREP_PATTERNS: fwd_or_bidi_tag, fwd_or_bidi_tag_impl
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: SetVector contains marked nodiscard
OLD_API: bool contains(const key_type &key)
NEW_API: [[nodiscard]] bool contains(const key_type &key)
GREP_PATTERNS: contains.*nodiscard
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: SetVector TestAndEraseFromSet removed
OLD_API: class TestAndEraseFromSet
NEW_API: (removed - use lambda or other pattern)
GREP_PATTERNS: TestAndEraseFromSet
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: SmallSetVector constructors simplified
OLD_API: SmallSetVector() = default, SmallSetVector(It Start, It End), SmallSetVector(llvm::from_range_t, Range &&R)
NEW_API: using SetVector<T, SmallVector<T, N>, DenseSet<T>, N>::SetVector
GREP_PATTERNS: SmallSetVector
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: SmallSet pointer specialization spacing fixed
OLD_API: class SmallSet<PointeeType*, N>
NEW_API: class SmallSet<PointeeType *, N>
GREP_PATTERNS: SmallSet.*PointeeType
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: StringMap iterator refactored
OLD_API: StringMapConstIterator, StringMapIterator separate classes
NEW_API: StringMapIterBase<ValueTy, bool IsConst> template class
GREP_PATTERNS: StringMapIterator, StringMapConstIterator, StringMapIterBase
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: StringMap begin/end signature changed
OLD_API: iterator begin() { return iterator(TheTable, NumBuckets == 0); }
NEW_API: iterator begin() { return iterator(TheTable, NumBuckets != 0); }
GREP_PATTERNS: begin().*NumBuckets
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: StringMap find uses move semantics
OLD_API: auto Iter = this->find(std::move(Val))
NEW_API: auto Iter = this->find(Val)
GREP_PATTERNS: find.*std::move
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: StringSet contains uses Base::contains
OLD_API: bool contains(StringRef key) const { return Base::FindKey(key) != -1; }
NEW_API: bool contains(StringRef key) const { return Base::contains(key); }
GREP_PATTERNS: contains.*FindKey, contains.*Base::contains
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Twine class formatting improved
OLD_API: (old formatting)
NEW_API: Improved inline implementations and documentation
GREP_PATTERNS: Twine, LHSKind, RHSKind
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Support Debug isCurrentDebugType marked LLVM_ABI
OLD_API: bool isCurrentDebugType(const char *Type, int Level = 0)
NEW_API: LLVM_ABI bool isCurrentDebugType(const char *Type, int Level = 0), LLVM_ABI inline bool isCurrentDebugType(int Level, const char *Type)
GREP_PATTERNS: isCurrentDebugType, LLVM_ABI
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Support Debug setCurrentDebugType marked LLVM_ABI
OLD_API: void setCurrentDebugType(const char *Type)
NEW_API: LLVM_ABI void setCurrentDebugType(const char *Type)
GREP_PATTERNS: setCurrentDebugType, LLVM_ABI
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Support Debug setCurrentDebugTypes marked LLVM_ABI
OLD_API: void setCurrentDebugTypes(const char **Types, unsigned Count)
NEW_API: LLVM_ABI void setCurrentDebugTypes(const char **Types, unsigned Count)
GREP_PATTERNS: setCurrentDebugTypes, LLVM_ABI
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Support DebugLog LDBG_FUNC_CHOOSER macro updated
OLD_API: #define LDBG_FUNC_CHOOSER(_f1, _f2, ...) _f2
NEW_API: #define LDBG_FUNC_CHOOSER(_f1, _f2, _f3, ...) _f3
GREP_PATTERNS: LDBG_FUNC_CHOOSER, LDBG_NO_ARG_EXPANDER
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Support DebugLog raw_ldbg_ostream refactored
OLD_API: bool HasPendingNewline, void flushEol()
NEW_API: bool ShouldPrefixNextString, ~raw_ldbg_ostream() final, computePrefix static method
GREP_PATTERNS: HasPendingNewline, ShouldPrefixNextString, flushEol, computePrefix
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Support FileSystem lockFile signature changed
OLD_API: std::error_code lockFile(int FD)
NEW_API: std::error_code lockFile(int FD, LockKind Kind = LockKind::Exclusive), enum class LockKind
GREP_PATTERNS: lockFile, LockKind
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Support HashingOutputBackend header added
OLD_API: (no such header)
NEW_API: llvm/Support/HashingOutputBackend.h with HashingStream, HashingOutputBackend, HashingOutputFile
GREP_PATTERNS: HashingOutputBackend, HashingStream, HashingOutputFile
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Support VirtualOutputBackend header added
OLD_API: (no such header)
NEW_API: llvm/Support/VirtualOutputBackend.h with OutputBackend, OutputFile
GREP_PATTERNS: VirtualOutputBackend, OutputBackend, OutputFile
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Support VirtualOutputFile header added
OLD_API: (no such header)
NEW_API: llvm/Support/VirtualOutputFile.h with OutputFileImpl, OutputFile, NullOutputFileImpl
GREP_PATTERNS: VirtualOutputFile, OutputFileImpl, OutputFile
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: