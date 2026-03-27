# LLVM Changelog Analysis
**From:** 8e7633e241e7
**To:** b851fe938f68

## Breaking Changes

- **[mlir]** AffineIfOp now requires IntegerSetAttr condition argument
  - Old: `AffineIfOp arguments (Variadic<AnyType>)`
  - New: `AffineIfOp arguments (Variadic<AnyType>, IntegerSetAttr:$condition)`
  - Grep patterns: AffineIfOp, affine.if
- **[mlir]** OpenMP dialect members_index attribute type changed
  - Old: `OptionalAttr<AnyIntElementsAttr>:$members_index`
  - New: `OptionalAttr<IndexListArrayAttr>:$members_index`
  - Grep patterns: members_index, AnyIntElementsAttr, IndexListArrayAttr
- **[mlir]** TensorOp decomposeOperation now returns FailureOr<SmallVector<Value>>
  - Old: `decomposeOperation(OpBuilder &builder)`
  - New: `FailureOr<SmallVector<Value>> decomposeOperation(OpBuilder &builder)`
  - Grep patterns: decomposeOperation, TensorOp
- **[mlir]** Block::isReachable now takes SmallPtrSet parameter
  - Old: `bool isReachable(Block *other)`
  - New: `bool isReachable(Block *other, SmallPtrSet<Block *, 16> &&except = {})`
  - Grep patterns: isReachable, Block::isReachable
- **[mlir]** DialectConversion adds replaceOpWithMultiple method
  - Old: `No replaceOpWithMultiple method in DialectConversion`
  - New: `void replaceOpWithMultiple(Operation *op, ArrayRef<ValueRange> newValues)`
  - Grep patterns: replaceOpWithMultiple, DialectConversion
- **[llvm]** APFloat API renamed hasNanOrInf to semanticsHasNaN and semanticsHasInf
  - Old: `static bool hasNanOrInf(const fltSemantics &Sem)`
  - New: `static bool semanticsHasInf(const fltSemantics &), static bool semanticsHasNaN(const fltSemantics &)`
  - Grep patterns: hasNanOrInf, semanticsHasNaN, semanticsHasInf
- **[llvm]** DepthFirstIterator iterator_category now uses type_traits
  - Old: `using iterator_category = std::forward_iterator_tag`
  - New: `using iterator_category = (conditional based on type_traits)`
  - Grep patterns: DepthFirstIterator, iterator_category
- **[llvm]** PostOrderIterator iterator_category now uses type_traits
  - Old: `using iterator_category = std::forward_iterator_tag`
  - New: `using iterator_category = (conditional based on type_traits)`
  - Grep patterns: PostOrderIterator, iterator_category
- **[llvm]** DIBuilder createClassType now takes NumExtraInhabitants parameter
  - Old: `DIType *Specification = nullptr`
  - New: `DIType *Specification = nullptr, uint32_t NumExtraInhabitants = 0`
  - Grep patterns: createClassType, NumExtraInhabitants
- **[llvm]** InstVisitor adds visitMemSetPatternInst method
  - Old: `No visitMemSetPatternInst in InstVisitor`
  - New: `RetTy visitMemSetPatternInst(MemSetPatternInst &I)`
  - Grep patterns: visitMemSetPatternInst, InstVisitor
- **[llvm]** ICmpInst isCommutative now static method taking Predicate
  - Old: `bool isCommutative() const { return isEquality(); }`
  - New: `static bool isCommutative(Predicate P), bool isCommutative() const delegates to static`
  - Grep patterns: ICmpInst::isCommutative, isEquality
- **[llvm]** FCmpInst isCommutative now static method taking Predicate
  - Old: `bool isCommutative() const with inline logic`
  - New: `static bool isCommutative(Predicate Pred), bool isCommutative() const delegates`
  - Grep patterns: FCmpInst::isCommutative, FCMP_FALSE, FCMP_TRUE
- **[llvm]** ICmpInst adds compare method for KnownBits
  - Old: `No compare method in ICmpInst`
  - New: `static std::optional<bool> compare(const KnownBits &LHS, const KnownBits &RHS, Predicate P)`
  - Grep patterns: ICmpInst::compare, KnownBits
