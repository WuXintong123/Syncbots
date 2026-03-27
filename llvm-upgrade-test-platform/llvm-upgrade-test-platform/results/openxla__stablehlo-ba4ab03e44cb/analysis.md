# LLVM Changelog Analysis
**From:** 741fef3a4453
**To:** 2b8bff6f66fd

## Breaking Changes

- **[llvm]** APFloat and APFixedPoint constructors and methods now marked with LLVM_ABI
  - Old: `IEEEFloat(const fltSemantics &);`
  - New: `LLVM_ABI IEEEFloat(const fltSemantics &);`
  - Grep patterns: IEEEFloat, LLVM_ABI, fltSemantics
- **[llvm]** APInt arithmetic operations now marked with LLVM_ABI
  - Old: `APInt udiv(const APInt &RHS) const;`
  - New: `LLVM_ABI APInt udiv(const APInt &RHS) const;`
  - Grep patterns: LLVM_ABI
- **[llvm]** StringRef utility functions now marked with LLVM_ABI
  - Old: `bool getAsUnsignedInteger(StringRef Str, unsigned Radix, unsigned long long &Result);`
  - New: `LLVM_ABI bool getAsUnsignedInteger(StringRef Str, unsigned Radix, unsigned long long &Result);`
  - Grep patterns: getAsUnsignedInteger, getAsSignedInteger, consumeUnsignedInteger, LLVM_ABI
- **[llvm]** CommandLine parser functions now marked with LLVM_ABI
  - Old: `bool ParseCommandLineOptions(int argc, const char *const *argv, StringRef Overview = "");`
  - New: `LLVM_ABI bool ParseCommandLineOptions(int argc, const char *const *argv, StringRef Overview = "");`
  - Grep patterns: ParseCommandLineOptions, LLVM_ABI, CommandLine
- **[llvm]** BinaryStream reader/writer functions now marked with LLVM_ABI
  - Old: `explicit BinaryStreamReader(BinaryStreamRef Ref);`
  - New: `LLVM_ABI explicit BinaryStreamReader(BinaryStreamRef Ref);`
  - Grep patterns: BinaryStreamReader, BinaryStreamWriter, LLVM_ABI
- **[llvm]** APFloat friend functions now marked with LLVM_ABI_FRIEND
  - Old: `friend int ilogb(const IEEEFloat &Arg);`
  - New: `LLVM_ABI_FRIEND friend int ilogb(const IEEEFloat &Arg);`
  - Grep patterns: LLVM_ABI_FRIEND, scalbn
- **[llvm]** Statistic registration and printing functions now marked with LLVM_ABI
  - Old: `void EnableStatistics(bool DoPrintOnExit = true);`
  - New: `LLVM_ABI void EnableStatistics(bool DoPrintOnExit = true);`
  - Grep patterns: EnableStatistics, PrintStatistics, AreStatisticsEnabled, LLVM_ABI
- **[llvm]** FoldingSet base class methods now marked with LLVM_ABI
  - Old: `explicit FoldingSetBase(unsigned Log2InitSize = 6);`
  - New: `LLVM_ABI explicit FoldingSetBase(unsigned Log2InitSize = 6);`
  - Grep patterns: FoldingSetBase, FoldingSetNodeID, LLVM_ABI
- **[llvm]** DataLayout StructLayout changed from public to private TrailingObjects
  - Old: `class StructLayout final : public TrailingObjects<StructLayout, TypeSize>`
  - New: `class StructLayout final : private TrailingObjects<StructLayout, TypeSize>`
  - Grep patterns: StructLayout, TrailingObjects, DataLayout
- **[llvm]** Value.def reordered constant value definitions
  - Old: `HANDLE_GLOBAL_VALUE(Function) ... HANDLE_CONSTANT_MARKER(ConstantFirstVal, Function)`
  - New: `HANDLE_CONSTANT(...) ... HANDLE_GLOBAL_VALUE(...) ... HANDLE_CONSTANT_MARKER(ConstantFirstVal, UndefValue)`
  - Grep patterns: Value.def, ConstantFirstVal, ConstantLastVal, HANDLE_CONSTANT
- **[llvm]** User class bitfield members now use LLVM_PREFERRED_TYPE
  - Old: `const bool HasHungOffUses : 1;`
  - New: `LLVM_PREFERRED_TYPE(bool) const unsigned HasHungOffUses : 1;`
  - Grep patterns: HasHungOffUses, HasDescriptor, LLVM_PREFERRED_TYPE
- **[llvm]** Metadata class bitfield members now use LLVM_PREFERRED_TYPE
  - Old: `bool IsResizable : 1;`
  - New: `LLVM_PREFERRED_TYPE(bool) unsigned IsResizable : 1;`
  - Grep patterns: IsResizable, IsLarge, LLVM_PREFERRED_TYPE
- **[llvm]** ModuleSummaryIndex bitfield members now use LLVM_PREFERRED_TYPE
  - Old: `bool HasTailCall : 1;`
  - New: `LLVM_PREFERRED_TYPE(bool) unsigned HasTailCall : 1;`
  - Grep patterns: HasTailCall, LLVM_PREFERRED_TYPE, ModuleSummaryIndex
