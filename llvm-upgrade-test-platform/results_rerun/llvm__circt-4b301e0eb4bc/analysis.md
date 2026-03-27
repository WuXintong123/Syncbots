# LLVM Changelog Analysis
**From:** e700f157026b
**To:** c2ddaaa4255c

## Breaking Changes

- **[llvm]** DenseMap grow method signature changed
  - Old: `void grow(unsigned AtLeast)`
  - New: `void grow(unsigned MinNumBuckets)`
  - Grep patterns: \.grow\(
- **[llvm]** DenseMap constructor now uses ExactBucketCount tag
  - Old: `DenseMap(unsigned NumBuckets)`
  - New: `DenseMap(unsigned NumBuckets, typename BaseT::ExactBucketCount)`
  - Grep patterns: DenseMap\(.*NumBuckets
- **[llvm]** SmallDenseMap swap method renamed to swapImpl
  - Old: `void swap(SmallDenseMap &RHS)`
  - New: `void swapImpl(SmallDenseMap &RHS)`
  - Grep patterns: SmallDenseMap.*swap
- **[llvm]** APFloat getExactInverse marked with LLVM_ABI
  - Old: `bool getExactInverse(APFloat *Inv) const`
  - New: `LLVM_ABI bool getExactInverse(APFloat *Inv) const`
  - Grep patterns: getExactInverse
- **[llvm]** BasicBlock validateInstrOrdering marked with LLVM_ABI_FOR_TEST
  - Old: `void validateInstrOrdering() const`
  - New: `LLVM_ABI_FOR_TEST void validateInstrOrdering() const`
  - Grep patterns: validateInstrOrdering
- **[llvm]** DebugInfo processVariable parameter changed to const
  - Old: `void processVariable(DILocalVariable *DVI)`
  - New: `void processVariable(const DILocalVariable *DVI)`
  - Grep patterns: processVariable
- **[llvm]** DebugInfo processImportedEntity parameter changed to const
  - Old: `void processImportedEntity(DIImportedEntity *Import)`
  - New: `void processImportedEntity(const DIImportedEntity *Import)`
  - Grep patterns: processImportedEntity
- **[llvm]** PatternMatch CommutativeBinaryIntrinsic refactored
  - Old: `m_Intrinsic_Ty template with match_combine_or`
  - New: `CommutativeBinaryIntrinsic_match struct`
  - Grep patterns: CommutativeBinaryIntrinsic, m_Intrinsic_Ty
- **[llvm]** ProfDataUtils getDisjunctionWeights made template
  - Old: `getDisjunctionWeights(const SmallVector<uint32_t, 2> &B1, const SmallVector<uint32_t, 2> &B2)`
  - New: `template getDisjunctionWeights(const SmallVector<T1, 2> &B1, const SmallVector<T2, 2> &B2)`
  - Grep patterns: getDisjunctionWeights
- **[llvm]** SystemLibraries header created with VectorLibrary enum
  - Old: `No SystemLibraries.h`
  - New: `llvm/IR/SystemLibraries.h with enum class VectorLibrary`
  - Grep patterns: SystemLibraries, VectorLibrary
- **[llvm]** Casting.h template parameter renamed From to To
  - Old: `StaticCastFunc<From>, CastFunc<From>, DynCastFunc<From>`
  - New: `StaticCastFunc<To>, CastFunc<To>, DynCastFunc<To>`
  - Grep patterns: StaticCastTo, CastTo, DynCastTo
- **[llvm]** FramePointerKind enum expanded with additional values
  - Old: `enum class FramePointerKind { None, NonLeaf, All, Reserved }`
  - New: `enum class FramePointerKind { ... (expanded) }`
  - Grep patterns: FramePointerKind
- **[llvm]** GlobPattern longest_substr marked with LLVM_ABI_FOR_TEST
  - Old: `StringRef longest_substr() const`
  - New: `LLVM_ABI_FOR_TEST StringRef longest_substr() const`
  - Grep patterns: longest_substr
- **[llvm]** Jobserver getInstance and resetForTesting marked with LLVM_ABI_FOR_TEST
  - Old: `static JobserverClient *getInstance()`
  - New: `LLVM_ABI_FOR_TEST static JobserverClient *getInstance()`
  - Grep patterns: getInstance, resetForTesting
- **[llvm]** LSP Logging setLogLevel and log marked with LLVM_ABI_FOR_TEST
  - Old: `static void setLogLevel(Level LogLevel)`
  - New: `LLVM_ABI_FOR_TEST static void setLogLevel(Level LogLevel)`
  - Grep patterns: setLogLevel, LSP.*log
- **[llvm]** LSP Transport methods marked with LLVM_ABI_FOR_TEST
  - Old: `LogicalResult readDelimitedMessage(std::string &Json)`
  - New: `LLVM_ABI_FOR_TEST LogicalResult readDelimitedMessage(std::string &Json)`
  - Grep patterns: readDelimitedMessage, readStandardMessage, Transport\.h
- **[llvm]** SpecialCaseList API refactored with Section class changes
  - Old: `Section struct with SectionMatcher, getLongestMatch, findMatcher`
  - New: `Section class with matchName, hasPrefix, SectionImpl pimpl`
  - Grep patterns: SpecialCaseList, Section, SectionMatcher
- **[llvm]** SpecialCaseList createInternal signature changed
  - Old: `bool createInternal(const MemoryBuffer *MB, std::string &Error, bool OrderBySize = false)`
  - New: `bool createInternal(const MemoryBuffer *MB, std::string &Error)`
  - Grep patterns: createInternal, OrderBySize
- **[llvm]** ThreadPool asyncEnqueue uses unique_function instead of std::function
  - Old: `virtual void asyncEnqueue(std::function<void()> Task, ...)`
  - New: `virtual void asyncEnqueue(llvm::unique_function<void()> Task, ...)`
  - Grep patterns: asyncEnqueue, unique_function
- **[llvm]** ThreadPool asyncImpl uses unique_function instead of std::function
  - Old: `std::shared_future<ResTy> asyncImpl(std::function<ResTy()> Task, ...)`
  - New: `std::shared_future<ResTy> asyncImpl(llvm::unique_function<ResTy()> Task, ...)`
  - Grep patterns: asyncImpl, unique_function
- **[llvm]** VirtualOutputBackends makeFilteringOutputBackend marked with LLVM_ABI
  - Old: `IntrusiveRefCntPtr<OutputBackend> makeFilteringOutputBackend(...)`
  - New: `LLVM_ABI IntrusiveRefCntPtr<OutputBackend> makeFilteringOutputBackend(...)`
  - Grep patterns: makeFilteringOutputBackend
- **[llvm]** VirtualOutputFile anchor and ID marked with LLVM_ABI
  - Old: `void anchor() override; static char ID`
  - New: `LLVM_ABI void anchor() override; LLVM_ABI static char ID`
  - Grep patterns: VirtualOutputFile, anchor
- **[llvm]** raw_ostream_proxy anchor marked with LLVM_ABI_FOR_TEST
  - Old: `void anchor() override`
  - New: `LLVM_ABI_FOR_TEST void anchor() override`
  - Grep patterns: raw_ostream_proxy, anchor
- **[mlir]** ArithToAPFloat conversion pass header created
  - Old: `No ArithToAPFloat.h`
  - New: `mlir/Conversion/ArithToAPFloat/ArithToAPFloat.h`
  - Grep patterns: ArithToAPFloat, ARITHTOAPFLOAT
- **[mlir]** BufferizableOpInterface bufferizesToElementwiseAccess parameter fully qualified
  - Old: `"ArrayRef<OpOperand *>":$opOperands`
  - New: `"::llvm::ArrayRef<::mlir::OpOperand *>":$opOperands`
  - Grep patterns: bufferizesToElementwiseAccess, opOperands
- **[mlir]** Bufferization AllocTensorOp reifyResultShapes method declared
  - Old: `DeclareOpInterfaceMethods<ReifyRankedShapedTypeOpInterface>`
  - New: `DeclareOpInterfaceMethods<ReifyRankedShapedTypeOpInterface, ["reifyResultShapes"]>`
  - Grep patterns: AllocTensorOp, reifyResultShapes
- **[mlir]** Bufferization MaterializeInDestinationOp reifyResultShapes method declared
  - Old: `DeclareOpInterfaceMethods<ReifyRankedShapedTypeOpInterface>`
  - New: `DeclareOpInterfaceMethods<ReifyRankedShapedTypeOpInterface, ["reifyResultShapes"]>`
  - Grep patterns: MaterializeInDestinationOp, reifyResultShapes
- **[mlir]** NVVM BarrierOp refactored with getIntrinsicIDAndArgs
  - Old: `BarrierOp with barrierId, numberOfThreads operands`
  - New: `BarrierOp with getIntrinsicIDAndArgs static method`
  - Grep patterns: BarrierOp, getIntrinsicIDAndArgs, reductionOp
- **[mlir]** NVVM BarrierOp cpSize type changed from LLVM_Type to I32
  - Old: `Optional<LLVM_Type>:$cpSize`
  - New: `Optional<I32>:$cpSize`
  - Grep patterns: cpSize, BarrierOp
- **[mlir]** Linalg Utils getPackInverseDestPerm signature changed
  - Old: `SmallVector<int64_t> getPackInverseDestPerm(linalg::PackOp packOp)`
  - New: `SmallVector<int64_t> getPackInverseDestPerm(linalg::PackOp packOp, ...)`
  - Grep patterns: getPackInverseDestPerm
- **[mlir]** MemRef IR includes AlignmentAttrInterface
  - Old: `No AlignmentAttrInterface include`
  - New: `#include "mlir/Interfaces/AlignmentAttrInterface.h"`
  - Grep patterns: AlignmentAttrInterface, MemRef\.h
- **[mlir]** MemRef alignment attribute changed to IntValidAlignment
  - Old: `ConfinedAttr<OptionalAttr<I64Attr>, ...>`
  - New: `OptionalAttr<IntValidAlignment<I64Attr>>:$alignment`
  - Grep patterns: IntValidAlignment
- **[mlir]** SPIRV IR includes AlignmentAttrInterface
  - Old: `No AlignmentAttrInterface include`
  - New: `#include "mlir/Interfaces/AlignmentAttrInterface.h"`
  - Grep patterns: AlignmentAttrInterface, SPIRVOps\.h
- **[mlir]** Shard Simplifications uses llvm::append_range
  - Old: `std::transform with std::back_inserter`
  - New: `llvm::append_range(operands, ...)`
  - Grep patterns: append_range, Simplifications\.h
- **[mlir]** Vector IR includes AlignmentAttrInterface
  - Old: `No AlignmentAttrInterface include`
  - New: `#include "mlir/Interfaces/AlignmentAttrInterface.h"`
  - Grep patterns: AlignmentAttrInterface, VectorOps\.h
- **[mlir]** Vector TransferReadOp alignment attribute changed to IntValidAlignment
  - Old: `OptionalAttr<IntValidAlignment<I64Attr>>: $alignment`
  - New: `OptionalAttr<IntValidAlignment<I64Attr>>:$alignment`
  - Grep patterns: TransferReadOp
- **[mlir]** Vector TransferReadOp result type changed
  - Old: `No result in TransferReadOp`
  - New: `Results<(outs Optional<AnyRankedTensor>:$result)>`
  - Grep patterns: TransferReadOp
- **[mlir]** Vector TransferReadOp getMemRefType renamed to getBaseType
  - Old: `MemRefType getMemRefType()`
  - New: `ShapedType getBaseType()`
  - Grep patterns: getMemRefType, getBaseType
- **[mlir]** XeGPU TransformOps subdirectory and files created
  - Old: `No XeGPU TransformOps`
  - New: `mlir/Dialect/XeGPU/TransformOps/ with CMakeLists.txt and .td files`
  - Grep patterns: XeGPU.*TransformOps
- **[mlir]** AlignmentAttrInterface created
  - Old: `No AlignmentAttrInterface`
  - New: `mlir/Interfaces/AlignmentAttrInterface.h and .td`
  - Grep patterns: AlignmentAttrInterface
- **[cmake]** AddLLVM export_executable_symbols handles ALIAS targets
  - Old: `No ALIAS target handling`
  - New: `Check ALIASED_TARGET property and continue with aliasee`
  - Grep patterns: ALIASED_TARGET, export_executable_symbols
- **[cmake]** AddLLVM add_unittest uses default_gtest if available
  - Old: `target_link_libraries uses llvm_gtest_main llvm_gtest`
  - New: `target_link_libraries uses default_gtest_main default_gtest if TARGET default_gtest`
  - Grep patterns: default_gtest, add_unittest
- **[cmake]** AddMLIRPython removes -Wall -Wextra -Wpedantic from compile options
  - Old: `-Wall -Wextra -Wpedantic in target_compile_options`
  - New: `Removed, adds -Wno-missing-field-initializers instead`
  - Grep patterns: Wextra, Wpedantic, AddMLIRPython

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DenseMap API refactored with new swap, grow, and initialization methods
OLD_API: DenseMap::moveFromOldBuckets
NEW_API: DenseMap::moveFrom
GREP_PATTERNS: moveFromOldBuckets, moveFrom
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DenseMap grow method signature changed
OLD_API: void grow(unsigned AtLeast)
NEW_API: void grow(unsigned MinNumBuckets)
GREP_PATTERNS: \.grow\(
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DenseMap constructor now uses ExactBucketCount tag
OLD_API: DenseMap(unsigned NumBuckets)
NEW_API: DenseMap(unsigned NumBuckets, typename BaseT::ExactBucketCount)
GREP_PATTERNS: DenseMap\(.*NumBuckets
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: SmallDenseMap swap method renamed to swapImpl
OLD_API: void swap(SmallDenseMap &RHS)
NEW_API: void swapImpl(SmallDenseMap &RHS)
GREP_PATTERNS: SmallDenseMap.*swap
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APFloat getExactInverse marked with LLVM_ABI
OLD_API: bool getExactInverse(APFloat *Inv) const
NEW_API: LLVM_ABI bool getExactInverse(APFloat *Inv) const
GREP_PATTERNS: getExactInverse
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: BasicBlock validateInstrOrdering marked with LLVM_ABI_FOR_TEST
OLD_API: void validateInstrOrdering() const
NEW_API: LLVM_ABI_FOR_TEST void validateInstrOrdering() const
GREP_PATTERNS: validateInstrOrdering
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DebugInfo processVariable parameter changed to const
OLD_API: void processVariable(DILocalVariable *DVI)
NEW_API: void processVariable(const DILocalVariable *DVI)
GREP_PATTERNS: processVariable
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DebugInfo processImportedEntity parameter changed to const
OLD_API: void processImportedEntity(DIImportedEntity *Import)
NEW_API: void processImportedEntity(const DIImportedEntity *Import)
GREP_PATTERNS: processImportedEntity
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: PatternMatch m_Instruction and m_UnOp/m_BinOp added for const Instruction
OLD_API: No const overloads for m_Instruction, m_UnOp, m_BinOp
NEW_API: inline bind_ty<const Instruction> m_Instruction(const Instruction *&I)
GREP_PATTERNS: m_Instruction, m_UnOp, m_BinOp
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: PatternMatch CommutativeBinaryIntrinsic refactored
OLD_API: m_Intrinsic_Ty template with match_combine_or
NEW_API: CommutativeBinaryIntrinsic_match struct
GREP_PATTERNS: CommutativeBinaryIntrinsic, m_Intrinsic_Ty
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ProfDataUtils fitWeights function added with LLVM_ABI
OLD_API: No fitWeights function
NEW_API: LLVM_ABI SmallVector<uint32_t> fitWeights(ArrayRef<uint64_t> Weights)
GREP_PATTERNS: fitWeights
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ProfDataUtils getDisjunctionWeights made template
OLD_API: getDisjunctionWeights(const SmallVector<uint32_t, 2> &B1, const SmallVector<uint32_t, 2> &B2)
NEW_API: template getDisjunctionWeights(const SmallVector<T1, 2> &B1, const SmallVector<T2, 2> &B2)
GREP_PATTERNS: getDisjunctionWeights
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: RuntimeLibcalls added SystemLibraries include and hasVectorMaskArgument
OLD_API: No hasVectorMaskArgument method
NEW_API: static bool hasVectorMaskArgument(RTLIB::LibcallImpl Impl)
GREP_PATTERNS: hasVectorMaskArgument, SystemLibraries
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: SystemLibraries header created with VectorLibrary enum
OLD_API: No SystemLibraries.h
NEW_API: llvm/IR/SystemLibraries.h with enum class VectorLibrary
GREP_PATTERNS: SystemLibraries, VectorLibrary
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Casting.h template parameter renamed From to To
OLD_API: StaticCastFunc<From>, CastFunc<From>, DynCastFunc<From>
NEW_API: StaticCastFunc<To>, CastFunc<To>, DynCastFunc<To>
GREP_PATTERNS: StaticCastTo, CastTo, DynCastTo
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: FramePointerKind enum expanded with additional values
OLD_API: enum class FramePointerKind { None, NonLeaf, All, Reserved }
NEW_API: enum class FramePointerKind { ... (expanded) }
GREP_PATTERNS: FramePointerKind
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: GlobPattern longest_substr marked with LLVM_ABI_FOR_TEST
OLD_API: StringRef longest_substr() const
NEW_API: LLVM_ABI_FOR_TEST StringRef longest_substr() const
GREP_PATTERNS: longest_substr
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Jobserver getInstance and resetForTesting marked with LLVM_ABI_FOR_TEST
OLD_API: static JobserverClient *getInstance()
NEW_API: LLVM_ABI_FOR_TEST static JobserverClient *getInstance()
GREP_PATTERNS: getInstance, resetForTesting
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: LSP Logging setLogLevel and log marked with LLVM_ABI_FOR_TEST
OLD_API: static void setLogLevel(Level LogLevel)
NEW_API: LLVM_ABI_FOR_TEST static void setLogLevel(Level LogLevel)
GREP_PATTERNS: setLogLevel, LSP.*log
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: LSP Protocol functions marked with LLVM_ABI_FOR_TEST
OLD_API: Various toJSON and fromJSON functions without LLVM_ABI_FOR_TEST
NEW_API: LLVM_ABI_FOR_TEST llvm::json::Value toJSON(...)
GREP_PATTERNS: toJSON, fromJSON, Protocol\.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: LSP Transport methods marked with LLVM_ABI_FOR_TEST
OLD_API: LogicalResult readDelimitedMessage(std::string &Json)
NEW_API: LLVM_ABI_FOR_TEST LogicalResult readDelimitedMessage(std::string &Json)
GREP_PATTERNS: readDelimitedMessage, readStandardMessage, Transport\.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: SpecialCaseList API refactored with Section class changes
OLD_API: Section struct with SectionMatcher, getLongestMatch, findMatcher
NEW_API: Section class with matchName, hasPrefix, SectionImpl pimpl
GREP_PATTERNS: SpecialCaseList, Section, SectionMatcher
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: SpecialCaseList createInternal signature changed
OLD_API: bool createInternal(const MemoryBuffer *MB, std::string &Error, bool OrderBySize = false)
NEW_API: bool createInternal(const MemoryBuffer *MB, std::string &Error)
GREP_PATTERNS: createInternal, OrderBySize
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ThreadPool asyncEnqueue uses unique_function instead of std::function
OLD_API: virtual void asyncEnqueue(std::function<void()> Task, ...)
NEW_API: virtual void asyncEnqueue(llvm::unique_function<void()> Task, ...)
GREP_PATTERNS: asyncEnqueue, unique_function
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ThreadPool asyncImpl uses unique_function instead of std::function
OLD_API: std::shared_future<ResTy> asyncImpl(std::function<ResTy()> Task, ...)
NEW_API: std::shared_future<ResTy> asyncImpl(llvm::unique_function<ResTy()> Task, ...)
GREP_PATTERNS: asyncImpl, unique_function
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: VirtualOutputBackends makeFilteringOutputBackend marked with LLVM_ABI
OLD_API: IntrusiveRefCntPtr<OutputBackend> makeFilteringOutputBackend(...)
NEW_API: LLVM_ABI IntrusiveRefCntPtr<OutputBackend> makeFilteringOutputBackend(...)
GREP_PATTERNS: makeFilteringOutputBackend
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: VirtualOutputFile anchor and ID marked with LLVM_ABI
OLD_API: void anchor() override; static char ID
NEW_API: LLVM_ABI void anchor() override; LLVM_ABI static char ID
GREP_PATTERNS: VirtualOutputFile, anchor, ID
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: raw_ostream_proxy anchor marked with LLVM_ABI_FOR_TEST
OLD_API: void anchor() override
NEW_API: LLVM_ABI_FOR_TEST void anchor() override
GREP_PATTERNS: raw_ostream_proxy, anchor
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ArithToAPFloat conversion pass header created
OLD_API: No ArithToAPFloat.h
NEW_API: mlir/Conversion/ArithToAPFloat/ArithToAPFloat.h
GREP_PATTERNS: ArithToAPFloat, ARITHTOAPFLOAT
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMCommon VectorPattern FailOnUnsupportedFP template parameter added
OLD_API: VectorPattern without FailOnUnsupportedFP
NEW_API: VectorPattern with bool FailOnUnsupportedFP = false
GREP_PATTERNS: VectorPattern, FailOnUnsupportedFP
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: BufferizableOpInterface bufferizesToElementwiseAccess parameter fully qualified
OLD_API: "ArrayRef<OpOperand *>":$opOperands
NEW_API: "::llvm::ArrayRef<::mlir::OpOperand *>":$opOperands
GREP_PATTERNS: bufferizesToElementwiseAccess, opOperands
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Bufferization AllocTensorOp reifyResultShapes method declared
OLD_API: DeclareOpInterfaceMethods<ReifyRankedShapedTypeOpInterface>
NEW_API: DeclareOpInterfaceMethods<ReifyRankedShapedTypeOpInterface, ["reifyResultShapes"]>
GREP_PATTERNS: AllocTensorOp, reifyResultShapes
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Bufferization MaterializeInDestinationOp reifyResultShapes method declared
OLD_API: DeclareOpInterfaceMethods<ReifyRankedShapedTypeOpInterface>
NEW_API: DeclareOpInterfaceMethods<ReifyRankedShapedTypeOpInterface, ["reifyResultShapes"]>
GREP_PATTERNS: MaterializeInDestinationOp, reifyResultShapes
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Bufferization Passes modifyPublicFunctions option added
OLD_API: No modifyPublicFunctions option
NEW_API: bool modifyPublicFunctions = false
GREP_PATTERNS: modifyPublicFunctions
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Func Utils lookupFnDecl function added
OLD_API: No lookupFnDecl
NEW_API: FailureOr<FuncOp> lookupFnDecl(SymbolOpInterface symTable, StringRef name, FunctionType funcT)
GREP_PATTERNS: lookupFnDecl
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR FunctionCallUtils lookupOrCreateApFloatPrintFn added
OLD_API: No lookupOrCreateApFloatPrintFn
NEW_API: FailureOr<LLVM::LLVMFuncOp> lookupOrCreateApFloatPrintFn(OpBuilder &b, Operation *moduleOp, ...)
GREP_PATTERNS: lookupOrCreateApFloatPrintFn
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR LLVMIntrinsicOps LLVM_CmpIntrOp class added
OLD_API: No LLVM_CmpIntrOp
NEW_API: class LLVM_CmpIntrOp<string func>
GREP_PATTERNS: LLVM_CmpIntrOp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM BarrierOp refactored with getIntrinsicIDAndArgs
OLD_API: BarrierOp with barrierId, numberOfThreads operands
NEW_API: BarrierOp with getIntrinsicIDAndArgs static method
GREP_PATTERNS: BarrierOp, getIntrinsicIDAndArgs, reductionOp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM BarrierOp cpSize type changed from LLVM_Type to I32
OLD_API: Optional<LLVM_Type>:$cpSize
NEW_API: Optional<I32>:$cpSize
GREP_PATTERNS: cpSize, BarrierOp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ROCDL WMMA intrinsics refactored with new class hierarchy
OLD_API: class ROCDL_Wmma_IntrOp<string mnemonic, list<int> overloadedOperands, ...>
NEW_API: class ROCDL_WMMA_IntrOp<string mnemonic, Type AB, Type CD>
GREP_PATTERNS: ROCDL_WMMA, ROCDL_Wmma_IntrOp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ROCDL TrLoadOp metadata classes added
OLD_API: No ROCDL_TrLoadOpMeta or AddrKind
NEW_API: class AddrKind, class ROCDL_TrLoadOpMeta, class ROCDL_TrLoadOp
GREP_PATTERNS: TrLoadOp, ROCDL_TrLoadOpMeta, AddrKind
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg Utils getPackInverseDestPerm signature changed
OLD_API: SmallVector<int64_t> getPackInverseDestPerm(linalg::PackOp packOp)
NEW_API: SmallVector<int64_t> getPackInverseDestPerm(linalg::PackOp packOp, ...)
GREP_PATTERNS: getPackInverseDestPerm
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg Utils isaConvolutionOpOfType function added
OLD_API: No isaConvolutionOpOfType
NEW_API: bool isaConvolutionOpOfType(LinalgOp op, SmallVector<int64_t> *dilations, SmallVector<int64_t> *strides)
GREP_PATTERNS: isaConvolutionOpOfType
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRef IR includes AlignmentAttrInterface
OLD_API: No AlignmentAttrInterface include
NEW_API: #include "mlir/Interfaces/AlignmentAttrInterface.h"
GREP_PATTERNS: AlignmentAttrInterface, MemRef\.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRef alignment attribute changed to IntValidAlignment
OLD_API: ConfinedAttr<OptionalAttr<I64Attr>, ...>
NEW_API: OptionalAttr<IntValidAlignment<I64Attr>>:$alignment
GREP_PATTERNS: alignment, IntValidAlignment
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC Analysis isValidSymbolUse interface added
OLD_API: No isValidSymbolUse in OpenACCSupport
NEW_API: virtual bool isValidSymbolUse(Operation *user, SymbolRefAttr symbol, Operation **definingOpPtr) = 0
GREP_PATTERNS: isValidSymbolUse, OpenACCSupport
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC Utils isValidSymbolUse function added
OLD_API: No isValidSymbolUse in OpenACCUtils
NEW_API: bool isValidSymbolUse(mlir::Operation *user, mlir::SymbolRefAttr symbol, mlir::Operation **definingOpPtr = nullptr)
GREP_PATTERNS: isValidSymbolUse, OpenACCUtils
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC Transforms Passes includes added
OLD_API: No Arith, MemRef, OpenACC includes
NEW_API: #include "mlir/Dialect/Arith/IR/Arith.h" and others
GREP_PATTERNS: OpenACC.*Passes\.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV IR includes AlignmentAttrInterface
OLD_API: No AlignmentAttrInterface include
NEW_API: #include "mlir/Interfaces/AlignmentAttrInterface.h"
GREP_PATTERNS: AlignmentAttrInterface, SPIRVOps\.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Shard Simplifications uses llvm::append_range
OLD_API: std::transform with std::back_inserter
NEW_API: llvm::append_range(operands, ...)
GREP_PATTERNS: append_range, Simplifications\.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector IR includes AlignmentAttrInterface
OLD_API: No AlignmentAttrInterface include
NEW_API: #include "mlir/Interfaces/AlignmentAttrInterface.h"
GREP_PATTERNS: AlignmentAttrInterface, VectorOps\.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector TransferReadOp alignment attribute changed to IntValidAlignment
OLD_API: OptionalAttr<IntValidAlignment<I64Attr>>: $alignment
NEW_API: OptionalAttr<IntValidAlignment<I64Attr>>:$alignment
GREP_PATTERNS: TransferReadOp, alignment
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector TransferReadOp result type changed
OLD_API: No result in TransferReadOp
NEW_API: Results<(outs Optional<AnyRankedTensor>:$result)>
GREP_PATTERNS: TransferReadOp, result
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector TransferReadOp getMemRefType renamed to getBaseType
OLD_API: MemRefType getMemRefType()
NEW_API: ShapedType getBaseType()
GREP_PATTERNS: getMemRefType, getBaseType
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector Utils createReadOrMaskedRead function added
OLD_API: No createReadOrMaskedRead
NEW_API: Value createReadOrMaskedRead(OpBuilder &builder, Location loc, Value source, const VectorType &vecToReadTy, ...)
GREP_PATTERNS: createReadOrMaskedRead
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU TransformOps subdirectory and files created
OLD_API: No XeGPU TransformOps
NEW_API: mlir/Dialect/XeGPU/TransformOps/ with CMakeLists.txt and .td files
GREP_PATTERNS: XeGPU.*TransformOps
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU Attrs DenseI32ArrayAttr builders added
OLD_API: No AttrBuilder for DenseI32ArrayAttr
NEW_API: AttrBuilder<(ins "llvm::ArrayRef<int32_t>": $inst_data), ...>
GREP_PATTERNS: DenseI32ArrayAttr, XeGPUAttrs
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR CommonAttrConstraints LocationAttr storage and return type added
OLD_API: No LocationAttr constraint
NEW_API: let storageType = [{ ::mlir::LocationAttr }]; let returnType = [{ ::mlir::Location }]
GREP_PATTERNS: LocationAttr, CommonAttrConstraints
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AlignmentAttrInterface created
OLD_API: No AlignmentAttrInterface
NEW_API: mlir/Interfaces/AlignmentAttrInterface.h and .td
GREP_PATTERNS: AlignmentAttrInterface
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: InferTypeOpInterface reifyShapeOfResult and reifyDimOfResult added
OLD_API: No reifyShapeOfResult or reifyDimOfResult
NEW_API: FailureOr<SmallVector<OpFoldResult>> reifyShapeOfResult(OpBuilder &b, Operation *op, int resultIndex)
GREP_PATTERNS: reifyShapeOfResult, reifyDimOfResult
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: mlir-opt MlirOptMain registerCLIOptions and parseCLIOptions added
OLD_API: No registerCLIOptions or parseCLIOptions
NEW_API: std::string registerCLIOptions(...); std::pair<std::string, std::string> parseCLIOptions(...)
GREP_PATTERNS: registerCLIOptions, parseCLIOptions
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: AddLLVM export_executable_symbols handles ALIAS targets
OLD_API: No ALIAS target handling
NEW_API: Check ALIASED_TARGET property and continue with aliasee
GREP_PATTERNS: ALIASED_TARGET, export_executable_symbols
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: AddLLVM add_unittest uses default_gtest if available
OLD_API: target_link_libraries uses llvm_gtest_main llvm_gtest
NEW_API: target_link_libraries uses default_gtest_main default_gtest if TARGET default_gtest
GREP_PATTERNS: default_gtest, add_unittest
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: AddMLIRPython removes -Wall -Wextra -Wpedantic from compile options
OLD_API: -Wall -Wextra -Wpedantic in target_compile_options
NEW_API: Removed, adds -Wno-missing-field-initializers instead
GREP_PATTERNS: Wall, Wextra, Wpedantic, AddMLIRPython
---