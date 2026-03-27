# LLVM Changelog Analysis
**From:** bb1f220d534b
**To:** 3ca2a5fc0b84

## Breaking Changes

- **[llvm]** OwningArrayRef class removed from ArrayRef.h
  - Old: `llvm::OwningArrayRef<T>`
  - New: `Use std::vector or llvm::SmallVector instead`
  - Grep patterns: OwningArrayRef
- **[llvm]** APFloat fltSemantics struct moved and refactored
  - Old: `APFloatBase::fltSemantics (implicit)`
  - New: `llvm::fltSemantics (explicit struct with fields)`
  - Grep patterns: fltSemantics, fltNonfiniteBehavior, fltNanEncoding
- **[llvm]** Constant::getSigned ImplicitTrunc default changed
  - Old: `Constant::getSigned(..., bool ImplicitTrunc = true)`
  - New: `Constant::getSigned(..., bool ImplicitTrunc = false)`
  - Grep patterns: getSigned, ImplicitTrunc
- **[llvm]** User::operator delete signature changed for allocation markers
  - Old: `User::operator delete(void *Ptr)`
  - New: `User::operator delete(void *Ptr, AllocMarker)`
  - Grep patterns: operator delete, AllocMarker, HungOffOperandsAllocMarker, IntrusiveOperandsAllocMarker
- **[llvm]** OptBisect refactored to use IntegerInclusiveInterval
  - Old: `OptBisect with BisectLimit int and Disabled constant`
  - New: `OptBisect with BisectIntervals and IntegerInclusiveIntervalUtils`
  - Grep patterns: BisectLimit, setLimit, IntegerInclusiveInterval, BisectIntervals
- **[llvm]** DebugCounter refactored to use IntegerInclusiveInterval
  - Old: `DebugCounter::Chunk struct`
  - New: `IntegerInclusiveInterval class`
  - Grep patterns: DebugCounter, IntegerInclusiveInterval, parseChunks
- **[llvm]** GenericDomTree refactored to use pool allocator instead of SmallVector
  - Old: `DomTreeNodeBase with SmallVector<DomTreeNodeBase *, 4> Children`
  - New: `DomTreeNodeBase with FirstChild pointer and linked-list iteration`
  - Grep patterns: DomTreeNodeBase, FirstChild, addChild, removeChild, DomTreeNodeStorageTy
- **[llvm]** PatternMatch match_fn return type simplified
  - Old: `template struct MatchFunctor with explicit type`
  - New: `auto match_fn returning lambda`
  - Grep patterns: match_fn, MatchFunctor
- **[llvm]** Registry class now template on constructor parameter types
  - Old: `template<typename T> class Registry`
  - New: `template<typename T, typename... CtorParamTypes> class Registry`
  - Grep patterns: Registry, SimpleRegistryEntry, CtorParamTypes, instantiate
- **[llvm]** CommandLine OptionsMap changed from StringMap to DenseMap
  - Old: `StringMap<Option *> OptionsMap`
  - New: `DenseMap<StringRef, Option *> OptionsMap`
  - Grep patterns: OptionsMap, CommandLine, StringMap
- **[llvm]** Thread::id type changed to unsigned long long
  - Old: `Thread::id (platform-dependent type)`
  - New: `using id = unsigned long long`
  - Grep patterns: thread::id, joinable, get_id
- **[llvm]** Type::isTokenLikeTy marked with LLVM_ABI
  - Old: `bool isTokenLikeTy() const`
  - New: `LLVM_ABI bool isTokenLikeTy() const`
  - Grep patterns: isTokenLikeTy
- **[llvm]** Value.h now includes Type.h directly
  - Old: `Forward declaration of Type`
  - New: `#include "llvm/IR/Type.h"`
  - Grep patterns: Value.h, Type.h, forward declaration
- **[llvm]** JSON.h dump method changed from inline to declaration
  - Old: `LLVM_DUMP_METHOD void dump() const { ... }`
  - New: `LLVM_DUMP_METHOD void dump() const;`
  - Grep patterns: JSON.h
- **[llvm]** IntrinsicsAArch64.td SME_FP8 class renamed
  - Old: `class SME_FP8_ZA_SINGLE_VGx1_Intrinsic`
  - New: `class SME_FP8_ZA_VGx1_Intrinsic`
  - Grep patterns: SME_FP8_ZA_VGx1_Intrinsic, SME_FP8_ZA_SINGLE_VGx1_Intrinsic
- **[llvm]** IntrinsicsAMDGPU.td WMMA class renamed
  - Old: `class AMDGPUWmmaIntrinsicModsAB`
  - New: `class AMDGPUWmmaIntrinsicModsABClamp`
  - Grep patterns: AMDGPUWmmaIntrinsicModsABClamp, AMDGPUWmmaIntrinsicModsAB