- **[llvm]** ImmutableSet bitfield members now use LLVM_PREFERRED_TYPE
  - Old: `bool IsMutable : 1;`
  - New: `LLVM_PREFERRED_TYPE(bool) unsigned IsMutable : 1;`
  - Grep patterns: IsMutable, IsDigestCached, IsCanonicalized, LLVM_PREFERRED_TYPE
- **[llvm]** IRBuilder memory intrinsic functions removed TBAA tag parameters
  - Old: `CallInst *CreateMemCpyInline(Value *Dst, MaybeAlign DstAlign, Value *Src, MaybeAlign SrcAlign, Value *Size, bool isVolatile = false, MDNode *TBAATag = nullptr, ...)`
  - New: `CallInst *CreateMemCpyInline(Value *Dst, MaybeAlign DstAlign, Value *Src, MaybeAlign SrcAlign, Value *Size, bool isVolatile = false, ...)`
  - Grep patterns: CreateMemCpyInline, CreateMemTransferInst, CreateElementUnorderedAtomicMemSet, TBAATag
- **[llvm]** Intrinsics.td reordered objc intrinsic definitions
  - Old: `int_objc_unsafeClaimAutoreleasedReturnValue defined after int_objc_claimAutoreleasedReturnValue`
  - New: `int_objc_unsafeClaimAutoreleasedReturnValue defined before int_objc_claimAutoreleasedReturnValue`
  - Grep patterns: int_objc_unsafeClaimAutoreleasedReturnValue, int_objc_claimAutoreleasedReturnValue
- **[mlir]** SliceAnalysis getBackwardSlice now returns LogicalResult
  - Old: `void getBackwardSlice(Operation *op, SetVector<Operation *> *backwardSlice, ...)`
  - New: `LogicalResult getBackwardSlice(Operation *op, SetVector<Operation *> *backwardSlice, ...)`
  - Grep patterns: getBackwardSlice, SliceAnalysis, LogicalResult
- **[mlir]** LLVMCommon Pattern getStridedElementPtr signature changed
  - Old: `Value getStridedElementPtr(Location loc, MemRefType type, Value memRefDesc, ValueRange indices, ...)`
  - New: `Value getStridedElementPtr(ConversionPatternRewriter &rewriter, Location loc, MemRefType type, Value memRefDesc, ValueRange indices, ...)`
  - Grep patterns: getStridedElementPtr, LLVMCommon, ConversionPatternRewriter
- **[mlir]** Bufferization foldToMemrefToTensorPair renamed to foldToBufferToTensorPair
  - Old: `LogicalResult foldToMemrefToTensorPair(RewriterBase &rewriter, ...)`
  - New: `LogicalResult foldToBufferToTensorPair(RewriterBase &rewriter, ...)`
  - Grep patterns: foldToMemrefToTensorPair, foldToBufferToTensorPair, Bufferization
- **[mlir]** Func dialect pass declaration macro changed
  - Old: `#define GEN_PASS_DECL`
  - New: `#define GEN_PASS_DECL_DUPLICATEFUNCTIONELIMINATIONPASS`
  - Grep patterns: GEN_PASS_DECL, DuplicateFunctionElimination
- **[mlir]** LLVMIR LegalizeForExport pass declaration macro changed
  - Old: `#define GEN_PASS_DECL_LLVMLEGALIZEFOREXPORT`
  - New: `#define GEN_PASS_DECL_LLVMLEGALIZEFOREXPORTPASS`
  - Grep patterns: GEN_PASS_DECL_LLVMLEGALIZEFOREXPORT, LegalizeForExport
- **[mlir]** LLVMIR OptimizeForNVVM pass moved to LLVM namespace and renamed
  - Old: `namespace NVVM { #define GEN_PASS_DECL_NVVMOPTIMIZEFORTARGET`
  - New: `namespace LLVM { #define GEN_PASS_DECL_NVVMOPTIMIZEFORTARGETPASS`
  - Grep patterns: GEN_PASS_DECL_NVVMOPTIMIZEFORTARGET, OptimizeForNVVM
- **[mlir]** LLVMIR RequestCWrappers pass declaration macro changed
  - Old: `#define GEN_PASS_DECL_LLVMREQUESTCWRAPPERS`
  - New: `#define GEN_PASS_DECL_LLVMREQUESTCWRAPPERSPASS`
  - Grep patterns: GEN_PASS_DECL_LLVMREQUESTCWRAPPERS, RequestCWrappers
- **[mlir]** ROCDL ROCDLOps.td refactored vector type definitions
  - Old: `def ROCDL_V2I16Type : FixedVectorOfLengthAndType<[2], [I16]>`
  - New: `class ROCDL_ConcreteVector<Type elem, int length> def ROCDL_V2I16Type : ROCDL_ConcreteVector<I16, 2>`
  - Grep patterns: ROCDL_ConcreteVector, FixedVectorOfLengthAndType, ROCDLOps
- **[mlir]** OpenACC OpenACCOps.td renamed privatizations to privatizationRecipes
  - Old: `OptionalAttr<SymbolRefArrayAttr>:$privatizations`
  - New: `OptionalAttr<SymbolRefArrayAttr>:$privatizationRecipes`
  - Grep patterns: privatizationRecipes, privatizations, OpenACC
