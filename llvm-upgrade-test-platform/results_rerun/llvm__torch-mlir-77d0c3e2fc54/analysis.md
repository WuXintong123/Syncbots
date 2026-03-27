# LLVM Changelog Analysis
**From:** 41f65666f637
**To:** 7bfdaa51f155

## Breaking Changes

- **[llvm]** typedef to using alias conversion across ADT headers
  - Old: `typedef int32_t ExponentType`
  - New: `using ExponentType = int32_t`
  - Grep patterns: typedef.*ExponentType, typedef.*WordType, typedef.*BitWord
- **[llvm]** StringSet changed from StringMap<std::nullopt_t> to StringMap<EmptyStringSetTag>
  - Old: `StringMap<std::nullopt_t>`
  - New: `StringMap<EmptyStringSetTag>`
  - Grep patterns: StringMap.*nullopt_t, EmptyStringSetTag
- **[llvm]** DebugCounter API refactored from ID-based to CounterInfo pointer-based
  - Old: `DebugCounter::registerCounter(StringRef, StringRef) returns unsigned, shouldExecute(unsigned)`
  - New: `DebugCounter::registerCounter(CounterInfo*), shouldExecute(CounterInfo&)`
  - Grep patterns: registerCounter, shouldExecute, DebugCounter::CounterInfo, getCounterId
- **[llvm]** LEB128 encoding logic simplified
  - Old: `More = !((((Value == 0) && ((Byte & 0x40) == 0)) || ((Value == -1) && ((Byte & 0x40) != 0))))`
  - New: `More = Value != ((Byte & 0x40) ? -1 : 0)`
  - Grep patterns: LEB128, encodeULEB128, encodeSLEB128
- **[llvm]** APFloat::getExactInverse marked with LLVM_ABI
  - Old: `bool getExactInverse(APFloat *Inv) const`
  - New: `LLVM_ABI bool getExactInverse(APFloat *Inv) const`
  - Grep patterns: getExactInverse, APFloat.*LLVM_ABI
- **[llvm]** DIBasicType refactored with DataSizeInBits parameter
  - Old: `DIBasicType::getImpl(LLVMContext&, unsigned, uint32_t, unsigned, DIFlags, StorageType, bool)`
  - New: `DIBasicType::getImpl(LLVMContext&, unsigned, MDString*, Metadata*, uint32_t, unsigned, StorageType, bool)`
  - Grep patterns: DIBasicType::getImpl, DataSizeInBits, getNumExtraInhabitants
- **[llvm]** DIExpression BoundType extended with DIDerivedType
  - Old: `PointerUnion<ConstantInt*, DIVariable*, DIExpression*>`
  - New: `PointerUnion<ConstantInt*, DIVariable*, DIExpression*, DIDerivedType*>`
  - Grep patterns: DIExpression.*BoundType, PointerUnion.*DIDerivedType
- **[llvm]** DebugLoc refactored with DILocAndCoverageTracking and DbgLocOrigin
  - Old: `DebugLoc(const DILocation*), DebugLoc(const MDNode*)`
  - New: `DILocAndCoverageTracking inherits from DbgLocOrigin, DebugLoc wraps DILocAndCoverageTracking`
  - Grep patterns: DILocAndCoverageTracking, DbgLocOrigin, DebugLocKind
- **[llvm]** Constants AllocMarker changed from 4 to 5
  - Old: `constexpr static IntrusiveOperandsAllocMarker AllocMarker{4}`
  - New: `constexpr static IntrusiveOperandsAllocMarker AllocMarker{5}`
  - Grep patterns: AllocMarker.*4, IntrusiveOperandsAllocMarker
- **[llvm]** AutoConvert functions changed from const char* to Twine parameters
  - Old: `getzOSFileTag(const char*, int), needzOSConversion(const char*, int)`
  - New: `getzOSFileTag(const Twine&, int), needzOSConversion(const Twine&, int)`
  - Grep patterns: getzOSFileTag, needzOSConversion, AutoConvert
- **[llvm]** RuntimeLibcallsInfo refactored as analysis pass
  - Old: `RuntimeLibcallsInfo constructor with EABI, ABIName parameters`
  - New: `RuntimeLibcallsInfo(const Module&), invalidate(Module&, PreservedAnalyses&, ModuleAnalysisManager&)`
  - Grep patterns: RuntimeLibcallsInfo, getLibcallImpl, getLibcallCallingConv
- **[llvm]** AArch64 intrinsic classes extended with Attrs parameter
  - Old: `class AdvSIMD_1VectorArg_Intrinsic`
  - New: `class AdvSIMD_1VectorArg_Intrinsic<list<IntrinsicProperty> Attrs = []>`
  - Grep patterns: AdvSIMD_.*_Intrinsic, SVE.*_Intrinsic, Attrs.*=.*\[\]
- **[llvm]** AMDGPU WaveReduce intrinsic changed from llvm_anyint_ty to llvm_any_ty
  - Old: `class AMDGPUWaveReduce<LLVMType data_ty = llvm_anyint_ty>`
  - New: `class AMDGPUWaveReduce<LLVMType data_ty = llvm_any_ty>`
  - Grep patterns: AMDGPUWaveReduce, llvm_anyint_ty, llvm_any_ty