- **[llvm]** AMDGPURawBufferLoad intrinsic template parameter removed
  - Old: `class AMDGPURawBufferLoad<LLVMType data_ty = llvm_any_ty>`
  - New: `class AMDGPURawBufferLoad`
  - Grep patterns: AMDGPURawBufferLoad, llvm_any_ty
- **[llvm]** Mangler hash suffix pattern changed from $$h to @$$h
  - Old: `Name.find("$$h") != StringRef::npos`
  - New: `Name.find("@$$h") != StringRef::npos`
  - Grep patterns: Mangler
- **[llvm]** ModuleSummaryIndex adds ContextTotalSize struct
  - Old: `No ContextTotalSize in ModuleSummaryIndex`
  - New: `struct ContextTotalSize with FirstInfo member`
  - Grep patterns: ContextTotalSize, ModuleSummaryIndex
- **[llvm]** YAMLTraits adds array support with SequenceTraits
  - Old: `No array include in YAMLTraits.h`
  - New: `#include <array>, struct SequenceTraits<std::array<...>>`
  - Grep patterns: YAMLTraits, SequenceTraits, std::array
- **[mlir]** LLVM dialect adds disjoint flag interface
  - Old: `No disjoint flag support in LLVM operations`
  - New: `LLVMDisjointFlagInterface with getIsDisjoint/setIsDisjoint methods`
  - Grep patterns: LLVMDisjointFlagInterface, isDisjoint, getIsDisjointName
- **[mlir]** LLVM integer arithmetic ops now support disjoint flag
  - Old: `No disjoint flag on integer arithmetic operations`
  - New: `LLVM_IntArithmeticOpWithDisjointFlag class with disjoint property`
  - Grep patterns: LLVM_IntArithmeticOpWithDisjointFlag, disjoint
- **[mlir]** Linalg adds populateGeneralizePatterns function
  - Old: `No populateGeneralizePatterns in Linalg transforms`
  - New: `void populateGeneralizePatterns(RewritePatternSet &patterns)`
  - Grep patterns: populateGeneralizePatterns, Linalg