- **[mlir]** OpenACC OpenACCOps.td renamed firstprivatizations to firstprivatizationRecipes
  - Old: `OptionalAttr<SymbolRefArrayAttr>:$firstprivatizations`
  - New: `OptionalAttr<SymbolRefArrayAttr>:$firstprivatizationRecipes`
  - Grep patterns: firstprivatizationRecipes, firstprivatizations, OpenACC
- **[mlir]** Polynomial dialect removed from CMakeLists.txt
  - Old: `add_subdirectory(Polynomial)`
  - New: `(removed)`
  - Grep patterns: Polynomial, add_subdirectory, CMakeLists.txt
- **[mlir]** Polynomial IR CMakeLists.txt removed
  - Old: `add_mlir_dialect(Polynomial polynomial) add_mlir_doc(...) set(LLVM_TARGET_DEFINITIONS PolynomialAttributes.td)`
  - New: `(file removed)`
  - Grep patterns: Polynomial, CMakeLists.txt
- **[mlir]** Polynomial IR headers removed
  - Old: `#include "mlir/Dialect/Polynomial/IR/Polynomial.h" #include "mlir/Dialect/Polynomial/IR/PolynomialAttributes.h"`
  - New: `(headers removed)`
  - Grep patterns: Polynomial.h, PolynomialAttributes.h, PolynomialDialect.h
- **[mlir]** Utils StaticValueUtils renamed isZeroIndex to isZeroInteger
  - Old: `bool isZeroIndex(OpFoldResult v);`
  - New: `bool isZeroInteger(OpFoldResult v);`
  - Grep patterns: isZeroIndex, isZeroInteger, StaticValueUtils
- **[mlir]** Vector VectorOps.td changed getDpsInitsMutable to return getBaseMutable
  - Old: `MutableOperandRange getDpsInitsMutable() { return getSourceMutable(); }`
  - New: `MutableOperandRange getDpsInitsMutable() { return getBaseMutable(); }`
  - Grep patterns: getDpsInitsMutable, getBaseMutable, getSourceMutable, Vector
- **[mlir]** X86Vector X86Vector.td changed getIntrinsicOperands signature
  - Old: `SmallVector<Value> getIntrinsicOperands(::mlir::RewriterBase&, const LLVMTypeConverter&);`
  - New: `SmallVector<Value> getIntrinsicOperands(::mlir::ArrayRef<Value> operands, ...);`
  - Grep patterns: getIntrinsicOperands, X86Vector, LLVMTypeConverter
- **[mlir]** XeGPU XeGPUAttrs.td changed lane_layout and lane_data to int32_t arrays
  - Old: `AttrBuilder<(ins "llvm::ArrayRef<int>": $lane_layout, "llvm::ArrayRef<int>": $lane_data)`
  - New: `AttrBuilder<(ins "llvm::ArrayRef<int32_t>": $lane_layout, "llvm::ArrayRef<int32_t>": $lane_data)`
  - Grep patterns: lane_layout, lane_data
- **[mlir]** IR Operation removed getTrailingObjects call in regions accessor
  - Old: `auto *regions = getTrailingObjects<Region>();`
  - New: `(implementation changed)`
  - Grep patterns: getTrailingObjects, Operation
- **[mlir]** Interfaces FunctionInterfaces.td changed eraseResult return type
  - Old: `LogicalResult eraseResult(unsigned resultIndex)`
  - New: `::llvm::LogicalResult eraseResult(unsigned resultIndex)`
  - Grep patterns: eraseResult, FunctionInterfaces, LogicalResult
- **[mlir]** Tools PDLL AST Nodes changed getArguments and getAttributes return types
  - Old: `MutableArrayRef<Expr *> getArguments() ArrayRef<Expr *> getArguments() const MutableArrayRef<NamedAttributeDecl *> getAttributes() const`
  - New: `MutableArrayRef<Expr *> getArguments() { return getTrailingObjects(numArgs); } ArrayRef<Expr *> getArguments() const { return getTrailingObjects(numArgs); } ArrayRef<NamedAttributeDecl *> getAttributes() const`
  - Grep patterns: getArguments, getAttributes, getTrailingObjects
- **[mlir]** AMDGPU GatherToLDSOp documentation updated
  - Old: `The `amdgpu.global_load` op is a wrapper around the `global_load_lds` instructions.`
  - New: `The `amdgpu.gather_to_lds` op is a wrapper around the `global_load_lds` instructions.`
  - Grep patterns: GatherToLDSOp, gather_to_lds, AMDGPU