- **[llvm]** IntrinsicsNVVM.td TCGEN05 class signature changed
  - Old: `class NVVM_TCGEN05_LDST_ACCESS_SIZE<string Shape, int Num>`
  - New: `class NVVM_TCGEN05_LDST_ACCESS_SIZE<string Shape, int Num, string ElemType = "i32">`
  - Grep patterns: NVVM_TCGEN05_LDST_ACCESS_SIZE, ElemType
- **[mlir]** SparseAnalysis getSuccessorInputs signature changed
  - Old: `setAllToEntryStates(argLattices, firstIndex)`
  - New: `setAllToEntryStates(successorInputs, argLattices, firstIndex)`
  - Grep patterns: setAllToEntryStates, successorInputs, SparseAnalysis
- **[mlir]** Affine dialect passes moved to Transforms subdirectory
  - Old: `mlir/Dialect/Affine/Passes.h.inc`
  - New: `mlir/Dialect/Affine/Transforms/Passes.h.inc`
  - Grep patterns: Affine/Passes.h.inc, Affine/Transforms/Passes.h.inc
- **[mlir]** Dialect pass CMakeLists now generate CAPI headers
  - Old: `Only -gen-pass-decls`
  - New: `-gen-pass-decls, -gen-pass-capi-header, -gen-pass-capi-impl`
  - Grep patterns: gen-pass-capi-header, gen-pass-capi-impl, Passes.capi.h.inc, Passes.capi.cpp.inc
- **[mlir]** ROCDL WMMA class renamed
  - Old: `class ROCDL_WMMA_ModsAB_IntrOp`
  - New: `class ROCDL_WMMA_ModsABClamp_IntrOp`
  - Grep patterns: ROCDL_WMMA_ModsABClamp_IntrOp, ROCDL_WMMA_ModsAB_IntrOp
- **[mlir]** Linalg pack/unpack ops return type changed to Optional
  - Old: `No result in operation definition`
  - New: `let results = (outs Optional<AnyRankedTensor>:$result)`
  - Grep patterns: Optional<AnyRankedTensor>, LinalgRelayoutOps
- **[mlir]** Linalg pack/unpack getSourceType/getDestType return ShapedType
  - Old: `RankedTensorType getSourceType/getDestType`
  - New: `ShapedType getSourceType/getDestType`
  - Grep patterns: getSourceType, getDestType, ShapedType, LinalgRelayoutOps
- **[mlir]** Linalg convolution pattern changed to use LinalgOp interface
  - Old: `OpRewritePattern<Conv2DOp>, OpRewritePattern<DepthwiseConv2DNhwcHwcOp>`
  - New: `OpInterfaceRewritePattern<LinalgOp>`
  - Grep patterns: OpInterfaceRewritePattern, LinalgOp, Conv2DOp, DepthwiseConv2DNhwcHwcOp
- **[mlir]** Linalg isaConvolutionOpOfType signature changed
  - Old: `bool isaConvolutionOpOfType(LinalgOp op, SmallVector<int64_t> *dilations, SmallVector<int64_t> *strides)`
  - New: `struct DilationsAndStrides { SmallVector<int64_t> dilations; SmallVector<int64_t> strides; }; bool isaConvolutionOpOfType(LinalgOp op)`
  - Grep patterns: isaConvolutionOpOfType, DilationsAndStrides
- **[mlir]** Math clampf operation semantics fixed
  - Old: `clampf(value, min, max) = maxf(minf(value, min), max)`
  - New: `clampf(value, min, max) = maxf(minf(value, max), min)`
  - Grep patterns: clampf, MathOps.td
- **[mlir]** OpenACC support header reorganized
  - Old: `Direct includes of OpenACCSupport.h with inline declarations`
  - New: `OpenACCSupport.h includes OpenACCUtils.h`
  - Grep patterns: OpenACCSupport.h, OpenACCUtils.h, isDeviceValue, isValidValueUse
- **[mlir]** SCF getEntrySuccessorOperands removed from .td
  - Old: `OperandRange getEntrySuccessorOperands(RegionBranchPoint successor)`
  - New: `Method removed from .td definition`
  - Grep patterns: getEntrySuccessorOperands, SCFOps.td
- **[mlir]** SPIRV documentation formatting updated
  - Old: `<id> in documentation`
  - New: ``<id>` in documentation`
  - Grep patterns: SPIRVGraphOps.td, SPIRVMemoryOps.td, SPIRVStructureOps.td
