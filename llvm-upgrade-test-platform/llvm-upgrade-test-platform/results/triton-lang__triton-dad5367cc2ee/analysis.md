# LLVM Changelog Analysis
**From:** 2619c2ed584c
**To:** 0ea4fb92648b

## Breaking Changes

- **[llvm-adt]** STLExtras.h now uses ADL begin/end instead of std::begin/end
  - Old: `std::begin, std::end`
  - New: `adl_begin, adl_end`
  - Grep patterns: std::begin\(, std::end\(
- **[llvm-adt]** DenseSet, SetVector, SmallPtrSet, SmallSet, StringSet now have insert_range method
  - Old: `manual loop insertion`
  - New: `insert_range(Range &&R)`
  - Grep patterns: insert_range
- **[llvm-ir]** FastMathFlags constructor and all() method use AllFlagsMask instead of ~0U
  - Old: `FastMathFlags(unsigned F) with no initializer, all() returns Flags == ~0U`
  - New: `FastMathFlags(unsigned F) : Flags(F) {}, all() returns Flags == AllFlagsMask`
  - Grep patterns: FastMathFlags\(unsigned, all\(\)
- **[llvm-ir]** ilist_node isSentinel() now conditionally enabled with std::enable_if_t
  - Old: `bool isSentinel() const`
  - New: `std::enable_if_t<T::is_sentinel_tracking_explicit, bool> isSentinel() const`
  - Grep patterns: isSentinel\(\)
- **[llvm-support]** ELFAttributeParser refactored into base class with ELFCompactAttrParser and ELFExtendedAttrParser subclasses
  - Old: `ELFAttributeParser with concrete implementation`
  - New: `ELFAttributeParser (abstract base), ELFCompactAttrParser, ELFExtendedAttrParser`
  - Grep patterns: ELFAttributeParser, ELFCompactAttrParser, ELFExtendedAttrParser
- **[llvm-support]** ARMAttributeParser now inherits from ELFCompactAttrParser instead of ELFAttributeParser
  - Old: `class ARMAttributeParser : public ELFAttributeParser`
  - New: `class ARMAttributeParser : public ELFCompactAttrParser`
  - Grep patterns: ARMAttributeParser
- **[llvm-support]** CSKYAttributeParser now inherits from ELFCompactAttrParser instead of ELFAttributeParser
  - Old: `class CSKYAttributeParser : public ELFAttributeParser`
  - New: `class CSKYAttributeParser : public ELFCompactAttrParser`
  - Grep patterns: CSKYAttributeParser
- **[llvm-support]** HexagonAttributeParser now inherits from ELFCompactAttrParser instead of ELFAttributeParser
  - Old: `class HexagonAttributeParser : public ELFAttributeParser`
  - New: `class HexagonAttributeParser : public ELFCompactAttrParser`
  - Grep patterns: HexagonAttributeParser
- **[llvm-support]** MSP430AttributeParser now inherits from ELFCompactAttrParser instead of ELFAttributeParser
  - Old: `class MSP430AttributeParser : public ELFAttributeParser`
  - New: `class MSP430AttributeParser : public ELFCompactAttrParser`
  - Grep patterns: MSP430AttributeParser
- **[llvm-support]** RISCVAttributeParser now inherits from ELFCompactAttrParser instead of ELFAttributeParser
  - Old: `class RISCVAttributeParser : public ELFAttributeParser`
  - New: `class RISCVAttributeParser : public ELFCompactAttrParser`
  - Grep patterns: RISCVAttributeParser
- **[llvm-support]** CachedFileStream destructor now defaulted instead of virtual with commit logic
  - Old: `virtual ~CachedFileStream() with commit() method`
  - New: `virtual ~CachedFileStream() = default`
  - Grep patterns: CachedFileStream
- **[llvm-ir]** DiagnosticInfo remark methods now return decltype(auto) instead of StringRef
  - Old: `StringRef getMsg() const`
  - New: `decltype(auto) getMsg() const`
  - Grep patterns: getMsg\(\)
- **[mlir]** EmptyProperties now has operator== and operator!= defined
  - Old: `struct EmptyProperties {}`
  - New: `struct EmptyProperties { bool operator==(const EmptyProperties &) const { return true; } ... }`
  - Grep patterns: EmptyProperties
- **[mlir]** OperationSupport now has useProperties method for property management
  - Old: `no useProperties`
  - New: `void useProperties(T &newProperties)`
  - Grep patterns: useProperties
- **[mlir-bufferization]** Bufferization Passes.h now includes BufferizableOpInterface.h
  - Old: `separate includes`
  - New: `#include "mlir/Dialect/Bufferization/IR/BufferizableOpInterface.h"`
  - Grep patterns: BufferizableOpInterface
- **[mlir-amdgpu]** AMDGPU_ExtPackedFp8Op now supports vector results in addition to scalar
  - Old: `Results<(outs F32:$res)>`
  - New: `Results<(outs AnyTypeOf<[F32, FixedVectorOfLengthAndType<[2], [F32]>]>:$res)>`
  - Grep patterns: AMDGPU_ExtPackedFp8Op, ExtPackedFp8
- **[mlir-llvmir]** LLVM dialect now has module flags support with ModFlagBehavior enum
  - Old: `no module flags support`
  - New: `ModFlagBehaviorError, ModFlagBehaviorWarning, ModFlagBehaviorRequire, etc.`
  - Grep patterns: ModFlagBehavior, llvm.module.flags
- **[mlir-llvmir]** LLVM load/store ops now have optional dereferenceable attribute
  - Old: `no dereferenceable attribute`
  - New: `OptionalAttr<LLVM_DereferenceableAttr>:$dereferenceable`
  - Grep patterns: dereferenceable, LLVM_DereferenceableAttr
- **[mlir-openmp]** OpenMP ops refactored to use OperandRange for variable access instead of SmallVector
  - Old: `SmallVector<Value> getReductionVars(), unsigned numReductionBlockArgs()`
  - New: `OperandRange getReductionVars(), unsigned numMapBlockArgs()`
  - Grep patterns: getReductionVars, getPrivateVars, numReductionBlockArgs, numPrivateBlockArgs
- **[mlir-openmp]** OpenMP target ops now have numMapBlockArgs method instead of getNumVariableOperands
  - Old: `unsigned getNumVariableOperands(), Value getVariableOperand(unsigned i)`
  - New: `unsigned numMapBlockArgs()`
  - Grep patterns: getNumVariableOperands, getVariableOperand, numMapBlockArgs
- **[mlir-openmp]** OpenMP getKernelExecFlags now static method taking Operation* parameter
  - Old: `llvm::omp::OMPTgtExecModeFlags getKernelExecFlags()`
  - New: `static llvm::omp::OMPTgtExecModeFlags getKernelExecFlags(Operation *capturedOp)`
  - Grep patterns: getKernelExecFlags
- **[mlir-openmp]** BlockArgOpenMPOpInterface now has collectBlockArguments method
  - Old: `no collectBlockArguments`
  - New: `void collectBlockArguments(SmallVectorImpl<std::pair<Value, BlockArgument>> &pairs)`
  - Grep patterns: collectBlockArguments, BlockArgOpenMPOpInterface
- **[mlir-tosa]** TOSA quantized ops now use FailureOr<int64_t> getters instead of optional attributes
  - Old: `OptionalAttr<I32Attr>:$a_zp, OptionalAttr<I32Attr>:$b_zp`
  - New: `FailureOr<int64_t> getAZeroPoint(), FailureOr<int64_t> getBZeroPoint()`
  - Grep patterns: getAZeroPoint, getBZeroPoint, getInputZeroPoint, getOutputZeroPoint
- **[mlir-tosa]** TOSA profile compliance now returns LogicalResult instead of void
  - Old: `void populateProfileInfo(ValueRange operands, Value output)`
  - New: `LogicalResult populateProfileInfo(ValueRange operands, Value output)`
  - Grep patterns: populateProfileInfo, populateProfileInfoConv, populateProfileInfoDataLayout
- **[mlir-transform]** TransformInterfaces now has getLatestMatchFailureMessage and notifyMatchFailure updates
  - Old: `no getLatestMatchFailureMessage`
  - New: `std::string getLatestMatchFailureMessage(), notifyMatchFailure(Location loc, ...)`
  - Grep patterns: getLatestMatchFailureMessage, notifyMatchFailure
- **[mlir-vector]** VectorTransposeLowering patterns now in separate header
  - Old: `populateVectorTransposeLoweringPatterns in LoweringPatterns.h`
  - New: `populateVectorTransposeLoweringPatterns in VectorRewritePatterns.h`
  - Grep patterns: populateVectorTransposeLoweringPatterns, VectorRewritePatterns
- **[mlir-math]** Math populateXxxPatterns functions now take optional predicate parameter
  - Old: `void populateXxxPatterns(RewritePatternSet &patterns, llvm::function_ref<bool(StringRef)> predicate)`
  - New: `void populateXxxPatterns(RewritePatternSet &patterns, llvm::function_ref<bool(StringRef)> predicate, ...)`
  - Grep patterns: populateXxxPatterns
- **[mlir-dialects]** Conversion passes now use enum values for vector contract/transpose lowering options
  - Old: `string-based options`
  - New: `clEnumValN(VectorContractLowering::Dot, "dot", ...), clEnumValN(VectorTransposeLowering::EltWise, "eltwise", ...)`
  - Grep patterns: VectorContractLowering, VectorTransposeLowering
- **[mlir-lsp]** JSONTransport refactored with JSONTransportInput abstract base class
  - Old: `JSONTransport(FILE *in, raw_ostream &out, ...)`
  - New: `JSONTransport(std::unique_ptr<JSONTransportInput> in, raw_ostream &out, ...), JSONTransportInputOverFile`
  - Grep patterns: JSONTransport, JSONTransportInput, JSONTransportInputOverFile
- **[mlir-dialects]** DialectConversion now uses SmallVector<Value, 1> replacementValues instead of single Value
  - Old: `Value replacementValue`
  - New: `SmallVector<Value, 1> replacementValues, bool replacedWithValues() const`
  - Grep patterns: replacementValue, replacementValues, replacedWithValues
- **[mlir-dialects]** DialectConversion remapInput now takes ArrayRef<Value> instead of single Value
  - Old: `void remapInput(unsigned origInputNo, Value replacement)`
  - New: `void remapInput(unsigned origInputNo, ArrayRef<Value> replacements)`
  - Grep patterns: remapInput
- **[mlir-context]** MLIRContext now has disableThreadLocalStorage and enableThreadLocalStorage methods
  - Old: `no thread local storage control`
  - New: `void disableThreadLocalStorage(bool disable = true), void enableThreadLocalStorage(bool enable = true)`
  - Grep patterns: disableThreadLocalStorage, enableThreadLocalStorage
- **[mlir-dlti]** DLTI dialect now has getDefaultMemorySpaceIdentifier method
  - Old: `no getDefaultMemorySpaceIdentifier`
  - New: `StringAttr getDefaultMemorySpaceIdentifier(MLIRContext *context) const`
  - Grep patterns: getDefaultMemorySpaceIdentifier
- **[mlir-interfaces]** DataLayoutInterfaces now has getDefaultMemorySpace methods
  - Old: `no getDefaultMemorySpace`
  - New: `Attribute getDefaultMemorySpace(DataLayoutEntryInterface entry), Attribute getDefaultMemorySpace() const`
  - Grep patterns: getDefaultMemorySpace
- **[cmake]** FindPrefixFromConfig.cmake now uses REALPATH instead of PATH for get_filename_component
  - Old: `get_filename_component(${prefix_var} "${CMAKE_CURRENT_LIST_FILE}" PATH)`
  - New: `get_filename_component(${prefix_var} "${CMAKE_CURRENT_LIST_FILE}" REALPATH)`
  - Grep patterns: get_filename_component, REALPATH
- **[cmake]** HandleLLVMOptions.cmake now has LLVM_EXPERIMENTAL_KEY_INSTRUCTIONS option
  - Old: `no LLVM_EXPERIMENTAL_KEY_INSTRUCTIONS`
  - New: `if(LLVM_EXPERIMENTAL_KEY_INSTRUCTIONS) add_compile_definitions(EXPERIMENTAL_KEY_INSTRUCTIONS)`
  - Grep patterns: LLVM_EXPERIMENTAL_KEY_INSTRUCTIONS, EXPERIMENTAL_KEY_INSTRUCTIONS
- **[cmake]** HandleLLVMOptions.cmake now guards GNU LTO flag with LLVM_ENABLE_LTO check
  - Old: `if (CMAKE_CXX_COMPILER_ID STREQUAL "GNU")`
  - New: `if (CMAKE_CXX_COMPILER_ID STREQUAL "GNU" AND LLVM_ENABLE_LTO)`
  - Grep patterns: CMAKE_CXX_COMPILER_ID, LLVM_ENABLE_LTO

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: STLExtras.h now uses ADL begin/end instead of std::begin/end
OLD_API: std::begin, std::end
NEW_API: adl_begin, adl_end
GREP_PATTERNS: std::begin\(, std::end\(
---

CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: DenseSet, SetVector, SmallPtrSet, SmallSet, StringSet now have insert_range method
OLD_API: manual loop insertion
NEW_API: insert_range(Range &&R)
GREP_PATTERNS: insert_range
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: FastMathFlags constructor and all() method use AllFlagsMask instead of ~0U
OLD_API: FastMathFlags(unsigned F) with no initializer, all() returns Flags == ~0U
NEW_API: FastMathFlags(unsigned F) : Flags(F) {}, all() returns Flags == AllFlagsMask
GREP_PATTERNS: FastMathFlags\(unsigned, all\(\)
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: ilist_node isSentinel() now conditionally enabled with std::enable_if_t
OLD_API: bool isSentinel() const
NEW_API: std::enable_if_t<T::is_sentinel_tracking_explicit, bool> isSentinel() const
GREP_PATTERNS: isSentinel\(\)
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: ELFAttributeParser refactored into base class with ELFCompactAttrParser and ELFExtendedAttrParser subclasses
OLD_API: ELFAttributeParser with concrete implementation
NEW_API: ELFAttributeParser (abstract base), ELFCompactAttrParser, ELFExtendedAttrParser
GREP_PATTERNS: ELFAttributeParser, ELFCompactAttrParser, ELFExtendedAttrParser
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: ARMAttributeParser now inherits from ELFCompactAttrParser instead of ELFAttributeParser
OLD_API: class ARMAttributeParser : public ELFAttributeParser
NEW_API: class ARMAttributeParser : public ELFCompactAttrParser
GREP_PATTERNS: ARMAttributeParser
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: CSKYAttributeParser now inherits from ELFCompactAttrParser instead of ELFAttributeParser
OLD_API: class CSKYAttributeParser : public ELFAttributeParser
NEW_API: class CSKYAttributeParser : public ELFCompactAttrParser
GREP_PATTERNS: CSKYAttributeParser
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: HexagonAttributeParser now inherits from ELFCompactAttrParser instead of ELFAttributeParser
OLD_API: class HexagonAttributeParser : public ELFAttributeParser
NEW_API: class HexagonAttributeParser : public ELFCompactAttrParser
GREP_PATTERNS: HexagonAttributeParser
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: MSP430AttributeParser now inherits from ELFCompactAttrParser instead of ELFAttributeParser
OLD_API: class MSP430AttributeParser : public ELFAttributeParser
NEW_API: class MSP430AttributeParser : public ELFCompactAttrParser
GREP_PATTERNS: MSP430AttributeParser
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: RISCVAttributeParser now inherits from ELFCompactAttrParser instead of ELFAttributeParser
OLD_API: class RISCVAttributeParser : public ELFAttributeParser
NEW_API: class RISCVAttributeParser : public ELFCompactAttrParser
GREP_PATTERNS: RISCVAttributeParser
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: New AArch64AttributeParser class added inheriting from ELFExtendedAttrParser
OLD_API: no AArch64AttributeParser
NEW_API: class AArch64AttributeParser : public ELFExtendedAttrParser
GREP_PATTERNS: AArch64AttributeParser
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: LockFileManager refactored to inherit from AdvisoryLock with new API
OLD_API: LockFileManager with getState(), waitForUnlock(), unsafeRemoveLockFile()
NEW_API: LockFileManager : public AdvisoryLock with tryLock(), unsafeMaybeUnlock()
GREP_PATTERNS: LockFileManager, getState, waitForUnlock, unsafeRemoveLockFile
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: New AdvisoryLock abstract base class for file locking
OLD_API: no AdvisoryLock
NEW_API: class AdvisoryLock with virtual tryLock(), waitForUnlock(), unsafeMaybeUnlock()
GREP_PATTERNS: AdvisoryLock
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: CachedFileStream destructor now defaulted instead of virtual with commit logic
OLD_API: virtual ~CachedFileStream() with commit() method
NEW_API: virtual ~CachedFileStream() = default
GREP_PATTERNS: CachedFileStream
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: Timer::getNamedTimerGroup added for named timer group retrieval
OLD_API: no getNamedTimerGroup
NEW_API: static TimerGroup &getNamedTimerGroup(StringRef GroupName, StringRef GroupDescription)
GREP_PATTERNS: getNamedTimerGroup
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: ModuleSummaryIndex now has CfiFunctionIndex class with new API
OLD_API: CfiFunctionDefs/CfiFunctionDecls as simple containers
NEW_API: CfiFunctionIndex with guid_begin(), guid_end(), guids(), symbols() methods
GREP_PATTERNS: CfiFunctionIndex, CfiFunctionDefs, CfiFunctionDecls
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: DiagnosticInfo remark methods now return decltype(auto) instead of StringRef
OLD_API: StringRef getMsg() const
NEW_API: decltype(auto) getMsg() const
GREP_PATTERNS: getMsg\(\)
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: IRBuilder::CreateFMA added for fused multiply-add operations
OLD_API: no CreateFMA
NEW_API: Value *CreateFMA(Value *Factor1, Value *Factor2, Value *Summand, ...)
GREP_PATTERNS: CreateFMA
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Instruction::shouldLowerToTrap added for trap lowering decisions
OLD_API: no shouldLowerToTrap
NEW_API: bool shouldLowerToTrap(bool TrapUnreachable, bool NoTrapAfterNoreturn) const
GREP_PATTERNS: shouldLowerToTrap
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Intrinsics::getFnAttributes added for retrieving function attributes
OLD_API: no getFnAttributes
NEW_API: AttributeSet getFnAttributes(LLVMContext &C, ID id)
GREP_PATTERNS: getFnAttributes
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: EmptyProperties now has operator== and operator!= defined
OLD_API: struct EmptyProperties {}
NEW_API: struct EmptyProperties { bool operator==(const EmptyProperties &) const { return true; } ... }
GREP_PATTERNS: EmptyProperties
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OperationSupport now has useProperties method for property management
OLD_API: no useProperties
NEW_API: void useProperties(T &newProperties)
GREP_PATTERNS: useProperties
---

CATEGORY: breaking
COMPONENT: mlir-bufferization
SUMMARY: Bufferization Passes.h now includes BufferizableOpInterface.h
OLD_API: separate includes
NEW_API: #include "mlir/Dialect/Bufferization/IR/BufferizableOpInterface.h"
GREP_PATTERNS: BufferizableOpInterface
---

CATEGORY: breaking
COMPONENT: mlir-linalg
SUMMARY: New LinalgFoldIntoElementwisePass added
OLD_API: no LinalgFoldIntoElementwisePass
NEW_API: def LinalgFoldIntoElementwisePass : Pass<"linalg-fold-into-elementwise">
GREP_PATTERNS: LinalgFoldIntoElementwisePass, populateLinalgFoldIntoElementwisePatterns
---

CATEGORY: breaking
COMPONENT: mlir-amdgpu
SUMMARY: New AmdgpuTransferReadToLoadPass added
OLD_API: no AmdgpuTransferReadToLoadPass
NEW_API: def AmdgpuTransferReadToLoadPass : Pass<"amdgpu-transfer-read-to-load">
GREP_PATTERNS: AmdgpuTransferReadToLoadPass, populateAmdgpuTransferReadToLoadPatterns
---

CATEGORY: breaking
COMPONENT: mlir-amdgpu
SUMMARY: AMDGPU_ExtPackedFp8Op now supports vector results in addition to scalar
OLD_API: Results<(outs F32:$res)>
NEW_API: Results<(outs AnyTypeOf<[F32, FixedVectorOfLengthAndType<[2], [F32]>]>:$res)>
GREP_PATTERNS: AMDGPU_ExtPackedFp8Op, ExtPackedFp8
---

CATEGORY: breaking
COMPONENT: mlir-affine
SUMMARY: New getAffineAnalysisScope function added to AffineOps
OLD_API: no getAffineAnalysisScope
NEW_API: Region *getAffineAnalysisScope(Operation *op)
GREP_PATTERNS: getAffineAnalysisScope
---

CATEGORY: breaking
COMPONENT: mlir-ptr
SUMMARY: New Ptr dialect MemorySpaceInterfaces and related infrastructure added
OLD_API: no MemorySpaceInterfaces
NEW_API: MemorySpaceInterfaces.h, MemorySpaceInterfaces.td, MemorySpaceAttrInterfaces
GREP_PATTERNS: MemorySpaceInterfaces, MemorySpaceAttrInterfaces
---

CATEGORY: breaking
COMPONENT: mlir-llvmir
SUMMARY: LLVM dialect now has module flags support with ModFlagBehavior enum
OLD_API: no module flags support
NEW_API: ModFlagBehaviorError, ModFlagBehaviorWarning, ModFlagBehaviorRequire, etc.
GREP_PATTERNS: ModFlagBehavior, llvm.module.flags
---

CATEGORY: breaking
COMPONENT: mlir-llvmir
SUMMARY: LLVM load/store ops now have optional dereferenceable attribute
OLD_API: no dereferenceable attribute
NEW_API: OptionalAttr<LLVM_DereferenceableAttr>:$dereferenceable
GREP_PATTERNS: dereferenceable, LLVM_DereferenceableAttr
---

CATEGORY: breaking
COMPONENT: mlir-llvmir
SUMMARY: New LLVM_DereferenceableCastOp class for dereferenceable casts
OLD_API: no LLVM_DereferenceableCastOp
NEW_API: class LLVM_DereferenceableCastOp<string mnemonic, string instName, ...>
GREP_PATTERNS: LLVM_DereferenceableCastOp
---

CATEGORY: breaking
COMPONENT: mlir-llvmir
SUMMARY: verifyDereferenceableOpInterface added for dereferenceable verification
OLD_API: no verifyDereferenceableOpInterface
NEW_API: LogicalResult verifyDereferenceableOpInterface(Operation *op)
GREP_PATTERNS: verifyDereferenceableOpInterface
---

CATEGORY: breaking
COMPONENT: mlir-openmp
SUMMARY: OpenMP ops refactored to use OperandRange for variable access instead of SmallVector
OLD_API: SmallVector<Value> getReductionVars(), unsigned numReductionBlockArgs()
NEW_API: OperandRange getReductionVars(), unsigned numMapBlockArgs()
GREP_PATTERNS: getReductionVars, getPrivateVars, numReductionBlockArgs, numPrivateBlockArgs
---

CATEGORY: breaking
COMPONENT: mlir-openmp
SUMMARY: OpenMP target ops now have numMapBlockArgs method instead of getNumVariableOperands
OLD_API: unsigned getNumVariableOperands(), Value getVariableOperand(unsigned i)
NEW_API: unsigned numMapBlockArgs()
GREP_PATTERNS: getNumVariableOperands, getVariableOperand, numMapBlockArgs
---

CATEGORY: breaking
COMPONENT: mlir-openmp
SUMMARY: OpenMP getKernelExecFlags now static method taking Operation* parameter
OLD_API: llvm::omp::OMPTgtExecModeFlags getKernelExecFlags()
NEW_API: static llvm::omp::OMPTgtExecModeFlags getKernelExecFlags(Operation *capturedOp)
GREP_PATTERNS: getKernelExecFlags
---

CATEGORY: breaking
COMPONENT: mlir-openmp
SUMMARY: BlockArgOpenMPOpInterface now has collectBlockArguments method
OLD_API: no collectBlockArguments
NEW_API: void collectBlockArguments(SmallVectorImpl<std::pair<Value, BlockArgument>> &pairs)
GREP_PATTERNS: collectBlockArguments, BlockArgOpenMPOpInterface
---

CATEGORY: breaking
COMPONENT: mlir-tosa
SUMMARY: TOSA quantized ops now use FailureOr<int64_t> getters instead of optional attributes
OLD_API: OptionalAttr<I32Attr>:$a_zp, OptionalAttr<I32Attr>:$b_zp
NEW_API: FailureOr<int64_t> getAZeroPoint(), FailureOr<int64_t> getBZeroPoint()
GREP_PATTERNS: getAZeroPoint, getBZeroPoint, getInputZeroPoint, getOutputZeroPoint
---

CATEGORY: breaking
COMPONENT: mlir-tosa
SUMMARY: TOSA profile compliance now returns LogicalResult instead of void
OLD_API: void populateProfileInfo(ValueRange operands, Value output)
NEW_API: LogicalResult populateProfileInfo(ValueRange operands, Value output)
GREP_PATTERNS: populateProfileInfo, populateProfileInfoConv, populateProfileInfoDataLayout
---

CATEGORY: breaking
COMPONENT: mlir-transform
SUMMARY: TransformInterfaces now has getLatestMatchFailureMessage and notifyMatchFailure updates
OLD_API: no getLatestMatchFailureMessage
NEW_API: std::string getLatestMatchFailureMessage(), notifyMatchFailure(Location loc, ...)
GREP_PATTERNS: getLatestMatchFailureMessage, notifyMatchFailure
---

CATEGORY: breaking
COMPONENT: mlir-vector
SUMMARY: VectorTransposeLowering patterns now in separate header
OLD_API: populateVectorTransposeLoweringPatterns in LoweringPatterns.h
NEW_API: populateVectorTransposeLoweringPatterns in VectorRewritePatterns.h
GREP_PATTERNS: populateVectorTransposeLoweringPatterns, VectorRewritePatterns
---

CATEGORY: breaking
COMPONENT: mlir-math
SUMMARY: Math populateXxxPatterns functions now take optional predicate parameter
OLD_API: void populateXxxPatterns(RewritePatternSet &patterns, llvm::function_ref<bool(StringRef)> predicate)
NEW_API: void populateXxxPatterns(RewritePatternSet &patterns, llvm::function_ref<bool(StringRef)> predicate, ...)
GREP_PATTERNS: populateXxxPatterns
---

CATEGORY: breaking
COMPONENT: mlir-dialects
SUMMARY: Conversion passes now use enum values for vector contract/transpose lowering options
OLD_API: string-based options
NEW_API: clEnumValN(VectorContractLowering::Dot, "dot", ...), clEnumValN(VectorTransposeLowering::EltWise, "eltwise", ...)
GREP_PATTERNS: VectorContractLowering, VectorTransposeLowering
---

CATEGORY: breaking
COMPONENT: mlir-lsp
SUMMARY: JSONTransport refactored with JSONTransportInput abstract base class
OLD_API: JSONTransport(FILE *in, raw_ostream &out, ...)
NEW_API: JSONTransport(std::unique_ptr<JSONTransportInput> in, raw_ostream &out, ...), JSONTransportInputOverFile
GREP_PATTERNS: JSONTransport, JSONTransportInput, JSONTransportInputOverFile
---

CATEGORY: breaking
COMPONENT: mlir-dialects
SUMMARY: DialectConversion now uses SmallVector<Value, 1> replacementValues instead of single Value
OLD_API: Value replacementValue
NEW_API: SmallVector<Value, 1> replacementValues, bool replacedWithValues() const
GREP_PATTERNS: replacementValue, replacementValues, replacedWithValues
---

CATEGORY: breaking
COMPONENT: mlir-dialects
SUMMARY: DialectConversion remapInput now takes ArrayRef<Value> instead of single Value
OLD_API: void remapInput(unsigned origInputNo, Value replacement)
NEW_API: void remapInput(unsigned origInputNo, ArrayRef<Value> replacements)
GREP_PATTERNS: remapInput
---

CATEGORY: breaking
COMPONENT: mlir-transforms
SUMMARY: New moveOperationDependencies and moveValueDefinitions functions in RegionUtils
OLD_API: no moveOperationDependencies, no moveValueDefinitions
NEW_API: LogicalResult moveOperationDependencies(...), LogicalResult moveValueDefinitions(...)
GREP_PATTERNS: moveOperationDependencies, moveValueDefinitions
---

CATEGORY: breaking
COMPONENT: mlir-context
SUMMARY: MLIRContext now has disableThreadLocalStorage and enableThreadLocalStorage methods
OLD_API: no thread local storage control
NEW_API: void disableThreadLocalStorage(bool disable = true), void enableThreadLocalStorage(bool enable = true)
GREP_PATTERNS: disableThreadLocalStorage, enableThreadLocalStorage
---

CATEGORY: breaking
COMPONENT: mlir-dlti
SUMMARY: DLTI dialect now has getDefaultMemorySpaceIdentifier method
OLD_API: no getDefaultMemorySpaceIdentifier
NEW_API: StringAttr getDefaultMemorySpaceIdentifier(MLIRContext *context) const
GREP_PATTERNS: getDefaultMemorySpaceIdentifier
---

CATEGORY: breaking
COMPONENT: mlir-interfaces
SUMMARY: DataLayoutInterfaces now has getDefaultMemorySpace methods
OLD_API: no getDefaultMemorySpace
NEW_API: Attribute getDefaultMemorySpace(DataLayoutEntryInterface entry), Attribute getDefaultMemorySpace() const
GREP_PATTERNS: getDefaultMemorySpace
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: FindPrefixFromConfig.cmake now uses REALPATH instead of PATH for get_filename_component
OLD_API: get_filename_component(${prefix_var} "${CMAKE_CURRENT_LIST_FILE}" PATH)
NEW_API: get_filename_component(${prefix_var} "${CMAKE_CURRENT_LIST_FILE}" REALPATH)
GREP_PATTERNS: get_filename_component, REALPATH
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: New FindLibcCommonUtils.cmake module for libc common utilities
OLD_API: no FindLibcCommonUtils.cmake
NEW_API: FindLibcCommonUtils.cmake with llvm-libc-common-utilities target
GREP_PATTERNS: FindLibcCommonUtils, llvm-libc-common-utilities
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: HandleLLVMOptions.cmake now has LLVM_EXPERIMENTAL_KEY_INSTRUCTIONS option
OLD_API: no LLVM_EXPERIMENTAL_KEY_INSTRUCTIONS
NEW_API: if(LLVM_EXPERIMENTAL_KEY_INSTRUCTIONS) add_compile_definitions(EXPERIMENTAL_KEY_INSTRUCTIONS)
GREP_PATTERNS: LLVM_EXPERIMENTAL_KEY_INSTRUCTIONS, EXPERIMENTAL_KEY_INSTRUCTIONS
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: HandleLLVMOptions.cmake now guards GNU LTO flag with LLVM_ENABLE_LTO check
OLD_API: if (CMAKE_CXX_COMPILER_ID STREQUAL "GNU")
NEW_API: if (CMAKE_CXX_COMPILER_ID STREQUAL "GNU" AND LLVM_ENABLE_LTO)
GREP_PATTERNS: CMAKE_CXX_COMPILER_ID, LLVM_ENABLE_LTO
---