- **[llvm]** Hexagon intrinsic classes moved from HexagonDep.td to Hexagon.td
  - Old: `Hexagon_custom_v16i32v64i1_v16i32v16i32_Intrinsic in HexagonDep.td`
  - New: `Hexagon_custom_v16i32v64i1_v16i32v16i32_Intrinsic in Hexagon.td`
  - Grep patterns: Hexagon_custom, Hexagon_widenvec, HexagonDep.td
- **[llvm]** Mangler.h removed check for @$$h in name
  - Old: `(Name[0] == '?' && Name.find("@$$h") != StringRef::npos)`
  - New: `Removed or changed condition`
  - Grep patterns: @\$\$h, Mangler.h
- **[llvm]** SourceMgr constructor and setVirtualFileSystem marked LLVM_ABI
  - Old: `SourceMgr(), setVirtualFileSystem(IntrusiveRefCntPtr<vfs::FileSystem>)`
  - New: `LLVM_ABI SourceMgr(), LLVM_ABI void setVirtualFileSystem(...)`
  - Grep patterns: SourceMgr.*LLVM_ABI, setVirtualFileSystem.*LLVM_ABI
- **[llvm]** Casting.h extended with StaticCastFunc, DynCastFunc, CastFunc, etc.
  - Old: `No StaticCastTo, DynCastTo, CastTo, CastIfPresentTo, DynCastIfPresentTo`
  - New: `StaticCastFunc, DynCastFunc, CastFunc, CastIfPresentFunc, DynCastIfPresentFunc with constexpr instances`
  - Grep patterns: StaticCastFunc, DynCastFunc, CastFunc, StaticCastTo, DynCastTo
- **[llvm]** ConvertUTF.h changed from typedef enum to enum
  - Old: `typedef enum { ... } ConversionResult`
  - New: `enum ConversionResult { ... }`
  - Grep patterns: ConversionResult, ConversionFlags, ConvertUTF
- **[llvm]** JSON.h Array methods return type changed from typename Array::iterator to Array::iterator
  - Old: `inline typename Array::iterator Array::begin()`
  - New: `inline Array::iterator Array::begin()`
  - Grep patterns: Array::iterator, Array::begin, Array::end, Array::insert
- **[llvm]** Jobserver.h getInstance and resetForTesting marked LLVM_ABI_FOR_TEST
  - Old: `static JobserverClient* getInstance()`
  - New: `LLVM_ABI_FOR_TEST static JobserverClient* getInstance()`
  - Grep patterns: getInstance.*LLVM_ABI_FOR_TEST, resetForTesting.*LLVM_ABI_FOR_TEST
- **[llvm]** LSP Logging and Protocol functions marked LLVM_ABI_FOR_TEST
  - Old: `static void setLogLevel(Level), static void log(Level, const char*)`
  - New: `LLVM_ABI_FOR_TEST static void setLogLevel(Level), LLVM_ABI_FOR_TEST static void log(...)`
  - Grep patterns: setLogLevel.*LLVM_ABI_FOR_TEST, log.*LLVM_ABI_FOR_TEST, Protocol.*LLVM_ABI_FOR_TEST
- **[llvm]** LSP Transport methods marked LLVM_ABI_FOR_TEST
  - Old: `LogicalResult readDelimitedMessage(std::string&), void notify(StringRef, json::Value)`
  - New: `LLVM_ABI_FOR_TEST LogicalResult readDelimitedMessage(...), LLVM_ABI_FOR_TEST void notify(...)`
  - Grep patterns: readDelimitedMessage.*LLVM_ABI_FOR_TEST, notify.*LLVM_ABI_FOR_TEST, Transport
- **[llvm]** GlobPattern::longest_substr marked LLVM_ABI_FOR_TEST
  - Old: `StringRef longest_substr() const`
  - New: `LLVM_ABI_FOR_TEST StringRef longest_substr() const`
  - Grep patterns: longest_substr.*LLVM_ABI_FOR_TEST, GlobPattern
- **[llvm]** FormattedStream changeColor signature changed with default parameters
  - Old: `raw_ostream& changeColor(enum Colors Color, bool Bold, bool BG) override`
  - New: `raw_ostream& changeColor(enum Colors Color, bool Bold = false, bool BG = false) override`
  - Grep patterns: changeColor.*Bold.*false, FormattedStream
- **[mlir]** DenseAnalysis visitBlockTransfer signature changed
  - Old: `virtual void visitBlockTransfer(Block*, ProgramPoint*, Block*, const LatticeT&)`
  - New: `virtual void visitBlockTransfer(Block*, ProgramPoint*, Block*, const LatticeT&) with multiple overloads`
  - Grep patterns: visitBlockTransfer, DenseAnalysis, AbstractDenseForwardDataFlowAnalysis
- **[mlir]** SparseAnalysis meet method refactored
  - Old: `ChangeResult meet(const VT&)`
  - New: `ValueT newValue = ValueT::meet(value, rhs)`
  - Grep patterns: SparseAnalysis, ValueT::meet