- **[mlir]** Tosa TargetEnv EIGHTK level definition updated
  - Old: `static constexpr TosaLevel TOSA_LEVEL_EIGHTK = {6, 8192, 8192, 256, 31, 6, 64}`
  - New: `static constexpr TosaLevel TOSA_LEVEL_EIGHTK = {6, 8192, 8192, 256, ...}`
  - Grep patterns: TOSA_LEVEL_EIGHTK, TargetEnv.h
- **[mlir]** Tosa Extension enum getAllValues size increased
  - Old: `static llvm::SmallVector<Extension, 13> getAllValues()`
  - New: `static llvm::SmallVector<Extension, 14> getAllValues()`
  - Grep patterns: getAllValues, Extension, TosaOpBase.td
- **[mlir]** Tosa TosaShapeOperator trait simplified
  - Old: `class TosaShapeOperator with verifyTrait implementation`
  - New: `class TosaShapeOperator : public TraitBase<ConcreteType, TosaShapeOperator> {}`
  - Grep patterns: TosaShapeOperator, verifyTosaShapeOperator, TosaOps.h
- **[mlir]** Tosa passes renamed from TosaOpt to Tosa
  - Old: `-name TosaOpt`
  - New: `-name Tosa`
  - Grep patterns: TosaOpt, Passes.td, CMakeLists.txt
- **[mlir]** Tosa passes now generate enum declarations
  - Old: `No PassesEnums.h.inc`
  - New: `PassesEnums.h.inc, PassesEnums.cpp.inc with -gen-enum-decls, -gen-enum-defs`
  - Grep patterns: PassesEnums.h.inc, PassesEnums.cpp.inc, gen-enum-decls, gen-enum-defs
- **[mlir]** XeGPU renamed optimization pattern function
  - Old: `void populateXeGPUOptimizeBlockLoadsPatterns(RewritePatternSet &patterns)`
  - New: `void populateXeGPUPeepHoleOptimizerPatterns(RewritePatternSet &patterns)`
  - Grep patterns: populateXeGPUPeepHoleOptimizerPatterns, populateXeGPUOptimizeBlockLoadsPatterns
- **[mlir]** OpImplementation printNewline/increaseIndent/decreaseIndent now have default implementations
  - Old: `virtual void printNewline() = 0; (pure virtual)`
  - New: `virtual void printNewline(); (with default implementation)`
  - Grep patterns: printNewline, increaseIndent, decreaseIndent, OpImplementation.h
- **[mlir]** ControlFlowInterfaces refactored RegionSuccessor and RegionBranchPoint
  - Old: `RegionSuccessor(Region *, Block::BlockArgListType), RegionSuccessor(Operation *, Operation::result_range)`
  - New: `RegionSuccessor(Region *), RegionSuccessor::parent() static method`
  - Grep patterns: RegionSuccessor, RegionBranchPoint, getSuccessorInputs, verifyRegionBranchOpInterface
- **[mlir]** ControlFlowInterfaces removed getSuccessorInputs from RegionSuccessor
  - Old: `ValueRange getSuccessorInputs() const`
  - New: `Use getSuccessorInputOperandMapping instead`
  - Grep patterns: getSuccessorInputs, getSuccessorInputOperandMapping, ControlFlowInterfaces
- **[mlir]** LoopLikeInterface documentation updated
  - Old: `No mention of IndexType support`
  - New: `By default, only IndexType is supported`
  - Grep patterns: IndexType, LoopLikeInterface.td