- **[cmake]** macOS module linker flags changed from suppress to dynamic_lookup
  - Old: `CMAKE_MODULE_LINKER_FLAGS with -Wl,suppress`
  - New: `CMAKE_MODULE_LINKER_FLAGS with -Wl,dynamic_lookup`
  - Grep patterns: CMAKE_MODULE_LINKER_FLAGS, suppress, dynamic_lookup

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AffineIfOp now requires IntegerSetAttr condition argument
OLD_API: AffineIfOp arguments (Variadic<AnyType>)
NEW_API: AffineIfOp arguments (Variadic<AnyType>, IntegerSetAttr:$condition)
GREP_PATTERNS: AffineIfOp, affine.if
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AffineDelinearizeIndexOp assembly format changed and now has folder
OLD_API: AffineDelinearizeIndexOp without hasFolder
NEW_API: AffineDelinearizeIndexOp with hasFolder = 1
GREP_PATTERNS: AffineDelinearizeIndexOp, affine.delinearize_index
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AffineLinearizeIndexOp now has folder implementation
OLD_API: AffineLinearizeIndexOp without hasFolder
NEW_API: AffineLinearizeIndexOp with hasFolder = 1
GREP_PATTERNS: AffineLinearizeIndexOp, affine.linearize_index
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: FuncBufferizableOpInterfaceImpl now requires SmallVector include
OLD_API: FuncBufferizableOpInterfaceImpl.h without llvm/ADT/SmallVector.h
NEW_API: FuncBufferizableOpInterfaceImpl.h with #include "llvm/ADT/SmallVector.h"
GREP_PATTERNS: FuncBufferizableOpInterfaceImpl, getReturnOps
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenMP dialect members_index attribute type changed
OLD_API: OptionalAttr<AnyIntElementsAttr>:$members_index
NEW_API: OptionalAttr<IndexListArrayAttr>:$members_index
GREP_PATTERNS: members_index, AnyIntElementsAttr, IndexListArrayAttr
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TensorOp decomposeOperation now returns FailureOr<SmallVector<Value>>
OLD_API: decomposeOperation(OpBuilder &builder)
NEW_API: FailureOr<SmallVector<Value>> decomposeOperation(OpBuilder &builder)
GREP_PATTERNS: decomposeOperation, TensorOp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tosa_ElementwiseUnaryOp class added to TosaOpBase
OLD_API: No Tosa_ElementwiseUnaryOp base class
NEW_API: class Tosa_ElementwiseUnaryOp<string mnemonic, list<Trait> traits = []>
GREP_PATTERNS: Tosa_ElementwiseUnaryOp, TosaOpBase
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Block::isReachable now takes SmallPtrSet parameter
OLD_API: bool isReachable(Block *other)
NEW_API: bool isReachable(Block *other, SmallPtrSet<Block *, 16> &&except = {})
GREP_PATTERNS: isReachable, Block::isReachable
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IntegerSetAttr added to CommonAttrConstraints
OLD_API: No IntegerSetAttr constraint definition
NEW_API: IntegerSetAttr with storageType and returnType definitions
GREP_PATTERNS: IntegerSetAttr, CommonAttrConstraints
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MlirOptMainConfig adds verifyOnParsing configuration
OLD_API: MlirOptMainConfig without verifyOnParsing method
NEW_API: MlirOptMainConfig with verifyOnParsing(bool) and shouldVerifyOnParsing()
GREP_PATTERNS: MlirOptMainConfig, verifyOnParsing, disableVerifierOnParsingFlag
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DialectConversion adds replaceOpWithMultiple method
OLD_API: No replaceOpWithMultiple method in DialectConversion
NEW_API: void replaceOpWithMultiple(Operation *op, ArrayRef<ValueRange> newValues)
GREP_PATTERNS: replaceOpWithMultiple, DialectConversion
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APFloat API renamed hasNanOrInf to semanticsHasNaN and semanticsHasInf
OLD_API: static bool hasNanOrInf(const fltSemantics &Sem)
NEW_API: static bool semanticsHasInf(const fltSemantics &), static bool semanticsHasNaN(const fltSemantics &)
GREP_PATTERNS: hasNanOrInf, semanticsHasNaN, semanticsHasInf
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DepthFirstIterator iterator_category now uses type_traits
OLD_API: using iterator_category = std::forward_iterator_tag
NEW_API: using iterator_category = (conditional based on type_traits)
GREP_PATTERNS: DepthFirstIterator, iterator_category
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: PostOrderIterator iterator_category now uses type_traits
OLD_API: using iterator_category = std::forward_iterator_tag
NEW_API: using iterator_category = (conditional based on type_traits)
GREP_PATTERNS: PostOrderIterator, iterator_category
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIBuilder createClassType now takes NumExtraInhabitants parameter
OLD_API: DIType *Specification = nullptr
NEW_API: DIType *Specification = nullptr, uint32_t NumExtraInhabitants = 0
GREP_PATTERNS: createClassType, NumExtraInhabitants
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DICompositeType now includes Specification and NumExtraInhabitants
OLD_API: DICompositeType without Specification and NumExtraInhabitants
NEW_API: DICompositeType with DIType *Specification and uint32_t NumExtraInhabitants
GREP_PATTERNS: DICompositeType, getSpecification, NumExtraInhabitants
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: InstVisitor adds visitMemSetPatternInst method
OLD_API: No visitMemSetPatternInst in InstVisitor
NEW_API: RetTy visitMemSetPatternInst(MemSetPatternInst &I)
GREP_PATTERNS: visitMemSetPatternInst, InstVisitor
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ICmpInst isCommutative now static method taking Predicate
OLD_API: bool isCommutative() const { return isEquality(); }
NEW_API: static bool isCommutative(Predicate P), bool isCommutative() const delegates to static
GREP_PATTERNS: ICmpInst::isCommutative, isEquality
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: FCmpInst isCommutative now static method taking Predicate
OLD_API: bool isCommutative() const with inline logic
NEW_API: static bool isCommutative(Predicate Pred), bool isCommutative() const delegates
GREP_PATTERNS: FCmpInst::isCommutative, FCMP_FALSE, FCMP_TRUE
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ICmpInst adds compare method for KnownBits
OLD_API: No compare method in ICmpInst
NEW_API: static std::optional<bool> compare(const KnownBits &LHS, const KnownBits &RHS, Predicate P)
GREP_PATTERNS: ICmpInst::compare, KnownBits
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: MemSetPatternIntrinsic and MemSetPatternInst classes added
OLD_API: No MemSetPatternIntrinsic or MemSetPatternInst
NEW_API: class MemSetPatternIntrinsic, class MemSetPatternInst with isVolatile/setVolatile
GREP_PATTERNS: MemSetPatternIntrinsic, MemSetPatternInst, ARG_VOLATILE
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: AMDGPURawBufferLoad intrinsic template parameter removed
OLD_API: class AMDGPURawBufferLoad<LLVMType data_ty = llvm_any_ty>
NEW_API: class AMDGPURawBufferLoad
GREP_PATTERNS: AMDGPURawBufferLoad, llvm_any_ty
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Mangler hash suffix pattern changed from $$h to @$$h
OLD_API: Name.find("$$h") != StringRef::npos
NEW_API: Name.find("@$$h") != StringRef::npos
GREP_PATTERNS: Mangler, $$h, @$$h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ModuleSummaryIndex adds ContextTotalSize struct
OLD_API: No ContextTotalSize in ModuleSummaryIndex
NEW_API: struct ContextTotalSize with FirstInfo member
GREP_PATTERNS: ContextTotalSize, ModuleSummaryIndex
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: YAMLTraits adds array support with SequenceTraits
OLD_API: No array include in YAMLTraits.h
NEW_API: #include <array>, struct SequenceTraits<std::array<...>>
GREP_PATTERNS: YAMLTraits, SequenceTraits, std::array
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM dialect adds disjoint flag interface
OLD_API: No disjoint flag support in LLVM operations
NEW_API: LLVMDisjointFlagInterface with getIsDisjoint/setIsDisjoint methods
GREP_PATTERNS: LLVMDisjointFlagInterface, isDisjoint, getIsDisjointName
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM intrinsic memset now supports isVolatile parameter
OLD_API: llvm.memset without isVolatile
NEW_API: llvm.memset with optional isVolatile parameter
GREP_PATTERNS: llvm.memset, isVolatile, MemSetPatternIntrinsic
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM integer arithmetic ops now support disjoint flag
OLD_API: No disjoint flag on integer arithmetic operations
NEW_API: LLVM_IntArithmeticOpWithDisjointFlag class with disjoint property
GREP_PATTERNS: LLVM_IntArithmeticOpWithDisjointFlag, disjoint
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM TMA prefetch op adds l2CacheHint parameter
OLD_API: NVVM TMA prefetch without l2CacheHint
NEW_API: Optional<I64>:$l2CacheHint parameter added
GREP_PATTERNS: l2CacheHint, CpAsyncBulkTensorPrefetchOp, getIntrinsicID
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg adds populateGeneralizePatterns function
OLD_API: No populateGeneralizePatterns in Linalg transforms
NEW_API: void populateGeneralizePatterns(RewritePatternSet &patterns)
GREP_PATTERNS: populateGeneralizePatterns, Linalg
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg structured ops now support explicit indexing maps
OLD_API: Linalg ops without explicit indexing_maps attribute
NEW_API: DefaultValuedOptionalAttr<AffineMapArrayAttr, "{}">:$indexing_maps
GREP_PATTERNS: indexing_maps, hasUserDefinedMaps, hasDynamicIndexingMaps
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg matmul op builders now support cast attribute
OLD_API: buildMatmulOp without cast parameter
NEW_API: buildMatmulOp with optional cast attribute parameter
GREP_PATTERNS: buildMatmulOp, cast, TypeFn::cast_signed
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg LinalgStructuredOp adds multiple new interface methods
OLD_API: LinalgStructuredOp without getIteratorTypesArray, regionBuilder, etc.
NEW_API: getIteratorTypesArray(), regionBuilder(), getDefaultIndexingMaps(), isValidLhsRhsBroadcastMap(), getRegionBuilder(), getDpsInitsMutable(), getNumRegionArgs(), getLibraryCallName()
GREP_PATTERNS: getIteratorTypesArray, regionBuilder, getDefaultIndexingMaps, isValidLhsRhsBroadcastMap
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: macOS module linker flags changed from suppress to dynamic_lookup
OLD_API: CMAKE_MODULE_LINKER_FLAGS with -Wl,suppress
NEW_API: CMAKE_MODULE_LINKER_FLAGS with -Wl,dynamic_lookup
GREP_PATTERNS: CMAKE_MODULE_LINKER_FLAGS, suppress, dynamic_lookup
---