- **[mlir]** ArithCommon AttrToLLVMConverter refactored with getPropAttr
  - Old: `LLVM::IntegerOverflowFlags getOverflowFlags() const`
  - New: `Attribute getPropAttr() const, IntegerOverflowFlagsAttr, llvmFlagAttr`
  - Grep patterns: getPropAttr, IntegerOverflowFlagsAttr, getOverflowFlags
- **[mlir]** GPUToNVVM convertMMAToLLVMType return type changed
  - Old: `LLVM::LLVMStructType convertMMAToLLVMType(gpu::MMAMatrixType)`
  - New: `Type convertMMAToLLVMType(gpu::MMAMatrixType)`
  - Grep patterns: convertMMAToLLVMType, GPUToNVVM
- **[mlir]** LLVMCommon Pattern oneToOneRewrite signature changed
  - Old: `LogicalResult oneToOneRewrite(Operation*, StringRef, ValueRange, ArrayRef<NamedAttribute>, ...)`
  - New: `LogicalResult oneToOneRewrite(Operation*, StringRef, ArrayRef<NamedAttribute>, ...)`
  - Grep patterns: oneToOneRewrite, LLVMCommon.*Pattern
- **[mlir]** LLVMCommon VectorPattern vectorOneToOneRewrite signature changed
  - Old: `LogicalResult vectorOneToOneRewrite(Operation*, StringRef, ValueRange, ArrayRef<NamedAttribute>, ...)`
  - New: `LogicalResult vectorOneToOneRewrite(Operation*, StringRef, ArrayRef<NamedAttribute>, ...)`
  - Grep patterns: vectorOneToOneRewrite, VectorPattern
- **[mlir]** Conversion Passes.h includes ArithToAPFloat
  - Old: `No ArithToAPFloat include`
  - New: `#include "mlir/Conversion/ArithToAPFloat/ArithToAPFloat.h"`
  - Grep patterns: Conversion/Passes.h, ArithToAPFloat
- **[mlir]** Bufferization BufferizableOpInterface.td changed ArrayRef syntax
  - Old: `"ArrayRef<OpOperand *>":$opOperands`
  - New: `"::llvm::ArrayRef<::mlir::OpOperand *>":$opOperands`
  - Grep patterns: BufferizableOpInterface.td, ArrayRef.*OpOperand
- **[mlir]** GPU dialect SparseDnTensorHandleType and SparseSpMatHandleType refactored
  - Old: `using Base = typename Type::TypeBase<SparseDnTensorHandleType, Type, ...>::Base`
  - New: `using Base = Type::TypeBase<SparseDnTensorHandleType, Type, ...>::Base`
  - Grep patterns: SparseDnTensorHandleType, SparseSpMatHandleType, SparseSpGEMMOpHandleType
- **[mlir]** LLVMIR CMakeLists.txt changed NVVMOps documentation generation
  - Old: `add_mlir_doc(NVVMOps NVVMDialect Dialects/ -gen-dialect-doc -dialect=nvvm)`
  - New: `add_mlir_doc(NVVMOps NVVMOps Dialects/ -gen-op-doc)`
  - Grep patterns: NVVMOps.*NVVMDialect, NVVMOps.*-gen-op-doc
- **[mlir]** MemRef MemRefOps.td changed alignment attribute syntax
  - Old: `ConfinedAttr<OptionalAttr<I64Attr>, ...>:$alignment`
  - New: `OptionalAttr<IntValidAlignment<I64Attr>>:$alignment`
  - Grep patterns: IntValidAlignment, MemRefOps.td
- **[mlir]** OpenACC OpenACCOps.td refactored with recipe attributes and data clause handling
  - Old: `No recipe attribute, no addPrivatization, no addFirstPrivatization, no addReduction`
  - New: `OptionalAttr<SymbolRefAttr>:$recipe, addPrivatization(MLIRContext*, PrivateOp), addFirstPrivatization(...), addReduction(...)`
  - Grep patterns: recipe.*SymbolRefAttr, addPrivatization, addFirstPrivatization, addReduction, OpenACCOps.td