- **[mlir]** Transforms added RemoveDeadValues pass declaration
  - Old: `No GEN_PASS_DECL_REMOVEDEADVALUES`
  - New: `#define GEN_PASS_DECL_REMOVEDEADVALUES`
  - Grep patterns: GEN_PASS_DEC

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: OwningArrayRef class removed from ArrayRef.h
OLD_API: llvm::OwningArrayRef<T>
NEW_API: Use std::vector or llvm::SmallVector instead
GREP_PATTERNS: OwningArrayRef
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APFloat fltSemantics struct moved and refactored
OLD_API: APFloatBase::fltSemantics (implicit)
NEW_API: llvm::fltSemantics (explicit struct with fields)
GREP_PATTERNS: fltSemantics, fltNonfiniteBehavior, fltNanEncoding
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Constant::getSigned ImplicitTrunc default changed
OLD_API: Constant::getSigned(..., bool ImplicitTrunc = true)
NEW_API: Constant::getSigned(..., bool ImplicitTrunc = false)
GREP_PATTERNS: getSigned, ImplicitTrunc
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: User::operator delete signature changed for allocation markers
OLD_API: User::operator delete(void *Ptr)
NEW_API: User::operator delete(void *Ptr, AllocMarker)
GREP_PATTERNS: operator delete, AllocMarker, HungOffOperandsAllocMarker, IntrusiveOperandsAllocMarker
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DebugInfoFlags added NameIsSimplified flag
OLD_API: FlagNameIsSimplified not present
NEW_API: FlagNameIsSimplified = (1 << 30)
GREP_PATTERNS: FlagNameIsSimplified, isNameSimplified
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: New metadata kind MD_implicit_ref added
OLD_API: No MD_implicit_ref
NEW_API: LLVM_FIXED_MD_KIND(MD_implicit_ref, "implicit.ref", 46)
GREP_PATTERNS: MD_implicit_ref, implicit.ref
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: FunctionProperties.def introduced with macro-based property definitions
OLD_API: No FunctionProperties.def
NEW_API: FUNCTION_PROPERTY and DETAILED_FUNCTION_PROPERTY macros
GREP_PATTERNS: FUNCTION_PROPERTY, DETAILED_FUNCTION_PROPERTY, FunctionProperties.def
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: OptBisect refactored to use IntegerInclusiveInterval
OLD_API: OptBisect with BisectLimit int and Disabled constant
NEW_API: OptBisect with BisectIntervals and IntegerInclusiveIntervalUtils
GREP_PATTERNS: BisectLimit, setLimit, IntegerInclusiveInterval, BisectIntervals
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DebugCounter refactored to use IntegerInclusiveInterval
OLD_API: DebugCounter::Chunk struct
NEW_API: IntegerInclusiveInterval class
GREP_PATTERNS: DebugCounter, Chunk, IntegerInclusiveInterval, parseChunks
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: New IntegerInclusiveInterval support header added
OLD_API: No IntegerInclusiveInterval.h
NEW_API: llvm/Support/IntegerInclusiveInterval.h with interval parsing/printing
GREP_PATTERNS: IntegerInclusiveInterval, parseIntervals, printIntervals, mergeAdjacentIntervals
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: GenericDomTree refactored to use pool allocator instead of SmallVector
OLD_API: DomTreeNodeBase with SmallVector<DomTreeNodeBase *, 4> Children
NEW_API: DomTreeNodeBase with FirstChild pointer and linked-list iteration
GREP_PATTERNS: DomTreeNodeBase, FirstChild, addChild, removeChild, DomTreeNodeStorageTy
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: PatternMatch match_fn return type simplified
OLD_API: template struct MatchFunctor with explicit type
NEW_API: auto match_fn returning lambda
GREP_PATTERNS: match_fn, MatchFunctor
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Registry class now template on constructor parameter types
OLD_API: template<typename T> class Registry
NEW_API: template<typename T, typename... CtorParamTypes> class Registry
GREP_PATTERNS: Registry, SimpleRegistryEntry, CtorParamTypes, instantiate
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: CommandLine OptionsMap changed from StringMap to DenseMap
OLD_API: StringMap<Option *> OptionsMap
NEW_API: DenseMap<StringRef, Option *> OptionsMap
GREP_PATTERNS: OptionsMap, CommandLine, StringMap
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Thread::id type changed to unsigned long long
OLD_API: Thread::id (platform-dependent type)
NEW_API: using id = unsigned long long
GREP_PATTERNS: thread::id, joinable, get_id
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: New ControlFlowGuardMode enum added to CodeGen
OLD_API: No ControlFlowGuardMode
NEW_API: enum class ControlFlowGuardMode in llvm/Support/CodeGen.h
GREP_PATTERNS: ControlFlowGuardMode, getControlFlowGuardMode
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Module::getControlFlowGuardMode method added
OLD_API: No getControlFlowGuardMode on Module
NEW_API: Module::getControlFlowGuardMode() const
GREP_PATTERNS: getControlFlowGuardMode
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: GlobalObject::hasMetadataOtherThanDebugLoc added
OLD_API: No hasMetadataOtherThanDebugLoc
NEW_API: LLVM_ABI bool hasMetadataOtherThanDebugLoc() const
GREP_PATTERNS: hasMetadataOtherThanDebugLoc
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Type::isTokenLikeTy marked with LLVM_ABI
OLD_API: bool isTokenLikeTy() const
NEW_API: LLVM_ABI bool isTokenLikeTy() const
GREP_PATTERNS: isTokenLikeTy
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Value.h now includes Type.h directly
OLD_API: Forward declaration of Type
NEW_API: #include "llvm/IR/Type.h"
GREP_PATTERNS: Value.h, Type.h, forward declaration
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: KnownBits added truncation saturation methods
OLD_API: No truncSSat, truncSSatU, truncUSat methods
NEW_API: LLVM_ABI KnownBits truncSSat/truncSSatU/truncUSat(unsigned BitWidth) const
GREP_PATTERNS: truncSSat, truncSSatU, truncUSat, KnownBits
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: KnownBits added reduceAdd method
OLD_API: No reduceAdd
NEW_API: LLVM_ABI KnownBits reduceAdd(unsigned NumElts) const
GREP_PATTERNS: reduceAdd, KnownBits
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: KnownBits added isNonPositive method
OLD_API: No isNonPositive
NEW_API: bool isNonPositive() const
GREP_PATTERNS: isNonPositive, KnownBits
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APInt added truncSSatU method
OLD_API: No truncSSatU
NEW_API: LLVM_ABI APInt truncSSatU(unsigned width) const
GREP_PATTERNS: truncSSatU, APInt
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: KnownFPClass refactored with new constructor and methods
OLD_API: KnownFPClass with implicit construction
NEW_API: KnownFPClass(FPClassTest Known, std::optional<bool> Sign) explicit constructor
GREP_PATTERNS: KnownFPClass, minMaxLike, fadd, fmul, fpext, roundToIntegral
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: FloatingPointMode added zero/positive-zero query methods
OLD_API: No inputsMayBeZero, outputsMayBeZero methods
NEW_API: constexpr bool inputsMayBeZero/outputsMayBeZero/inputsMayBePositiveZero/outputsMayBePositiveZero
GREP_PATTERNS: inputsMayBeZero, outputsMayBeZero, FloatingPointMode
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: FloatingPointMode added cannotOrder comparison methods
OLD_API: No cannotOrderStrictly* methods
NEW_API: LLVM_ABI bool cannotOrderStrictlyGreater/Greater Eq/Less/LessEq
GREP_PATTERNS: cannotOrderStrictly, FloatingPointMode
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: STLExtras added equal_to and not_equal_to function templates
OLD_API: No equal_to/not_equal_to templates
NEW_API: template<typename T> constexpr auto equal_to/not_equal_to(T &&Arg)
GREP_PATTERNS: equal_to, not_equal_to, STLExtras
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: STLForwardCompat added invoke and bind_front/bind_back
OLD_API: No invoke, bind_front, bind_back in STLForwardCompat
NEW_API: constexpr invoke, bind_front, bind_back with runtime and constant variants
GREP_PATTERNS: invoke, bind_front, bind_back, STLForwardCompat, FnHolder, BindStorage
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: BasicBlock::hasInsertionPt method added
OLD_API: No hasInsertionPt
NEW_API: bool hasInsertionPt() const
GREP_PATTERNS: hasInsertionPt, BasicBlock
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Compiler.h added LLVM_SUPPRESS_MSVC_ATTR_IS_VENDOR_EXT macros
OLD_API: No LLVM_SUPPRESS_MSVC_ATTR_IS_VENDOR_EXT_PUSH/POP
NEW_API: LLVM_SUPPRESS_MSVC_ATTR_IS_VENDOR_EXT_PUSH/POP macros
GREP_PATTERNS: LLVM_SUPPRESS_MSVC_ATTR_IS_VENDOR_EXT, Compiler.h
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Compiler.h added LLVM_NO_UNIQUE_ADDRESS macro
OLD_API: No LLVM_NO_UNIQUE_ADDRESS
NEW_API: #define LLVM_NO_UNIQUE_ADDRESS [[no_unique_address]]
GREP_PATTERNS: LLVM_NO_UNIQUE_ADDRESS, Compiler.h
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ErrorExtras.h header added with createStringErrorV
OLD_API: No ErrorExtras.h
NEW_API: llvm/Support/ErrorExtras.h with createStringErrorV functions
GREP_PATTERNS: ErrorExtras.h, createStringErrorV
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: FileSystem willNeed method added
OLD_API: No willNeed/willNeedImpl
NEW_API: virtual void willNeedImpl() and void willNeed()
GREP_PATTERNS: willNeed, willNeedImpl, FileSystem
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: JSON.h dump method changed from inline to declaration
OLD_API: LLVM_DUMP_METHOD void dump() const { ... }
NEW_API: LLVM_DUMP_METHOD void dump() const;
GREP_PATTERNS: dump, JSON.h
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: MemoryBuffer added willNeedIfMmap virtual method
OLD_API: No willNeedIfMmap
NEW_API: virtual void willNeedIfMmap() {}
GREP_PATTERNS: willNeedIfMmap, MemoryBuffer
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IntrinsicsAArch64.td SME_FP8 class renamed
OLD_API: class SME_FP8_ZA_SINGLE_VGx1_Intrinsic
NEW_API: class SME_FP8_ZA_VGx1_Intrinsic
GREP_PATTERNS: SME_FP8_ZA_VGx1_Intrinsic, SME_FP8_ZA_SINGLE_VGx1_Intrinsic
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IntrinsicsAArch64.td added SVE2 crypto lane intrinsic classes
OLD_API: No SVE2_Crypto_LANE_X2/X4_Intrinsic
NEW_API: class SVE2_Crypto_LANE_X2_Intrinsic, class SVE2_Crypto_LANE_X4_Intrinsic
GREP_PATTERNS: SVE2_Crypto_LANE_X2_Intrinsic, SVE2_Crypto_LANE_X4_Intrinsic
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IntrinsicsAMDGPU.td WMMA class renamed
OLD_API: class AMDGPUWmmaIntrinsicModsAB
NEW_API: class AMDGPUWmmaIntrinsicModsABClamp
GREP_PATTERNS: AMDGPUWmmaIntrinsicModsABClamp, AMDGPUWmmaIntrinsicModsAB
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IntrinsicsAMDGPU.td added SWmmac intrinsic class
OLD_API: No AMDGPUSWmmacIntrinsicABIdxClamp
NEW_API: class AMDGPUSWmmacIntrinsicABIdxClamp
GREP_PATTERNS: AMDGPUSWmmacIntrinsicABIdxClamp
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IntrinsicsNVVM.td TCGEN05 class signature changed
OLD_API: class NVVM_TCGEN05_LDST_ACCESS_SIZE<string Shape, int Num>
NEW_API: class NVVM_TCGEN05_LDST_ACCESS_SIZE<string Shape, int Num, string ElemType = "i32">
GREP_PATTERNS: NVVM_TCGEN05_LDST_ACCESS_SIZE, ElemType
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IntrinsicsNVVM.td added TCGEN05_LD_RED class
OLD_API: No NVVM_TCGEN05_LD_RED
NEW_API: class NVVM_TCGEN05_LD_RED<string Shape, int Num, string RedValTy>
GREP_PATTERNS: NVVM_TCGEN05_LD_RED
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SparseAnalysis getSuccessorInputs signature changed
OLD_API: setAllToEntryStates(argLattices, firstIndex)
NEW_API: setAllToEntryStates(successorInputs, argLattices, firstIndex)
GREP_PATTERNS: setAllToEntryStates, successorInputs, SparseAnalysis
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine dialect passes moved to Transforms subdirectory
OLD_API: mlir/Dialect/Affine/Passes.h.inc
NEW_API: mlir/Dialect/Affine/Transforms/Passes.h.inc
GREP_PATTERNS: Affine/Passes.h.inc, Affine/Transforms/Passes.h.inc
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Dialect pass CMakeLists now generate CAPI headers
OLD_API: Only -gen-pass-decls
NEW_API: -gen-pass-decls, -gen-pass-capi-header, -gen-pass-capi-impl
GREP_PATTERNS: gen-pass-capi-header, gen-pass-capi-impl, Passes.capi.h.inc, Passes.capi.cpp.inc
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Arith dialect added populateControlFlowValuesNarrowingPatterns
OLD_API: No populateControlFlowValuesNarrowingPatterns
NEW_API: void populateControlFlowValuesNarrowingPatterns(ArrayRef<unsigned> bitwidthsSupported)
GREP_PATTERNS: populateControlFlowValuesNarrowingPatterns, Arith
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPU dialect added known_cluster_size attribute
OLD_API: GPU_OptionalDimSizeHintAttr:$known_grid_size only
NEW_API: GPU_OptionalDimSizeHintAttr:$known_grid_size, GPU_OptionalDimSizeHintAttr:$known_cluster_size
GREP_PATTERNS: known_cluster_size, GPUOps.td
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ROCDL WMMA class renamed
OLD_API: class ROCDL_WMMA_ModsAB_IntrOp
NEW_API: class ROCDL_WMMA_ModsABClamp_IntrOp
GREP_PATTERNS: ROCDL_WMMA_ModsABClamp_IntrOp, ROCDL_WMMA_ModsAB_IntrOp
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg pack/unpack ops refactored with new type inference methods
OLD_API: static RankedTensorType inferPackedType(...)
NEW_API: static RankedTensorType inferPackedTensorType(...), static MemRefType inferPackedMemRefType(...)
GREP_PATTERNS: inferPackedTensorType, inferPackedMemRefType, inferPackedShape, LinalgRelayoutOps
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg pack/unpack ops return type changed to Optional
OLD_API: No result in operation definition
NEW_API: let results = (outs Optional<AnyRankedTensor>:$result)
GREP_PATTERNS: Optional<AnyRankedTensor>, LinalgRelayoutOps
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg pack/unpack getSourceType/getDestType return ShapedType
OLD_API: RankedTensorType getSourceType/getDestType
NEW_API: ShapedType getSourceType/getDestType
GREP_PATTERNS: getSourceType, getDestType, ShapedType, LinalgRelayoutOps
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg convolution pattern changed to use LinalgOp interface
OLD_API: OpRewritePattern<Conv2DOp>, OpRewritePattern<DepthwiseConv2DNhwcHwcOp>
NEW_API: OpInterfaceRewritePattern<LinalgOp>
GREP_PATTERNS: OpInterfaceRewritePattern, LinalgOp, Conv2DOp, DepthwiseConv2DNhwcHwcOp
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg isaConvolutionOpOfType signature changed
OLD_API: bool isaConvolutionOpOfType(LinalgOp op, SmallVector<int64_t> *dilations, SmallVector<int64_t> *strides)
NEW_API: struct DilationsAndStrides { SmallVector<int64_t> dilations; SmallVector<int64_t> strides; }; bool isaConvolutionOpOfType(LinalgOp op)
GREP_PATTERNS: isaConvolutionOpOfType, DilationsAndStrides
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Math clampf operation semantics fixed
OLD_API: clampf(value, min, max) = maxf(minf(value, min), max)
NEW_API: clampf(value, min, max) = maxf(minf(value, max), min)
GREP_PATTERNS: clampf, MathOps.td
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRef added getMixedSizes method
OLD_API: No getMixedSizes
NEW_API: SmallVector<OpFoldResult> getMixedSizes()
GREP_PATTERNS: getMixedSizes, MemRefOps.td
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC support header reorganized
OLD_API: Direct includes of OpenACCSupport.h with inline declarations
NEW_API: OpenACCSupport.h includes OpenACCUtils.h
GREP_PATTERNS: OpenACCSupport.h, OpenACCUtils.h, isDeviceValue, isValidValueUse
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC added utility functions for value validation
OLD_API: No isDeviceValue, isValidValueUse
NEW_API: bool isDeviceValue(mlir::Value val), bool isValidValueUse(mlir::Value val, mlir::Region &region)
GREP_PATTERNS: isDeviceValue, isValidValueUse, OpenACCUtils.h
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenMP added loop wrapper and outlineable ops macros
OLD_API: No OMP_LOOP_WRAPPER_OPS, OMP_OUTLINEABLE_OPS
NEW_API: #define OMP_LOOP_WRAPPER_OPS, #define OMP_OUTLINEABLE_OPS
GREP_PATTERNS: OMP_LOOP_WRAPPER_OPS, OMP_OUTLINEABLE_OPS, OpenMPDialect.h
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SCF getEntrySuccessorOperands removed from .td
OLD_API: OperandRange getEntrySuccessorOperands(RegionBranchPoint successor)
NEW_API: Method removed from .td definition
GREP_PATTERNS: getEntrySuccessorOperands, SCFOps.td
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV added getDecorationString function
OLD_API: No getDecorationString
NEW_API: std::string getDecorationString(Decoration decoration)
GREP_PATTERNS: getDecorationString, SPIRVEnums.h
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV TOSA ops and types added
OLD_API: No SPIRV TOSA support
NEW_API: SPIRVTosaOps.td, SPIRVTosaTypes.td with SPIRV_TosaOp class
GREP_PATTERNS: SPIRVTosaOps.td, SPIRVTosaTypes.td, SPIRV_TosaOp, TensorArmType
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV documentation formatting updated
OLD_API: <id> in documentation
NEW_API: `<id>` in documentation
GREP_PATTERNS: SPIRVGraphOps.td, SPIRVMemoryOps.td, SPIRVStructureOps.td
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV added quad swap operations
OLD_API: No quad swap operations
NEW_API: New operations in SPIRVNonUniformOps.td
GREP_PATTERNS: SPIRVNonUniformOps.td, quad, Direction
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tosa TargetEnv EIGHTK level definition updated
OLD_API: static constexpr TosaLevel TOSA_LEVEL_EIGHTK = {6, 8192, 8192, 256, 31, 6, 64}
NEW_API: static constexpr TosaLevel TOSA_LEVEL_EIGHTK = {6, 8192, 8192, 256, ...}
GREP_PATTERNS: TOSA_LEVEL_EIGHTK, TargetEnv.h
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tosa Extension enum getAllValues size increased
OLD_API: static llvm::SmallVector<Extension, 13> getAllValues()
NEW_API: static llvm::SmallVector<Extension, 14> getAllValues()
GREP_PATTERNS: getAllValues, Extension, TosaOpBase.td
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tosa TosaShapeOperator trait simplified
OLD_API: class TosaShapeOperator with verifyTrait implementation
NEW_API: class TosaShapeOperator : public TraitBase<ConcreteType, TosaShapeOperator> {}
GREP_PATTERNS: TosaShapeOperator, verifyTosaShapeOperator, TosaOps.h
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tosa added block scaled convolution operation
OLD_API: No block scaled convolution
NEW_API: New operation in TosaOps.td
GREP_PATTERNS: block scaled, convolution, TosaOps.td
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tosa passes renamed from TosaOpt to Tosa
OLD_API: -name TosaOpt
NEW_API: -name Tosa
GREP_PATTERNS: TosaOpt, Tosa, Passes.td, CMakeLists.txt
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tosa passes now generate enum declarations
OLD_API: No PassesEnums.h.inc
NEW_API: PassesEnums.h.inc, PassesEnums.cpp.inc with -gen-enum-decls, -gen-enum-defs
GREP_PATTERNS: PassesEnums.h.inc, PassesEnums.cpp.inc, gen-enum-decls, gen-enum-defs
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tosa added dynamic shape override pass
OLD_API: No dynamic shape override pass
NEW_API: New pass in Passes.td
GREP_PATTERNS: dynamic function arguments, static shapes, Passes.td
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU DistributeLayoutAttr added dropSliceDims method
OLD_API: No dropSliceDims
NEW_API: SliceAttr dropSliceDims(ArrayRef<int64_t> sliceDimsToDrop)
GREP_PATTERNS: dropSliceDims, DistributeLayoutAttr, XeGPUAttrs.td
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU renamed optimization pattern function
OLD_API: void populateXeGPUOptimizeBlockLoadsPatterns(RewritePatternSet &patterns)
NEW_API: void populateXeGPUPeepHoleOptimizerPatterns(RewritePatternSet &patterns)
GREP_PATTERNS: populateXeGPUPeepHoleOptimizerPatterns, populateXeGPUOptimizeBlockLoadsPatterns
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU added utility functions for attribute dropping
OLD_API: No dropSgLayoutAndDataOnAttrs, dropInstDataOnAttrs
NEW_API: SmallVector<NamedAttribute> dropSgLayoutAndDataOnAttrs(...), SmallVector<NamedAttribute> dropInstDataOnAttrs(...)
GREP_PATTERNS: dropSgLayoutAndDataOnAttrs, dropInstDataOnAttrs, XeGPUUtils.h
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpImplementation printNewline/increaseIndent/decreaseIndent now have default implementations
OLD_API: virtual void printNewline() = 0; (pure virtual)
NEW_API: virtual void printNewline(); (with default implementation)
GREP_PATTERNS: printNewline, increaseIndent, decreaseIndent, OpImplementation.h
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ControlFlowInterfaces refactored RegionSuccessor and RegionBranchPoint
OLD_API: RegionSuccessor(Region *, Block::BlockArgListType), RegionSuccessor(Operation *, Operation::result_range)
NEW_API: RegionSuccessor(Region *), RegionSuccessor::parent() static method
GREP_PATTERNS: RegionSuccessor, RegionBranchPoint, getSuccessorInputs, verifyRegionBranchOpInterface
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ControlFlowInterfaces removed getSuccessorInputs from RegionSuccessor
OLD_API: ValueRange getSuccessorInputs() const
NEW_API: Use getSuccessorInputOperandMapping instead
GREP_PATTERNS: getSuccessorInputs, getSuccessorInputOperandMapping, ControlFlowInterfaces
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ControlFlowInterfaces added RegionBranchInverseSuccessorMapping
OLD_API: No RegionBranchInverseSuccessorMapping
NEW_API: using RegionBranchInverseSuccessorMapping = DenseMap<Value, SmallVector<OpOperand *>>
GREP_PATTERNS: RegionBranchInverseSuccessorMapping, ControlFlowInterfaces.h
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ControlFlowInterfaces added populateRegionBranchOpInterfaceCanonicalizationPatterns
OLD_API: No populateRegionBranchOpInterfaceCanonicalizationPatterns
NEW_API: void populateRegionBranchOpInterfaceCanonicalizationPatterns(RewritePatternSet &patterns, StringRef opName, PatternBenefit benefit = 1)
GREP_PATTERNS: populateRegionBranchOpInterfaceCanonicalizationPatterns, ControlFlowInterfaces.h
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LoopLikeInterface documentation updated
OLD_API: No mention of IndexType support
NEW_API: By default, only IndexType is supported
GREP_PATTERNS: IndexType, LoopLikeInterface.td
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: InferIntRangeCommon added inferAffineExpr function
OLD_API: No inferAffineExpr
NEW_API: ConstantIntRanges inferAffineExpr(AffineExpr expr, ArrayRef<ConstantIntRanges> dimRanges, ArrayRef<ConstantIntRanges> symbolRanges)
GREP_PATTERNS: inferAffineExpr, InferIntRangeCommon.h
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Transforms added RemoveDeadValues pass declaration
OLD_API: No GEN_PASS_DECL_REMOVEDEADVALUES
NEW_API: #define GEN_PASS_DECL_REMOVEDEADVALUES
GREP_PATTERNS: GEN_PASS_DEC