- **[mlir]** AMDGPU GatherToLDSOp documentation clarified padding behavior
  - Old: `Note: only enabled for gfx942 and later.`
  - New: `Note: only supported on gfx9 and gfx10.`
  - Grep patterns: GatherToLDSOp, gfx942, AMDGPU

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: LLVM_ABI macro added to public API functions for ABI stability
OLD_API: void print(llvm::raw_ostream& OS) const;
NEW_API: LLVM_ABI void print(llvm::raw_ostream &OS) const;
GREP_PATTERNS: LLVM_ABI, print, APFixedPoint, APFloat, APInt
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APFloat and APFixedPoint constructors and methods now marked with LLVM_ABI
OLD_API: IEEEFloat(const fltSemantics &);
NEW_API: LLVM_ABI IEEEFloat(const fltSemantics &);
GREP_PATTERNS: IEEEFloat, LLVM_ABI, fltSemantics
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APInt arithmetic operations now marked with LLVM_ABI
OLD_API: APInt udiv(const APInt &RHS) const;
NEW_API: LLVM_ABI APInt udiv(const APInt &RHS) const;
GREP_PATTERNS: APInt, udiv, sdiv, urem, srem, LLVM_ABI
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: StringRef utility functions now marked with LLVM_ABI
OLD_API: bool getAsUnsignedInteger(StringRef Str, unsigned Radix, unsigned long long &Result);
NEW_API: LLVM_ABI bool getAsUnsignedInteger(StringRef Str, unsigned Radix, unsigned long long &Result);
GREP_PATTERNS: getAsUnsignedInteger, getAsSignedInteger, consumeUnsignedInteger, LLVM_ABI
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: CommandLine parser functions now marked with LLVM_ABI
OLD_API: bool ParseCommandLineOptions(int argc, const char *const *argv, StringRef Overview = "");
NEW_API: LLVM_ABI bool ParseCommandLineOptions(int argc, const char *const *argv, StringRef Overview = "");
GREP_PATTERNS: ParseCommandLineOptions, LLVM_ABI, CommandLine
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: BinaryStream reader/writer functions now marked with LLVM_ABI
OLD_API: explicit BinaryStreamReader(BinaryStreamRef Ref);
NEW_API: LLVM_ABI explicit BinaryStreamReader(BinaryStreamRef Ref);
GREP_PATTERNS: BinaryStreamReader, BinaryStreamWriter, LLVM_ABI
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: SmallVector now has DenseMapInfo specialization
OLD_API: (no DenseMapInfo for SmallVector)
NEW_API: template <typename T, unsigned N> struct DenseMapInfo<llvm::SmallVector<T, N>>
GREP_PATTERNS: DenseMapInfo, SmallVector, getEmptyKey, getTombstoneKey
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APFloat friend functions now marked with LLVM_ABI_FRIEND
OLD_API: friend int ilogb(const IEEEFloat &Arg);
NEW_API: LLVM_ABI_FRIEND friend int ilogb(const IEEEFloat &Arg);
GREP_PATTERNS: LLVM_ABI_FRIEND, ilogb, scalbn, frexp
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Statistic registration and printing functions now marked with LLVM_ABI
OLD_API: void EnableStatistics(bool DoPrintOnExit = true);
NEW_API: LLVM_ABI void EnableStatistics(bool DoPrintOnExit = true);
GREP_PATTERNS: EnableStatistics, PrintStatistics, AreStatisticsEnabled, LLVM_ABI
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: FoldingSet base class methods now marked with LLVM_ABI
OLD_API: explicit FoldingSetBase(unsigned Log2InitSize = 6);
NEW_API: LLVM_ABI explicit FoldingSetBase(unsigned Log2InitSize = 6);
GREP_PATTERNS: FoldingSetBase, FoldingSetNodeID, LLVM_ABI
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DataLayout StructLayout changed from public to private TrailingObjects
OLD_API: class StructLayout final : public TrailingObjects<StructLayout, TypeSize>
NEW_API: class StructLayout final : private TrailingObjects<StructLayout, TypeSize>
GREP_PATTERNS: StructLayout, TrailingObjects, DataLayout
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Value.def reordered constant value definitions
OLD_API: HANDLE_GLOBAL_VALUE(Function) ... HANDLE_CONSTANT_MARKER(ConstantFirstVal, Function)
NEW_API: HANDLE_CONSTANT(...) ... HANDLE_GLOBAL_VALUE(...) ... HANDLE_CONSTANT_MARKER(ConstantFirstVal, UndefValue)
GREP_PATTERNS: Value.def, ConstantFirstVal, ConstantLastVal, HANDLE_CONSTANT
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: User class bitfield members now use LLVM_PREFERRED_TYPE
OLD_API: const bool HasHungOffUses : 1;
NEW_API: LLVM_PREFERRED_TYPE(bool) const unsigned HasHungOffUses : 1;
GREP_PATTERNS: HasHungOffUses, HasDescriptor, LLVM_PREFERRED_TYPE
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Metadata class bitfield members now use LLVM_PREFERRED_TYPE
OLD_API: bool IsResizable : 1;
NEW_API: LLVM_PREFERRED_TYPE(bool) unsigned IsResizable : 1;
GREP_PATTERNS: IsResizable, IsLarge, LLVM_PREFERRED_TYPE
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ModuleSummaryIndex bitfield members now use LLVM_PREFERRED_TYPE
OLD_API: bool HasTailCall : 1;
NEW_API: LLVM_PREFERRED_TYPE(bool) unsigned HasTailCall : 1;
GREP_PATTERNS: HasTailCall, LLVM_PREFERRED_TYPE, ModuleSummaryIndex
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ImmutableSet bitfield members now use LLVM_PREFERRED_TYPE
OLD_API: bool IsMutable : 1;
NEW_API: LLVM_PREFERRED_TYPE(bool) unsigned IsMutable : 1;
GREP_PATTERNS: IsMutable, IsDigestCached, IsCanonicalized, LLVM_PREFERRED_TYPE
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IRBuilder memory intrinsic functions removed TBAA tag parameters
OLD_API: CallInst *CreateMemCpyInline(Value *Dst, MaybeAlign DstAlign, Value *Src, MaybeAlign SrcAlign, Value *Size, bool isVolatile = false, MDNode *TBAATag = nullptr, ...)
NEW_API: CallInst *CreateMemCpyInline(Value *Dst, MaybeAlign DstAlign, Value *Src, MaybeAlign SrcAlign, Value *Size, bool isVolatile = false, ...)
GREP_PATTERNS: CreateMemCpyInline, CreateMemTransferInst, CreateElementUnorderedAtomicMemSet, TBAATag
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIBuilder added createVariantMemberType method
OLD_API: (no createVariantMemberType)
NEW_API: DIDerivedType *createVariantMemberType(DIScope *Scope, DINodeArray Elements, Constant *Discriminant, DIType *Ty);
GREP_PATTERNS: createVariantMemberType, DIBuilder
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DataLayout added address size query methods
OLD_API: (no getAddressSize methods)
NEW_API: unsigned getAddressSize(unsigned AS) const; unsigned getAddressSizeInBits(unsigned AS) const; IntegerType *getAddressType(LLVMContext &C, unsigned AddressSpace) const;
GREP_PATTERNS: getAddressSize, getAddressSizeInBits, getAddressType, DataLayout
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: InlineAsm added getter methods for asm string and constraints
OLD_API: (no getAsmString or getConstraintString)
NEW_API: StringRef getAsmString() const; StringRef getConstraintString() const;
GREP_PATTERNS: getAsmString, getConstraintString, InlineAsm
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Intrinsics.td reordered objc intrinsic definitions
OLD_API: int_objc_unsafeClaimAutoreleasedReturnValue defined after int_objc_claimAutoreleasedReturnValue
NEW_API: int_objc_unsafeClaimAutoreleasedReturnValue defined before int_objc_claimAutoreleasedReturnValue
GREP_PATTERNS: int_objc_unsafeClaimAutoreleasedReturnValue, int_objc_claimAutoreleasedReturnValue
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Mangler added HybridPatchableTargetSuffix constant
OLD_API: (no HybridPatchableTargetSuffix)
NEW_API: constexpr std::string_view HybridPatchableTargetSuffix = "$hp_target";
GREP_PATTERNS: HybridPatchableTargetSuffix, Mangler
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: bit.h added support for managarm platform
OLD_API: defined(__OpenBSD__) || defined(__DragonFly__)
NEW_API: defined(__OpenBSD__) || defined(__DragonFly__) || defined(__managarm__)
GREP_PATTERNS: __managarm__, bit.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SliceAnalysis getBackwardSlice now returns LogicalResult
OLD_API: void getBackwardSlice(Operation *op, SetVector<Operation *> *backwardSlice, ...)
NEW_API: LogicalResult getBackwardSlice(Operation *op, SetVector<Operation *> *backwardSlice, ...)
GREP_PATTERNS: getBackwardSlice, SliceAnalysis, LogicalResult
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMCommon Pattern getStridedElementPtr signature changed
OLD_API: Value getStridedElementPtr(Location loc, MemRefType type, Value memRefDesc, ValueRange indices, ...)
NEW_API: Value getStridedElementPtr(ConversionPatternRewriter &rewriter, Location loc, MemRefType type, Value memRefDesc, ValueRange indices, ...)
GREP_PATTERNS: getStridedElementPtr, LLVMCommon, ConversionPatternRewriter
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Bufferization foldToMemrefToTensorPair renamed to foldToBufferToTensorPair
OLD_API: LogicalResult foldToMemrefToTensorPair(RewriterBase &rewriter, ...)
NEW_API: LogicalResult foldToBufferToTensorPair(RewriterBase &rewriter, ...)
GREP_PATTERNS: foldToMemrefToTensorPair, foldToBufferToTensorPair, Bufferization
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Func dialect pass declaration macro changed
OLD_API: #define GEN_PASS_DECL
NEW_API: #define GEN_PASS_DECL_DUPLICATEFUNCTIONELIMINATIONPASS
GREP_PATTERNS: GEN_PASS_DECL, DuplicateFunctionElimination, Func
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPU dialect added verifyTarget method to CompilationAttrInterfaces
OLD_API: (no verifyTarget)
NEW_API: }], "::mlir::LogicalResult", "verifyTarget", (ins "::mlir::Operation *":$module)>
GREP_PATTERNS: verifyTarget, CompilationAttrInterfaces, GPU
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPU Transforms added populateGpuPromoteShuffleToAMDGPUPatterns
OLD_API: (no populateGpuPromoteShuffleToAMDGPUPatterns)
NEW_API: void populateGpuPromoteShuffleToAMDGPUPatterns(RewritePatternSet &patterns);
GREP_PATTERNS: populateGpuPromoteShuffleToAMDGPUPatterns, GPU, Transforms
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR CMakeLists.txt added NVVMRequiresSMTraits generation
OLD_API: (no NVVMRequiresSMTraits generation)
NEW_API: set(LLVM_TARGET_DEFINITIONS NVVMRequiresSMTraits.td) mlir_tablegen(NVVMRequiresSMTraits.h.inc -gen-op-interface-decls) mlir_tablegen(NVVMRequiresSMTraits.cpp.inc -gen-op-interface-defs)
GREP_PATTERNS: NVVMRequiresSMTraits, CMakeLists.txt, LLVMIR
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM dialect added NVVMRequiresSMTraits header and trait classes
OLD_API: (no NVVMRequiresSMTraits)
NEW_API: #include "mlir/Dialect/LLVMIR/NVVMRequiresSMTraits.h" struct NVVMCheckSMVersion class NVVMRequiresSM<int MinVersion>
GREP_PATTERNS: NVVMRequiresSMTraits, NVVMCheckSMVersion, NVVMRequiresSM
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM NVVMOps.td added byte mask parameter to cp.async.bulk.global.shared.cta
OLD_API: Optional<I64>:$l2CacheHint);
NEW_API: Optional<I64>:$l2CacheHint, Optional<I16>:$byteMask);
GREP_PATTERNS: cp.async.bulk.global.shared.cta, byteMask, NVVMOps
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM NVVMOps.td added getIntrinsicIDAndArgs static method
OLD_API: (no getIntrinsicIDAndArgs)
NEW_API: static mlir::NVVM::IDArgPair getIntrinsicIDAndArgs(Operation &op, LLVM::ModuleTranslation &mt, ...)
GREP_PATTERNS: getIntrinsicIDAndArgs, CpAsyncBulkSharedCTAToGlobalOp, NVVM
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM NVVMOps.td added DotAccumulate4WayType enum and getIntrinsicID
OLD_API: (no DotAccumulate4WayType)
NEW_API: def DotAccumulate4WayType : I32EnumAttr<...> static llvm::Intrinsic::ID getIntrinsicID(...)
GREP_PATTERNS: DotAccumulate4WayType, getIntrinsicID, NVVM
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM NVVMOps.td added verifyTarget method
OLD_API: (no verifyTarget)
NEW_API: LogicalResult verifyTarget(Operation *gpuModule);
GREP_PATTERNS: verifyTarget, NVVMOps, NVVM
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR LegalizeForExport pass declaration macro changed
OLD_API: #define GEN_PASS_DECL_LLVMLEGALIZEFOREXPORT
NEW_API: #define GEN_PASS_DECL_LLVMLEGALIZEFOREXPORTPASS
GREP_PATTERNS: GEN_PASS_DECL_LLVMLEGALIZEFOREXPORT, LegalizeForExport
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR OptimizeForNVVM pass moved to LLVM namespace and renamed
OLD_API: namespace NVVM { #define GEN_PASS_DECL_NVVMOPTIMIZEFORTARGET
NEW_API: namespace LLVM { #define GEN_PASS_DECL_NVVMOPTIMIZEFORTARGETPASS
GREP_PATTERNS: GEN_PASS_DECL_NVVMOPTIMIZEFORTARGET, OptimizeForNVVM, LLVM
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR RequestCWrappers pass declaration macro changed
OLD_API: #define GEN_PASS_DECL_LLVMREQUESTCWRAPPERS
NEW_API: #define GEN_PASS_DECL_LLVMREQUESTCWRAPPERSPASS
GREP_PATTERNS: GEN_PASS_DECL_LLVMREQUESTCWRAPPERS, RequestCWrappers
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR Passes.td added LLVMLegalizeForExportPass and NVVMOptimizeForTargetPass
OLD_API: (no LLVMLegalizeForExportPass or NVVMOptimizeForTargetPass)
NEW_API: def LLVMLegalizeForExportPass : Pass<"llvm-legalize-for-export"> def NVVMOptimizeForTargetPass : Pass<"llvm-optimize-for-nvvm-target">
GREP_PATTERNS: LLVMLegalizeForExportPass, NVVMOptimizeForTargetPass, Passes.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ROCDL ROCDLOps.td refactored vector type definitions
OLD_API: def ROCDL_V2I16Type : FixedVectorOfLengthAndType<[2], [I16]>
NEW_API: class ROCDL_ConcreteVector<Type elem, int length> def ROCDL_V2I16Type : ROCDL_ConcreteVector<I16, 2>
GREP_PATTERNS: ROCDL_ConcreteVector, FixedVectorOfLengthAndType, ROCDLOps
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ROCDL ROCDLOps.td added ScaleArgInfo class for scale operations
OLD_API: (no ScaleArgInfo)
NEW_API: class ScaleArgInfo<TypeConstraint argTyVal, string typeName>
GREP_PATTERNS: ScaleArgInfo, ROCDLOps, scale
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg LinalgStructuredOps.td added BatchReduceMatmulOp with builders
OLD_API: (no BatchReduceMatmulOp)
NEW_API: buildBatchReduceMatmulOp(...) getIteratorTypesArray() regionBuilder() getDefaultIndexingMaps()
GREP_PATTERNS: BatchReduceMatmulOp, buildBatchReduceMatmulOp, LinalgStructuredOps
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRef MemRefOps.td added helper methods to view operations
OLD_API: (no getType or getViewSource)
NEW_API: MemRefType getType() Value getViewSource() SmallVector<OpFoldResult> getMixedOutputShape()
GREP_PATTERNS: getType, getViewSource, getMixedOutputShape, MemRefOps
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRef Transforms added FlattenMemrefsPass
OLD_API: (no FlattenMemrefsPass)
NEW_API: def FlattenMemrefsPass : Pass<"flatten-memref"> void populateFlattenMemrefsPatterns(RewritePatternSet &patterns);
GREP_PATTERNS: FlattenMemrefsPass, flatten-memref, MemRef
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC OpenACCOps.td renamed privatizations to privatizationRecipes
OLD_API: OptionalAttr<SymbolRefArrayAttr>:$privatizations
NEW_API: OptionalAttr<SymbolRefArrayAttr>:$privatizationRecipes
GREP_PATTERNS: privatizationRecipes, privatizations, OpenACC
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC OpenACCOps.td renamed firstprivatizations to firstprivatizationRecipes
OLD_API: OptionalAttr<SymbolRefArrayAttr>:$firstprivatizations
NEW_API: OptionalAttr<SymbolRefArrayAttr>:$firstprivatizationRecipes
GREP_PATTERNS: firstprivatizationRecipes, firstprivatizations, OpenACC
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC OpenACCOps.td added asyncOnly attribute
OLD_API: (no asyncOnly)
NEW_API: OptionalAttr<DeviceTypeArrayAttr>:$asyncOnly
GREP_PATTERNS: asyncOnly, OpenACC, OpenACCOps
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC OpenACCOps.td added addGangOperands and addEmptyGang methods
OLD_API: (no addGangOperands or addEmptyGang)
NEW_API: void addGangOperands(MLIRContext *, llvm::ArrayRef<DeviceType>, llvm::ArrayRef<GangArgType>, mlir::ValueRange) void addEmptyGang(MLIRContext *, llvm::ArrayRef<DeviceType>)
GREP_PATTERNS: addGangOperands, addEmptyGang, OpenACC
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenMP OpenMPOps.td added private_needs_barrier attribute
OLD_API: type($private_vars), $private_syms) attr-dict
NEW_API: type($private_vars), $private_syms, $private_needs_barrier) attr-dict
GREP_PATTERNS: private_needs_barrier, OpenMP, OpenMPOps
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenMP OpenMPOps.td added reduction_byref attribute
OLD_API: (no reduction_byref)
NEW_API: type($reduction_vars), $reduction_byref, $reduction_syms) attr-dict
GREP_PATTERNS: reduction_byref, OpenMP, OpenMPOps
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Polynomial dialect removed from CMakeLists.txt
OLD_API: add_subdirectory(Polynomial)
NEW_API: (removed)
GREP_PATTERNS: Polynomial, add_subdirectory, CMakeLists.txt
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Polynomial IR CMakeLists.txt removed
OLD_API: add_mlir_dialect(Polynomial polynomial) add_mlir_doc(...) set(LLVM_TARGET_DEFINITIONS PolynomialAttributes.td)
NEW_API: (file removed)
GREP_PATTERNS: Polynomial, CMakeLists.txt, IR
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Polynomial IR headers removed
OLD_API: #include "mlir/Dialect/Polynomial/IR/Polynomial.h" #include "mlir/Dialect/Polynomial/IR/PolynomialAttributes.h"
NEW_API: (headers removed)
GREP_PATTERNS: Polynomial.h, PolynomialAttributes.h, PolynomialDialect.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tensor Transforms added FoldTensorSubsetOpsPass
OLD_API: (no FoldTensorSubsetOpsPass)
NEW_API: def FoldTensorSubsetOpsPass : Pass<"fold-tensor-subset-ops">
GREP_PATTERNS: FoldTensorSubsetOpsPass, fold-tensor-subset-ops, Tensor
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tosa IR added stringifyTypeInfo method
OLD_API: (no stringifyTypeInfo)
NEW_API: static llvm::SmallString<7> stringifyTypeInfo(const TypeInfo &typeInfo);
GREP_PATTERNS: stringifyTypeInfo, TosaProfileCompliance
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Utils StaticValueUtils renamed isZeroIndex to isZeroInteger
OLD_API: bool isZeroIndex(OpFoldResult v);
NEW_API: bool isZeroInteger(OpFoldResult v);
GREP_PATTERNS: isZeroIndex, isZeroInteger, StaticValueUtils
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Utils StaticValueUtils added isOneInteger
OLD_API: (no isOneInteger)
NEW_API: bool isOneInteger(OpFoldResult v);
GREP_PATTERNS: isOneInteger, StaticValueUtils
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector VectorOps.td changed getDpsInitsMutable to return getBaseMutable
OLD_API: MutableOperandRange getDpsInitsMutable() { return getSourceMutable(); }
NEW_API: MutableOperandRange getDpsInitsMutable() { return getBaseMutable(); }
GREP_PATTERNS: getDpsInitsMutable, getBaseMutable, getSourceMutable, Vector
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: X86Vector X86Vector.td changed getIntrinsicOperands signature
OLD_API: SmallVector<Value> getIntrinsicOperands(::mlir::RewriterBase&, const LLVMTypeConverter&);
NEW_API: SmallVector<Value> getIntrinsicOperands(::mlir::ArrayRef<Value> operands, ...);
GREP_PATTERNS: getIntrinsicOperands, X86Vector, LLVMTypeConverter
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU XeGPUAttrs.td changed lane_layout and lane_data to int32_t arrays
OLD_API: AttrBuilder<(ins "llvm::ArrayRef<int>": $lane_layout, "llvm::ArrayRef<int>": $lane_data)
NEW_API: AttrBuilder<(ins "llvm::ArrayRef<int32_t>": $lane_layout, "llvm::ArrayRef<int32_t>": $lane_data)
GREP_PATTERNS: lane_layout, lane_data, int32_t, XeGPU
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU XeGPUAttrs.td added order parameter to LayoutAttr
OLD_API: (no order parameter)
NEW_API: AttrBuilder<(ins "llvm::ArrayRef<int32_t>": $lane_layout, "llvm::ArrayRef<int32_t>": $lane_data, "llvm::ArrayRef<int32_t>": $order)
GREP_PATTERNS: order, LayoutAttr, XeGPU
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU XeGPUAttrs.td added dropSgLayoutAndData and dropInstData methods
OLD_API: (no dropSgLayoutAndData or dropInstData)
NEW_API: LayoutAttr dropSgLayoutAndData() LayoutAttr dropInstData()
GREP_PATTERNS: dropSgLayoutAndData, dropInstData, LayoutAttr, XeGPU
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU Transforms added UnrollOptions and populateXeGPUUnrollPatterns
OLD_API: (no UnrollOptions)
NEW_API: struct UnrollOptions { FilterConstraintFnType filterConstraint; NativeShapeFnType nativeShape; UnrolledTypeFnType getUnrolledTypes; } void populateXeGPUUnrollPatterns(RewritePatternSet &patterns, const UnrollOptions &options);
GREP_PATTERNS: UnrollOptions, populateXeGPUUnrollPatterns, XeGPU
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR OpImplementation added parseSlash and parseOptionalSlash methods
OLD_API: (no parseSlash or parseOptionalSlash)
NEW_API: virtual ParseResult parseSlash() = 0; virtual ParseResult parseOptionalSlash() = 0;
GREP_PATTERNS: parseSlash, parseOptionalSlash, OpImplementation
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR Operation removed getTrailingObjects call in regions accessor
OLD_API: auto *regions = getTrailingObjects<Region>();
NEW_API: (implementation changed)
GREP_PATTERNS: getTrailingObjects, Region, Operation
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Interfaces FunctionInterfaces.td changed eraseResult return type
OLD_API: LogicalResult eraseResult(unsigned resultIndex)
NEW_API: ::llvm::LogicalResult eraseResult(unsigned resultIndex)
GREP_PATTERNS: eraseResult, FunctionInterfaces, LogicalResult
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Interfaces VectorInterfaces.td added getSource method
OLD_API: (no getSource)
NEW_API: ::mlir::Value getSource()
GREP_PATTERNS: getSource, VectorInterfaces
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tools PDLL AST Nodes changed getArguments and getAttributes return types
OLD_API: MutableArrayRef<Expr *> getArguments() ArrayRef<Expr *> getArguments() const MutableArrayRef<NamedAttributeDecl *> getAttributes() const
NEW_API: MutableArrayRef<Expr *> getArguments() { return getTrailingObjects(numArgs); } ArrayRef<Expr *> getArguments() const { return getTrailingObjects(numArgs); } ArrayRef<NamedAttributeDecl *> getAttributes() const
GREP_PATTERNS: getArguments, getAttributes, getTrailingObjects, PDLL
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: CMake config-ix.cmake added ICU and Iconv support checks
OLD_API: (no ICU or Iconv checks)
NEW_API: if (LLVM_ENABLE_ICU STREQUAL FORCE_ON AND LLVM_ENABLE_ICONV STREQUAL FORCE_ON) find_package(ICU REQUIRED COMPONENTS uc i18n) find_package(Iconv REQUIRED)
GREP_PATTERNS: LLVM_ENABLE_ICU, LLVM_ENABLE_ICONV, HAVE_ICU, HAVE_ICONV
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU GatherToLDSOp documentation updated
OLD_API: The `amdgpu.global_load` op is a wrapper around the `global_load_lds` instructions.
NEW_API: The `amdgpu.gather_to_lds` op is a wrapper around the `global_load_lds` instructions.
GREP_PATTERNS: GatherToLDSOp, gather_to_lds, AMDGPU
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU GatherToLDSOp documentation clarified padding behavior
OLD_API: Note: only enabled for gfx942 and later.
NEW_API: Note: only supported on gfx9 and gfx10.
GREP_PATTERNS: GatherToLDSOp, gfx942, gfx9, gfx10, AMDGPU
---