- **[mlir]** OpenACC RoutineOp refactored with create method and device type methods
  - Old: `No create method, no addSeq, addVector, addWorker, addGang`
  - New: `static RoutineOp create(OpBuilder&, StringRef, SymbolRefAttr, bool), addSeq(MLIRContext*, ArrayRef<DeviceType>), addVector(...), addWorker(...), addGang(...)`
  - Grep patterns: RoutineOp::create, addSeq, addVector, addWorker, addGang

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: typedef to using alias conversion across ADT headers
OLD_API: typedef int32_t ExponentType
NEW_API: using ExponentType = int32_t
GREP_PATTERNS: typedef.*ExponentType, typedef.*WordType, typedef.*BitWord
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DenseMap refactored with new initialization and swap patterns
OLD_API: DenseMap::init(unsigned), DenseMap::grow(unsigned), DenseMap::swap(DenseMap&)
NEW_API: DenseMap(unsigned, ExactBucketCount), DenseMap::swapImpl(DenseMap&), DenseMap::moveFrom(DerivedT&)
GREP_PATTERNS: DenseMap::init, DenseMap::grow, DenseMap::swap, ExactBucketCount
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: StringSet changed from StringMap<std::nullopt_t> to StringMap<EmptyStringSetTag>
OLD_API: StringMap<std::nullopt_t>
NEW_API: StringMap<EmptyStringSetTag>
GREP_PATTERNS: StringMap.*nullopt_t, EmptyStringSetTag
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DebugCounter API refactored from ID-based to CounterInfo pointer-based
OLD_API: DebugCounter::registerCounter(StringRef, StringRef) returns unsigned, shouldExecute(unsigned)
NEW_API: DebugCounter::registerCounter(CounterInfo*), shouldExecute(CounterInfo&)
GREP_PATTERNS: registerCounter, shouldExecute, DebugCounter::CounterInfo, getCounterId
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: LEB128 encoding logic simplified
OLD_API: More = !((((Value == 0) && ((Byte & 0x40) == 0)) || ((Value == -1) && ((Byte & 0x40) != 0))))
NEW_API: More = Value != ((Byte & 0x40) ? -1 : 0)
GREP_PATTERNS: LEB128, encodeULEB128, encodeSLEB128
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APFloat::getExactInverse marked with LLVM_ABI
OLD_API: bool getExactInverse(APFloat *Inv) const
NEW_API: LLVM_ABI bool getExactInverse(APFloat *Inv) const
GREP_PATTERNS: getExactInverse, APFloat.*LLVM_ABI
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIBasicType refactored with DataSizeInBits parameter
OLD_API: DIBasicType::getImpl(LLVMContext&, unsigned, uint32_t, unsigned, DIFlags, StorageType, bool)
NEW_API: DIBasicType::getImpl(LLVMContext&, unsigned, MDString*, Metadata*, uint32_t, unsigned, StorageType, bool)
GREP_PATTERNS: DIBasicType::getImpl, DataSizeInBits, getNumExtraInhabitants
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIExpression BoundType extended with DIDerivedType
OLD_API: PointerUnion<ConstantInt*, DIVariable*, DIExpression*>
NEW_API: PointerUnion<ConstantInt*, DIVariable*, DIExpression*, DIDerivedType*>
GREP_PATTERNS: DIExpression.*BoundType, PointerUnion.*DIDerivedType
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DebugLoc refactored with DILocAndCoverageTracking and DbgLocOrigin
OLD_API: DebugLoc(const DILocation*), DebugLoc(const MDNode*)
NEW_API: DILocAndCoverageTracking inherits from DbgLocOrigin, DebugLoc wraps DILocAndCoverageTracking
GREP_PATTERNS: DILocAndCoverageTracking, DbgLocOrigin, DebugLocKind
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Constants AllocMarker changed from 4 to 5
OLD_API: constexpr static IntrusiveOperandsAllocMarker AllocMarker{4}
NEW_API: constexpr static IntrusiveOperandsAllocMarker AllocMarker{5}
GREP_PATTERNS: AllocMarker.*4, IntrusiveOperandsAllocMarker
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: SpecialCaseList refactored with new Matcher/Section classes
OLD_API: SpecialCaseList with RegexMatcher, GlobMatcher, Section nested classes
NEW_API: SpecialCaseList::Section with matchName(), fileIndex() methods
GREP_PATTERNS: SpecialCaseList::Section, RegexMatcher, GlobMatcher, matchName
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: AutoConvert functions changed from const char* to Twine parameters
OLD_API: getzOSFileTag(const char*, int), needzOSConversion(const char*, int)
NEW_API: getzOSFileTag(const Twine&, int), needzOSConversion(const Twine&, int)
GREP_PATTERNS: getzOSFileTag, needzOSConversion, AutoConvert
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: RuntimeLibcallsInfo refactored as analysis pass
OLD_API: RuntimeLibcallsInfo constructor with EABI, ABIName parameters
NEW_API: RuntimeLibcallsInfo(const Module&), invalidate(Module&, PreservedAnalyses&, ModuleAnalysisManager&)
GREP_PATTERNS: RuntimeLibcallsInfo, getLibcallImpl, getLibcallCallingConv
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Intrinsics API extended with hasPrettyPrintedArgs, printImmArg
OLD_API: Intrinsics without pretty-print support
NEW_API: hasPrettyPrintedArgs(ID), printImmArg(ID, unsigned, raw_ostream&)
GREP_PATTERNS: hasPrettyPrintedArgs, printImmArg, Intrinsics
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Intrinsics.td extended with IntrRead, IntrWrite, ArgInfo properties
OLD_API: Intrinsic definitions without memory location tracking
NEW_API: IntrRead<list>, IntrWrite<list>, ArgInfo<ArgIndex, list<ArgProperty>>
GREP_PATTERNS: IntrRead, IntrWrite, ArgInfo, IntrinsicMemoryLocation
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: AArch64 intrinsic classes extended with Attrs parameter
OLD_API: class AdvSIMD_1VectorArg_Intrinsic
NEW_API: class AdvSIMD_1VectorArg_Intrinsic<list<IntrinsicProperty> Attrs = []>
GREP_PATTERNS: AdvSIMD_.*_Intrinsic, SVE.*_Intrinsic, Attrs.*=.*\[\]
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: AMDGPU WaveReduce intrinsic changed from llvm_anyint_ty to llvm_any_ty
OLD_API: class AMDGPUWaveReduce<LLVMType data_ty = llvm_anyint_ty>
NEW_API: class AMDGPUWaveReduce<LLVMType data_ty = llvm_any_ty>
GREP_PATTERNS: AMDGPUWaveReduce, llvm_anyint_ty, llvm_any_ty
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Hexagon intrinsic classes moved from HexagonDep.td to Hexagon.td
OLD_API: Hexagon_custom_v16i32v64i1_v16i32v16i32_Intrinsic in HexagonDep.td
NEW_API: Hexagon_custom_v16i32v64i1_v16i32v16i32_Intrinsic in Hexagon.td
GREP_PATTERNS: Hexagon_custom, Hexagon_widenvec, HexagonDep.td
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: NVVM MMA block scale intrinsics added
OLD_API: No MMA_BLOCK_SCALE_NAME, MMA_SP_BLOCK_SCALE_NAME classes
NEW_API: MMA_BLOCK_SCALE_NAME, MMA_SP_BLOCK_SCALE_NAME, NVVM_MMA_BLOCK_SCALE, NVVM_MMA_SP_BLOCK_SCALE
GREP_PATTERNS: MMA_BLOCK_SCALE, MMA_SP_BLOCK_SCALE, Tcgen05
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: PowerPC VSX intrinsic class added
OLD_API: No PowerPC_VSX_WWW_Intrinsic class
NEW_API: class PowerPC_VSX_WWW_Intrinsic<string GCCIntSuffix>
GREP_PATTERNS: PowerPC_VSX_WWW_Intrinsic, IntrinsicsPowerPC.td
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: NVVMIntrinsicUtils header added with print functions
OLD_API: No NVVMIntrinsicUtils.h
NEW_API: printTcgen05MMAKind(raw_ostream&, const Constant*), printTcgen05CollectorUsageOp(raw_ostream&, const Constant*)
GREP_PATTERNS: NVVMIntrinsicUtils, printTcgen05
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Mangler.h removed check for @$$h in name
OLD_API: (Name[0] == '?' && Name.find("@$$h") != StringRef::npos)
NEW_API: Removed or changed condition
GREP_PATTERNS: @\$\$h, Mangler.h
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: SourceMgr constructor and setVirtualFileSystem marked LLVM_ABI
OLD_API: SourceMgr(), setVirtualFileSystem(IntrusiveRefCntPtr<vfs::FileSystem>)
NEW_API: LLVM_ABI SourceMgr(), LLVM_ABI void setVirtualFileSystem(...)
GREP_PATTERNS: SourceMgr.*LLVM_ABI, setVirtualFileSystem.*LLVM_ABI
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: BranchProbability extended with getBranchProbability, toDouble, pow
OLD_API: BranchProbability without static getBranchProbability(double)
NEW_API: static BranchProbability getBranchProbability(double), toDouble(), pow(unsigned)
GREP_PATTERNS: getBranchProbability.*double, toDouble, BranchProbability::pow
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Casting.h extended with StaticCastFunc, DynCastFunc, CastFunc, etc.
OLD_API: No StaticCastTo, DynCastTo, CastTo, CastIfPresentTo, DynCastIfPresentTo
NEW_API: StaticCastFunc, DynCastFunc, CastFunc, CastIfPresentFunc, DynCastIfPresentFunc with constexpr instances
GREP_PATTERNS: StaticCastFunc, DynCastFunc, CastFunc, StaticCastTo, DynCastTo
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ConvertUTF.h changed from typedef enum to enum
OLD_API: typedef enum { ... } ConversionResult
NEW_API: enum ConversionResult { ... }
GREP_PATTERNS: ConversionResult, ConversionFlags, ConvertUTF
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Hash.h added with KCFIHashAlgorithm enum and functions
OLD_API: No Hash.h with KCFI support
NEW_API: enum class KCFIHashAlgorithm, parseKCFIHashAlgorithm(), stringifyKCFIHashAlgorithm(), getKCFITypeID()
GREP_PATTERNS: KCFIHashAlgorithm, parseKCFIHashAlgorithm, getKCFITypeID
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: JSON.h Array methods return type changed from typename Array::iterator to Array::iterator
OLD_API: inline typename Array::iterator Array::begin()
NEW_API: inline Array::iterator Array::begin()
GREP_PATTERNS: Array::iterator, Array::begin, Array::end, Array::insert
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Jobserver.h getInstance and resetForTesting marked LLVM_ABI_FOR_TEST
OLD_API: static JobserverClient* getInstance()
NEW_API: LLVM_ABI_FOR_TEST static JobserverClient* getInstance()
GREP_PATTERNS: getInstance.*LLVM_ABI_FOR_TEST, resetForTesting.*LLVM_ABI_FOR_TEST
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: LSP Logging and Protocol functions marked LLVM_ABI_FOR_TEST
OLD_API: static void setLogLevel(Level), static void log(Level, const char*)
NEW_API: LLVM_ABI_FOR_TEST static void setLogLevel(Level), LLVM_ABI_FOR_TEST static void log(...)
GREP_PATTERNS: setLogLevel.*LLVM_ABI_FOR_TEST, log.*LLVM_ABI_FOR_TEST, Protocol.*LLVM_ABI_FOR_TEST
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: LSP Transport methods marked LLVM_ABI_FOR_TEST
OLD_API: LogicalResult readDelimitedMessage(std::string&), void notify(StringRef, json::Value)
NEW_API: LLVM_ABI_FOR_TEST LogicalResult readDelimitedMessage(...), LLVM_ABI_FOR_TEST void notify(...)
GREP_PATTERNS: readDelimitedMessage.*LLVM_ABI_FOR_TEST, notify.*LLVM_ABI_FOR_TEST, Transport
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: GlobPattern::longest_substr marked LLVM_ABI_FOR_TEST
OLD_API: StringRef longest_substr() const
NEW_API: LLVM_ABI_FOR_TEST StringRef longest_substr() const
GREP_PATTERNS: longest_substr.*LLVM_ABI_FOR_TEST, GlobPattern
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: FormattedStream changeColor signature changed with default parameters
OLD_API: raw_ostream& changeColor(enum Colors Color, bool Bold, bool BG) override
NEW_API: raw_ostream& changeColor(enum Colors Color, bool Bold = false, bool BG = false) override
GREP_PATTERNS: changeColor.*Bold.*false, FormattedStream
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DenseAnalysis visitBlockTransfer signature changed
OLD_API: virtual void visitBlockTransfer(Block*, ProgramPoint*, Block*, const LatticeT&)
NEW_API: virtual void visitBlockTransfer(Block*, ProgramPoint*, Block*, const LatticeT&) with multiple overloads
GREP_PATTERNS: visitBlockTransfer, DenseAnalysis, AbstractDenseForwardDataFlowAnalysis
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SparseAnalysis meet method refactored
OLD_API: ChangeResult meet(const VT&)
NEW_API: ValueT newValue = ValueT::meet(value, rhs)
GREP_PATTERNS: SparseAnalysis, meet, ValueT::meet
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IntegerRelation added constraint access methods
OLD_API: No atConstraint64, atConstraint, removeConstraint, pruneOrthogonalConstraints
NEW_API: inline int64_t atConstraint64(unsigned, unsigned), inline DynamicAPInt& atConstraint(unsigned, unsigned), void removeConstraint(unsigned), void pruneOrthogonalConstraints(unsigned)
GREP_PATTERNS: atConstraint64, atConstraint, removeConstraint, pruneOrthogonalConstraints
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ArithCommon AttrToLLVMConverter refactored with getPropAttr
OLD_API: LLVM::IntegerOverflowFlags getOverflowFlags() const
NEW_API: Attribute getPropAttr() const, IntegerOverflowFlagsAttr, llvmFlagAttr
GREP_PATTERNS: getPropAttr, IntegerOverflowFlagsAttr, getOverflowFlags
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ArithToAPFloat conversion pass header added
OLD_API: No ArithToAPFloat.h
NEW_API: mlir/Conversion/ArithToAPFloat/ArithToAPFloat.h with GEN_PASS_DECL_ARITHTOAPFLOATCONVERSIONPASS
GREP_PATTERNS: ArithToAPFloat, ARITHTOAPFLOAT
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPUToNVVM convertMMAToLLVMType return type changed
OLD_API: LLVM::LLVMStructType convertMMAToLLVMType(gpu::MMAMatrixType)
NEW_API: Type convertMMAToLLVMType(gpu::MMAMatrixType)
GREP_PATTERNS: convertMMAToLLVMType, GPUToNVVM
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMCommon Pattern oneToOneRewrite signature changed
OLD_API: LogicalResult oneToOneRewrite(Operation*, StringRef, ValueRange, ArrayRef<NamedAttribute>, ...)
NEW_API: LogicalResult oneToOneRewrite(Operation*, StringRef, ArrayRef<NamedAttribute>, ...)
GREP_PATTERNS: oneToOneRewrite, LLVMCommon.*Pattern
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMCommon VectorPattern vectorOneToOneRewrite signature changed
OLD_API: LogicalResult vectorOneToOneRewrite(Operation*, StringRef, ValueRange, ArrayRef<NamedAttribute>, ...)
NEW_API: LogicalResult vectorOneToOneRewrite(Operation*, StringRef, ArrayRef<NamedAttribute>, ...)
GREP_PATTERNS: vectorOneToOneRewrite, VectorPattern
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Conversion Passes.h includes ArithToAPFloat
OLD_API: No ArithToAPFloat include
NEW_API: #include "mlir/Conversion/ArithToAPFloat/ArithToAPFloat.h"
GREP_PATTERNS: Conversion/Passes.h, ArithToAPFloat
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU dialect added type printer/parser and TDM types
OLD_API: No useDefaultTypePrinterParser, no TDMBaseType, no TDMDescriptorType
NEW_API: let useDefaultTypePrinterParser = 1, AMDGPU_TDMBaseType, AMDGPU_TDMDescriptorType
GREP_PATTERNS: useDefaultTypePrinterParser, TDMBaseType, TDMDescriptorType, AMDGPU_Type
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Arith dialect added Arith_IntBinaryOpWithExactFlag class
OLD_API: No Arith_IntBinaryOpWithExactFlag
NEW_API: class Arith_IntBinaryOpWithExactFlag<string, list<Trait>>
GREP_PATTERNS: Arith_IntBinaryOpWithExactFlag, ArithOps.td
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Bufferization BufferizableOpInterface.td changed ArrayRef syntax
OLD_API: "ArrayRef<OpOperand *>":$opOperands
NEW_API: "::llvm::ArrayRef<::mlir::OpOperand *>":$opOperands
GREP_PATTERNS: BufferizableOpInterface.td, ArrayRef.*OpOperand
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Bufferization Passes.h added modifyPublicFunctions option
OLD_API: No modifyPublicFunctions option
NEW_API: bool modifyPublicFunctions = false
GREP_PATTERNS: modifyPublicFunctions, Bufferization.*Passes
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ControlFlow StructuralTypeConversions header added
OLD_API: No ControlFlow/Transforms/StructuralTypeConversions.h
NEW_API: populateCFStructuralTypeConversionsAndLegality, populateCFStructuralTypeConversions, populateCFStructuralTypeConversionTarget
GREP_PATTERNS: StructuralTypeConversions, populateCFStructural
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: EmitC dialect added hasSideEffects method
OLD_API: No hasSideEffects in EmitC ops
NEW_API: bool hasSideEffects()
GREP_PATTERNS: hasSideEffects, EmitC.td
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Func Utils added lookupFnDecl function
OLD_API: No lookupFnDecl
NEW_API: FailureOr<FuncOp> lookupFnDecl(SymbolOpInterface, StringRef, FunctionType)
GREP_PATTERNS: lookupFnDecl, Func.*Utils
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPU dialect SparseDnTensorHandleType and SparseSpMatHandleType refactored
OLD_API: using Base = typename Type::TypeBase<SparseDnTensorHandleType, Type, ...>::Base
NEW_API: using Base = Type::TypeBase<SparseDnTensorHandleType, Type, ...>::Base
GREP_PATTERNS: SparseDnTensorHandleType, SparseSpMatHandleType, SparseSpGEMMOpHandleType
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPU Pipelines Passes.h added allowPatternRollback option
OLD_API: No allowPatternRollback
NEW_API: llvm::cl::desc("Allow pattern rollback during dialect conversion")
GREP_PATTERNS: allowPatternRollback, GPU.*Pipelines
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR CMakeLists.txt changed NVVMOps documentation generation
OLD_API: add_mlir_doc(NVVMOps NVVMDialect Dialects/ -gen-dialect-doc -dialect=nvvm)
NEW_API: add_mlir_doc(NVVMOps NVVMOps Dialects/ -gen-op-doc)
GREP_PATTERNS: NVVMOps.*NVVMDialect, NVVMOps.*-gen-op-doc
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR FunctionCallUtils added lookupOrCreateApFloatPrintFn
OLD_API: No lookupOrCreateApFloatPrintFn
NEW_API: FailureOr<LLVM::LLVMFuncOp> lookupOrCreateApFloatPrintFn(OpBuilder&, Operation*, ...)
GREP_PATTERNS: lookupOrCreateApFloatPrintFn, FunctionCallUtils
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR LLVMIntrinsicOps.td added LLVM_CmpIntrOp class
OLD_API: No LLVM_CmpIntrOp
NEW_API: class LLVM_CmpIntrOp<string func>
GREP_PATTERNS: LLVM_CmpIntrOp, LLVMIntrinsicOps.td
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM NVVMOps.td extensively refactored with MBarrier and MMA operations
OLD_API: Various NVVM ops without getIntrinsicIDAndArgs, without Optional results
NEW_API: MBarrierInitOp, MBarrierInvalOp, MBarrierExpectTxOp, MBarrierCompleteTxOp, MBarrierArriveOp, etc. with getIntrinsicIDAndArgs
GREP_PATTERNS: MBarrier.*Op, getIntrinsicIDAndArgs, Tcgen05MMA, MmaSpOp
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ROCDL ROCDLOps.td refactored WMMA intrinsics and added tensor operations
OLD_API: class ROCDL_Wmma_IntrOp, no ROCDL_WMMA_IntrOp variants, no tensor load/store
NEW_API: ROCDL_WMMA_IntrOp, ROCDL_WMMA_Opsel_IntrOp, ROCDL_WMMA_IU_IntrOp, ROCDL_TrLoadOp, ROCDL_TensorLDSIntrOp
GREP_PATTERNS: ROCDL_WMMA_IntrOp, ROCDL_TrLoadOp, ROCDL_TensorLDSIntrOp, AddrKind
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg Utils added getPackInverseDestPerm overload and isaConvolutionOpOfType
OLD_API: SmallVector<int64_t> getPackInverseDestPerm(linalg::PackOp)
NEW_API: SmallVector<int64_t> getPackInverseDestPerm(linalg::PackOp, bool), bool isaConvolutionOpOfType(LinalgOp, SmallVector<int64_t>*, SmallVector<int64_t>*)
GREP_PATTERNS: getPackInverseDestPerm, isaConvolutionOpOfType, Linalg.*Utils
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRef dialect added AlignmentAttrInterface include
OLD_API: No AlignmentAttrInterface include
NEW_API: #include "mlir/Interfaces/AlignmentAttrInterface.h"
GREP_PATTERNS: AlignmentAttrInterface, MemRef.h
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRef MemRefOps.td changed alignment attribute syntax
OLD_API: ConfinedAttr<OptionalAttr<I64Attr>, ...>:$alignment
NEW_API: OptionalAttr<IntValidAlignment<I64Attr>>:$alignment
GREP_PATTERNS: IntValidAlignment, MemRefOps.td, alignment
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC Analysis OpenACCSupport.h added RecipeKind and validation methods
OLD_API: No RecipeKind enum, no isValidSymbolUse, no getRecipeName
NEW_API: enum class RecipeKind, isValidSymbolUse(Operation*, SymbolRefAttr, Operation**), getRecipeName(RecipeKind, Type, Value)
GREP_PATTERNS: RecipeKind, isValidSymbolUse, getRecipeName, OpenACCSupport
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC OpenACC.h added getRecipe, getSpecializedRoutineAttrName, isAccRoutine
OLD_API: No getRecipe, no getSpecializedRoutineAttrName, no isAccRoutine
NEW_API: mlir::SymbolRefAttr getRecipe(mlir::Operation*), getSpecializedRoutineAttrName(), isAccRoutine(mlir::Operation*)
GREP_PATTERNS: getRecipe, getSpecializedRoutineAttrName, isAccRoutine, OpenACC.h
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC OpenACCOps.td refactored with recipe attributes and data clause handling
OLD_API: No recipe attribute, no addPrivatization, no addFirstPrivatization, no addReduction
NEW_API: OptionalAttr<SymbolRefAttr>:$recipe, addPrivatization(MLIRContext*, PrivateOp), addFirstPrivatization(...), addReduction(...)
GREP_PATTERNS: recipe.*SymbolRefAttr, addPrivatization, addFirstPrivatization, addReduction, OpenACCOps.td
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC RoutineOp refactored with create method and device type methods
OLD_API: No create method, no addSeq, addVector, addWorker, addGang
NEW_API: static RoutineOp create(OpBuilder&, StringRef, SymbolRefAttr, bool), addSeq(MLIRContext*, ArrayRef<DeviceType>), addVector(...), addWorker(...), addGang(...)
GREP_PATTERNS: RoutineOp::create, addSeq, addVector, addWorker, addGang
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC OpenACCUtils.h added utility functions
OLD_API: No getRecipeName, getBaseEntity, isValidSymbolUse, getDominatingDataClauses
NEW_API: std::string getRecipeName(mlir::acc::RecipeKind, mlir::Type), mlir::Value getBaseEntity(mlir::Value), bool isValidSymbolUse(...), llvm::SmallVector<mlir::Value> getDominatingDataClauses(...)
GREP_PATTERNS: getRecipeName, getBaseEntity, isValidSymbolUse, getDominatingDataClauses, OpenACCUtils
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC Transforms Passes.h added includes for Arith, MemRef, OpenACC
OLD_API: No Arith, MemRef, OpenACC includes
NEW_API: #include "mlir/Dialect/Arith/IR/Arith.h", #include "mlir/Dialect/MemRef/IR/MemRef.h", #include "mlir/Dialect/OpenACC/OpenACC.h"
GREP_PATTERNS: Transforms/Passes.h, Arith.h, MemRef.h, OpenACC.h
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenMP OpenMPClauses.td added linear_var_types attribute
OLD_API: No linear_var_types
NEW_API: OptionalAttr<ArrayAttr>:$linear_var_types
GREP_PATTERNS: linear_var_types, OpenMPClauses.td
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenMP OpenMPOps.td added byref_element_type and getDataPtrPtrRegionArg
OLD_API: No byref_element_type, no getDataPtrPtrRegionArg
NEW_API: OptionalAttr<TypeAttr>:$byref_element_type, BlockArgument getDataPtrPtrRegionArg()
GREP_PATTERNS: byref_element_type, getDataPtrPtrRegionArg, OpenMPOps.td
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SCF SCFOps.td added getTiedBlockArgument method
OLD_API: No getTiedBlockArgument
NEW_API: BlockArgument getTiedBlockArgument(OpResult)
GREP_PATTERNS: getTiedBlockArgument, SCFOps.td
---