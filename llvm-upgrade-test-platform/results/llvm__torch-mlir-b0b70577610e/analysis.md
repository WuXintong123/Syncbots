# LLVM Changelog Analysis
**From:** 5d6d982df61d
**To:** a854c266b984

## Breaking Changes

- **[mlir]** FunctionCallUtils return types changed from direct to FailureOr
  - Old: `LLVM::LLVMFuncOp lookupOrCreatePrintI64Fn(Operation *moduleOp)`
  - New: `FailureOr<LLVM::LLVMFuncOp> lookupOrCreatePrintI64Fn(Operation *moduleOp)`
  - Grep patterns: lookupOrCreatePrintI64Fn, lookupOrCreatePrintU64Fn, lookupOrCreatePrintF16Fn, lookupOrCreatePrintBF16Fn, lookupOrCreatePrintF32Fn, lookupOrCreatePrintF64Fn, lookupOrCreatePrintOpenFn, lookupOrCreatePrintCloseFn, lookupOrCreatePrintCommaFn, lookupOrCreatePrintNewlineFn, lookupOrCreateMallocFn, lookupOrCreateAlignedAllocFn, lookupOrCreateFreeFn, lookupOrCreateGenericAllocFn, lookupOrCreateGenericAlignedAllocFn, lookupOrCreateGenericFreeFn, lookupOrCreateMemRefCopyFn, lookupOrCreateFn
- **[mlir]** PrintCallHelper createPrintStrCall signature changed to return LogicalResult and require LLVMTypeConverter
  - Old: `void createPrintStrCall(OpBuilder &builder, Location loc, ModuleOp moduleOp, StringRef symbolName, StringRef string, bool addNewline, std::optional<StringRef> runtimeFunctionName)`
  - New: `LogicalResult createPrintStrCall(OpBuilder &builder, Location loc, ModuleOp moduleOp, StringRef symbolName, StringRef string, const LLVMTypeConverter &typeConverter, bool addNewline, std::optional<StringRef> runtimeFunctionName)`
  - Grep patterns: createPrintStrCall
- **[mlir]** StructBuilder/MemRefDescriptor/UnrankedMemRefDescriptor undef method renamed to poison
  - Old: `static StructBuilder undef(OpBuilder &builder, Location loc, Type descriptorType)`
  - New: `static StructBuilder poison(OpBuilder &builder, Location loc, Type descriptorType)`
  - Grep patterns: StructBuilder::undef, MemRefDescriptor::undef, UnrankedMemRefDescriptor::undef
- **[mlir]** ComplexStructBuilder undef method renamed to poison
  - Old: `static ComplexStructBuilder undef(OpBuilder &builder, Location loc, Type type)`
  - New: `static ComplexStructBuilder poison(OpBuilder &builder, Location loc, Type type)`
  - Grep patterns: ComplexStructBuilder::undef
- **[mlir]** ConvertToSPIRVPass header removed and pass removed from Passes.h
  - Old: `#include "mlir/Conversion/ConvertToSPIRV/ConvertToSPIRVPass.h"`
  - New: `(header removed, pass no longer available)`
  - Grep patterns: ConvertToSPIRVPass, ConvertToSPIRV
- **[mlir]** SparseAnalysis visitRegionSuccessors signature changed to include RegionBranchOpInterface
  - Old: `void visitRegionSuccessors(ProgramPoint *point, RegionBranchPoint successor, ArrayRef<AbstractSparseLattice *> lattices)`
  - New: `virtual void visitRegionSuccessors(ProgramPoint *point, RegionBranchOpInterface branch, RegionBranchPoint successor, ArrayRef<AbstractSparseLattice *> lattices)`
  - Grep patterns: visitRegionSuccessors
- **[mlir]** Affine Analysis Utils LoopNestStateCollector structure changed to track memref operations separately
  - Old: `struct LoopNestStateCollector { SmallVector<Operation *, 4> loadOpInsts; SmallVector<Operation *, 4> storeOpInsts; bool hasNonAffineRegionOp; }`
  - New: `struct LoopNestStateCollector { SmallVector<Operation *, 4> loadOpInsts; SmallVector<Operation *, 4> storeOpInsts; SmallVector<Operation *, 4> memrefLoads; SmallVector<Operation *, 4> memrefStores; SmallVector<Operation *, 4> memrefFrees; }`
  - Grep patterns: LoopNestStateCollector, hasNonAffineRegionOp, memrefLoads, memrefStores, memrefFrees
- **[mlir]** Affine Utils normalizeMemRef parameter type changed from memref::AllocOp to AllocLikeOp
  - Old: `LogicalResult normalizeMemRef(memref::AllocOp *op)`
  - New: `LogicalResult normalizeMemRef(AllocLikeOp *op)`
  - Grep patterns: normalizeMemRef
- **[mlir]** Linalg Transforms deduplicateOperandsAndRemoveDeadResults function added
  - Old: `(function did not exist)`
  - New: `FailureOr<linalg::GenericOp> deduplicateOperandsAndRemoveDeadResults(RewriterBase &rewriter, linalg::GenericOp genericOp, bool removeOutputs)`
  - Grep patterns: deduplicateOperandsAndRemoveDeadResults
- **[mlir]** Linalg Transforms populateInsertSliceVectorizationPatterns function removed
  - Old: `void populateInsertSliceVectorizationPatterns(RewritePatternSet &patterns)`
  - New: `(function removed)`
  - Grep patterns: populateInsertSliceVectorizationPatterns
- **[mlir]** LLVMIR FunctionCallUtils lookupOrCreateFn signature changed to add isReserved parameter
  - Old: `FailureOr<LLVM::LLVMFuncOp> lookupOrCreateFn(Operation *moduleOp, StringRef name, ArrayRef<Type> paramTypes, Type resultType, bool isVarArg)`
  - New: `FailureOr<LLVM::LLVMFuncOp> lookupOrCreateFn(Operation *moduleOp, StringRef name, ArrayRef<Type> paramTypes, Type resultType, bool isVarArg, bool isReserved)`
  - Grep patterns: lookupOrCreateFn
- **[mlir]** TOSA dialect quantization attributes refactored to use explicit zero-point operands
  - Old: `OptionalAttr<Tosa_UnaryOpQuantizationAttr>:$quantization_info`
  - New: `OptionalAttr<I32Attr>:$input_zp, OptionalAttr<I32Attr>:$output_zp`
  - Grep patterns: Tosa_UnaryOpQuantizationAttr, Tosa_ConvOpQuantizationAttr, Tosa_MatMulOpQuantizationAttr, Tosa_PadOpQuantizationAttr
- **[mlir]** TOSA Conv ops zero-point operands changed from attributes to optional tensor operands
  - Old: `OptionalAttr<Tosa_ConvOpQuantizationAttr>:$quantization_info`
  - New: `Optional<Tosa_ZeroPointTensor>:$input_zp, Optional<Tosa_ZeroPointTensor>:$weight_zp`
  - Grep patterns: Conv2DOp, DepthwiseConv2DOp, TransposeConv2DOp, Conv3DOp
- **[mlir]** OpAsmInterface split into OpAsmOpInterface and OpAsmTypeInterface
  - Old: `#include "mlir/IR/OpAsmInterface.h.inc"`
  - New: `#include "mlir/IR/OpAsmOpInterface.h.inc" and #include "mlir/IR/OpAsmTypeInterface.h.inc"`
  - Grep patterns: OpAsmInterface, OpAsmOpInterface, OpAsmTypeInterface
- **[mlir]** FunctionImplementation utilities moved to CallInterfaces
  - Old: `FunctionImplementation::addArgAndResultAttrs, FunctionImplementation::parseFunctionSignature, FunctionImplementation::printFunctionSignature`
  - New: `call_interface_impl::addArgAndResultAttrs, call_interface_impl::parseFunctionSignature, call_interface_impl::printFunctionSignature`
  - Grep patterns: FunctionImplementation, call_interface_impl
- **[mlir]** FunctionImplementation parseFunctionSignature renamed to parseFunctionSignatureWithArguments
  - Old: `ParseResult parseFunctionSignature(OpAsmParser &parser, bool allowVariadic, SmallVectorImpl<OpAsmParser::Argument> &arguments, bool &isVariadic, SmallVectorImpl<Type> &resultTypes, SmallVectorImpl<DictionaryAttr> &resultAttrs)`
  - New: `ParseResult parseFunctionSignatureWithArguments(OpAsmParser &parser, bool allowVariadic, SmallVectorImpl<OpAsmParser::Argument> &arguments, bool &isVariadic, SmallVectorImpl<Type> &resultTypes, SmallVectorImpl<DictionaryAttr> &resultAttrs)`
  - Grep patterns: parseFunctionSignature, parseFunctionSignatureWithArguments
- **[mlir]** Linalg MatmulOp and BatchMatmulOp builders refactored
  - Old: `(old builder signatures)`
  - New: `buildMatmulOp/buildBatchMatmulOp with resultTensorTypes, inputs, outputs, attributes, regionBuilder parameters`
  - Grep patterns: buildMatmulOp, buildBatchMatmulOp
- **[mlir]** IRDL dialect doc generation command updated
  - Old: `add_mlir_doc(IRDLOps IRDL Dialects/ -gen-dialect-doc)`
  - New: `add_mlir_doc(IRDLOps IRDL Dialects/ -gen-dialect-doc -dialect=irdl)`
  - Grep patterns: add_mlir_doc, IRDLOps
- **[mlir]** Vector dialect kMaskPoisonValue constant renamed to kPoisonIndex
  - Old: `static constexpr int64_t kMaskPoisonValue = -1`
  - New: `static constexpr int64_t kPoisonIndex = -1`
  - Grep patterns: kMaskPoisonValue, kPoisonIndex
- **[mlir]** X86Vector AVX512_IntrOp class signature updated
  - Old: `class AVX512_IntrOp<string mnemonic, int numResults, list<Trait> traits>`
  - New: `class AVX512_IntrOp<string mnemonic, int numResults, list<Trait> traits> (formatting change)`
  - Grep patterns: AVX512_IntrOp
- **[mlir]** OpenMP ops getAllocMoldArg renamed to getInitMoldArg with new accessor methods
  - Old: `BlockArgument getAllocMoldArg()`
  - New: `BlockArgument getInitMoldArg(), BlockArgument getInitPrivateArg(), Type getArgType()`
  - Grep patterns: getAllocMoldArg, getInitMoldArg, getInitPrivateArg, getArgType
- **[mlir]** Linalg interface documentation updated
  - Old: `Return true if the user has supplied an explicit indexing maps for this op`
  - New: `Returns true if the user has supplied explicit indexing maps that are`
  - Grep patterns: indexing_maps
- **[mlir]** Linalg structured ops indexing_maps attribute formatting changed
  - Old: `DefaultValuedOptionalAttr<AffineMapArrayAttr, "{}">:$indexing_maps`
  - New: `DefaultValuedOptionalAttr<AffineMapArrayAttr, "{}">:$indexing_maps (with updated documentation)`
  - Grep patterns: indexing_maps
- **[mlir]** ROCDL atomic ops refactored to use ROCDL_ConcreteNonMemIntrOp base class
  - Old: `(old implementation)`
  - New: `class ROCDL_ConcreteNonMemIntrOp<string mnemonic, list<Trait> traits, int numResults, list<int> immArgPositions>`
  - Grep patterns: ROCDL_ConcreteNonMemIntrOp
- **[mlir]** Tosa ops header includes updated
  - Old: `(includes did not exist)`
  - New: `#include "mlir/Dialect/Quant/IR/QuantTypes.h", #include "mlir/IR/Matchers.h", #include "mlir/Transforms/DialectConversion.h"`
  - Grep patterns: QuantTypes, Matchers, DialectConversion
- **[mlir]** Tosa ops type casting patterns updated
  - Old: `auto resElemType = getElementTypeOrSelf(op->getResult(0)), IntegerType lhsIntType = cast<IntegerType>(...)`
  - New: `Type resElemType = getElementTypeOrSelf(op->getResult(0)), Type lhsElemType = getElementTypeOrSelf(op->getOperand(0)), auto lhsIntType = cast<IntegerType>(lhsElemType)`
  - Grep patterns: resElemType, lhsElemType, rhsElemType
- **[llvm]** LLVM version bumped from 20 to 21
  - Old: `LLVM_VERSION_MAJOR 20`
  - New: `LLVM_VERSION_MAJOR 21`
  - Grep patterns: LLVM_VERSION_MAJOR
- **[llvm]** AArch64BuildAttributes namespace renamed to AArch64BuildAttrs
  - Old: `namespace AArch64BuildAttributes`
  - New: `namespace AArch64BuildAttrs`
  - Grep patterns: AArch64BuildAttributes, AArch64BuildAttrs
- **[llvm]** BasicBlock getFirstNonPHI deprecated in favor of getFirstNonPHIIt
  - Old: `Instruction* getFirstNonPHI()`
  - New: `LLVM_DEPRECATED("Use iterators as instruction positions", "getFirstNonPHIIt")`
  - Grep patterns: getFirstNonPHI, getFirstNonPHIIt
- **[llvm]** Instruction moveBeforePreserving deprecated in favor of iterator-based versions
  - Old: `void moveBeforePreserving(BasicBlock &BB, InstListType::iterator I)`
  - New: `LLVM_DEPRECATED("Use iterators as instruction positions", ""), void moveBeforePreserving(InstListType::iterator MovePos), void moveBeforePreserving(BasicBlock &BB, InstListType::iterator I)`
  - Grep patterns: moveBeforePreserving
- **[llvm]** DIBuilder createClassType and createForwardDecl signatures updated with EnumKind and Annotations parameters
  - Old: `DICompositeType *createClassType(..., StringRef UniqueIdentifier = "", bool IsScoped = false)`
  - New: `DICompositeType *createClassType(..., StringRef UniqueIdentifier = "", bool IsScoped = false, DINodeArray Annotations = nullptr, std::optional<uint32_t> EnumKind = std::nullopt)`
  - Grep patterns: createClassType, createForwardDecl, EnumKind
- **[llvm]** DICompositeType constructor and factory methods updated with EnumKind parameter
  - Old: `DICompositeType(..., unsigned RuntimeLang, DIType *VTableHolder, ...)`
  - New: `DICompositeType(..., unsigned RuntimeLang, std::optional<uint32_t> EnumKind, DIType *VTableHolder, ...)`

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: FunctionCallUtils return types changed from direct to FailureOr
OLD_API: LLVM::LLVMFuncOp lookupOrCreatePrintI64Fn(Operation *moduleOp)
NEW_API: FailureOr<LLVM::LLVMFuncOp> lookupOrCreatePrintI64Fn(Operation *moduleOp)
GREP_PATTERNS: lookupOrCreatePrintI64Fn, lookupOrCreatePrintU64Fn, lookupOrCreatePrintF16Fn, lookupOrCreatePrintBF16Fn, lookupOrCreatePrintF32Fn, lookupOrCreatePrintF64Fn, lookupOrCreatePrintOpenFn, lookupOrCreatePrintCloseFn, lookupOrCreatePrintCommaFn, lookupOrCreatePrintNewlineFn, lookupOrCreateMallocFn, lookupOrCreateAlignedAllocFn, lookupOrCreateFreeFn, lookupOrCreateGenericAllocFn, lookupOrCreateGenericAlignedAllocFn, lookupOrCreateGenericFreeFn, lookupOrCreateMemRefCopyFn, lookupOrCreateFn
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: PrintCallHelper createPrintStrCall signature changed to return LogicalResult and require LLVMTypeConverter
OLD_API: void createPrintStrCall(OpBuilder &builder, Location loc, ModuleOp moduleOp, StringRef symbolName, StringRef string, bool addNewline, std::optional<StringRef> runtimeFunctionName)
NEW_API: LogicalResult createPrintStrCall(OpBuilder &builder, Location loc, ModuleOp moduleOp, StringRef symbolName, StringRef string, const LLVMTypeConverter &typeConverter, bool addNewline, std::optional<StringRef> runtimeFunctionName)
GREP_PATTERNS: createPrintStrCall
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: StructBuilder/MemRefDescriptor/UnrankedMemRefDescriptor undef method renamed to poison
OLD_API: static StructBuilder undef(OpBuilder &builder, Location loc, Type descriptorType)
NEW_API: static StructBuilder poison(OpBuilder &builder, Location loc, Type descriptorType)
GREP_PATTERNS: StructBuilder::undef, MemRefDescriptor::undef, UnrankedMemRefDescriptor::undef
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ComplexStructBuilder undef method renamed to poison
OLD_API: static ComplexStructBuilder undef(OpBuilder &builder, Location loc, Type type)
NEW_API: static ComplexStructBuilder poison(OpBuilder &builder, Location loc, Type type)
GREP_PATTERNS: ComplexStructBuilder::undef
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ConvertToSPIRVPass header removed and pass removed from Passes.h
OLD_API: #include "mlir/Conversion/ConvertToSPIRV/ConvertToSPIRVPass.h"
NEW_API: (header removed, pass no longer available)
GREP_PATTERNS: ConvertToSPIRVPass, ConvertToSPIRV
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: VectorToLLVM conversion interface registration function added
OLD_API: (no registration function)
NEW_API: void vector::registerConvertVectorToLLVMInterface(DialectRegistry &registry)
GREP_PATTERNS: registerConvertVectorToLLVMInterface
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SparseAnalysis visitRegionSuccessors signature changed to include RegionBranchOpInterface
OLD_API: void visitRegionSuccessors(ProgramPoint *point, RegionBranchPoint successor, ArrayRef<AbstractSparseLattice *> lattices)
NEW_API: virtual void visitRegionSuccessors(ProgramPoint *point, RegionBranchOpInterface branch, RegionBranchPoint successor, ArrayRef<AbstractSparseLattice *> lattices)
GREP_PATTERNS: visitRegionSuccessors
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine Analysis Utils LoopNestStateCollector structure changed to track memref operations separately
OLD_API: struct LoopNestStateCollector { SmallVector<Operation *, 4> loadOpInsts; SmallVector<Operation *, 4> storeOpInsts; bool hasNonAffineRegionOp; }
NEW_API: struct LoopNestStateCollector { SmallVector<Operation *, 4> loadOpInsts; SmallVector<Operation *, 4> storeOpInsts; SmallVector<Operation *, 4> memrefLoads; SmallVector<Operation *, 4> memrefStores; SmallVector<Operation *, 4> memrefFrees; }
GREP_PATTERNS: LoopNestStateCollector, hasNonAffineRegionOp, memrefLoads, memrefStores, memrefFrees
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine Utils normalizeMemRef parameter type changed from memref::AllocOp to AllocLikeOp
OLD_API: LogicalResult normalizeMemRef(memref::AllocOp *op)
NEW_API: LogicalResult normalizeMemRef(AllocLikeOp *op)
GREP_PATTERNS: normalizeMemRef
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg Transforms deduplicateOperandsAndRemoveDeadResults function added
OLD_API: (function did not exist)
NEW_API: FailureOr<linalg::GenericOp> deduplicateOperandsAndRemoveDeadResults(RewriterBase &rewriter, linalg::GenericOp genericOp, bool removeOutputs)
GREP_PATTERNS: deduplicateOperandsAndRemoveDeadResults
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg Transforms populateInsertSliceVectorizationPatterns function removed
OLD_API: void populateInsertSliceVectorizationPatterns(RewritePatternSet &patterns)
NEW_API: (function removed)
GREP_PATTERNS: populateInsertSliceVectorizationPatterns
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Math Transforms new populate functions with predicate parameter added
OLD_API: (functions did not exist with predicate)
NEW_API: void populateMathF32ExpansionPatterns(RewritePatternSet &patterns, llvm::function_ref<bool(StringRef)> predicate)
GREP_PATTERNS: populateMathF32ExpansionPatterns, populateMathPolynomialApproximationPatterns
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR FunctionCallUtils lookupOrCreateFn signature changed to add isReserved parameter
OLD_API: FailureOr<LLVM::LLVMFuncOp> lookupOrCreateFn(Operation *moduleOp, StringRef name, ArrayRef<Type> paramTypes, Type resultType, bool isVarArg)
NEW_API: FailureOr<LLVM::LLVMFuncOp> lookupOrCreateFn(Operation *moduleOp, StringRef name, ArrayRef<Type> paramTypes, Type resultType, bool isVarArg, bool isReserved)
GREP_PATTERNS: lookupOrCreateFn
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA dialect quantization attributes refactored to use explicit zero-point operands
OLD_API: OptionalAttr<Tosa_UnaryOpQuantizationAttr>:$quantization_info
NEW_API: OptionalAttr<I32Attr>:$input_zp, OptionalAttr<I32Attr>:$output_zp
GREP_PATTERNS: Tosa_UnaryOpQuantizationAttr, Tosa_ConvOpQuantizationAttr, Tosa_MatMulOpQuantizationAttr, Tosa_PadOpQuantizationAttr
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA Conv ops zero-point operands changed from attributes to optional tensor operands
OLD_API: OptionalAttr<Tosa_ConvOpQuantizationAttr>:$quantization_info
NEW_API: Optional<Tosa_ZeroPointTensor>:$input_zp, Optional<Tosa_ZeroPointTensor>:$weight_zp
GREP_PATTERNS: Conv2DOp, DepthwiseConv2DOp, TransposeConv2DOp, Conv3DOp
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA Tosa_ZeroPointTensor type added for zero-point operands
OLD_API: (type did not exist)
NEW_API: type Tosa_ZeroPointTensor
GREP_PATTERNS: Tosa_ZeroPointTensor
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA utility functions for zero-point handling added
OLD_API: (functions did not exist)
NEW_API: std::optional<Value> createZeroPointTensor(OpBuilder &builder, Location loc, Type srcElemType, int64_t zp)
GREP_PATTERNS: createZeroPointTensor, getZeroPoint, verifyZeroPoint, extractConvZpPair
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA ConvZpPair struct and helper types added
OLD_API: (struct did not exist)
NEW_API: struct ConvZpPair { std::int64_t inputZp; std::int64_t weightZp; }
GREP_PATTERNS: ConvZpPair, FailOrMaybeZP
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA Tosa_ConvOp base class added for conv operation traits
OLD_API: (base class did not exist)
NEW_API: class Tosa_ConvOp<string mnemonic, list<Trait> traits>
GREP_PATTERNS: Tosa_ConvOp
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA ConversionUtils getTosaConstShape function added
OLD_API: (function did not exist)
NEW_API: Value getTosaConstShape(ImplicitLocOpBuilder &builder, llvm::ArrayRef<int64_t> shape)
GREP_PATTERNS: getTosaConstShape
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA QuantUtils createZPsAsConst function added
OLD_API: (function did not exist)
NEW_API: std::pair<Value, Value> createZPsAsConst(OpBuilder &builder, Value input, Value weight)
GREP_PATTERNS: createZPsAsConst
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tensor dialect TensorInterfaces.td and interface generation added
OLD_API: (interfaces did not exist)
NEW_API: TensorInterfaces.h.inc, TensorInterfaces.cpp.inc generated from TensorInterfaces.td
GREP_PATTERNS: TensorInterfaces, TensorRelayoutOp
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tensor ops InferIntRangeInterface support added
OLD_API: (interface not declared)
NEW_API: DeclareOpInterfaceMethods<InferIntRangeInterface, ["inferResultRangesFromOptional"]>
GREP_PATTERNS: InferIntRangeInterface
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRef ops InferIntRangeInterface support added
OLD_API: (interface not declared)
NEW_API: DeclareOpInterfaceMethods<InferIntRangeInterface, ["inferResultRangesFromOptional"]>
GREP_PATTERNS: InferIntRangeInterface
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpAsmInterface split into OpAsmOpInterface and OpAsmTypeInterface
OLD_API: #include "mlir/IR/OpAsmInterface.h.inc"
NEW_API: #include "mlir/IR/OpAsmOpInterface.h.inc" and #include "mlir/IR/OpAsmTypeInterface.h.inc"
GREP_PATTERNS: OpAsmInterface, OpAsmOpInterface, OpAsmTypeInterface
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: CallInterfaces function signature parsing utilities added
OLD_API: (utilities did not exist in CallInterfaces)
NEW_API: ParseResult parseFunctionResultList(...), ParseResult parseFunctionSignature(...), void printFunctionSignature(...)
GREP_PATTERNS: parseFunctionResultList, parseFunctionSignature, printFunctionSignature
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: FunctionImplementation utilities moved to CallInterfaces
OLD_API: FunctionImplementation::addArgAndResultAttrs, FunctionImplementation::parseFunctionSignature, FunctionImplementation::printFunctionSignature
NEW_API: call_interface_impl::addArgAndResultAttrs, call_interface_impl::parseFunctionSignature, call_interface_impl::printFunctionSignature
GREP_PATTERNS: FunctionImplementation, call_interface_impl
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: FunctionImplementation parseFunctionSignature renamed to parseFunctionSignatureWithArguments
OLD_API: ParseResult parseFunctionSignature(OpAsmParser &parser, bool allowVariadic, SmallVectorImpl<OpAsmParser::Argument> &arguments, bool &isVariadic, SmallVectorImpl<Type> &resultTypes, SmallVectorImpl<DictionaryAttr> &resultAttrs)
NEW_API: ParseResult parseFunctionSignatureWithArguments(OpAsmParser &parser, bool allowVariadic, SmallVectorImpl<OpAsmParser::Argument> &arguments, bool &isVariadic, SmallVectorImpl<Type> &resultTypes, SmallVectorImpl<DictionaryAttr> &resultAttrs)
GREP_PATTERNS: parseFunctionSignature, parseFunctionSignatureWithArguments
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg getDpsInitsMutable method added to structured ops
OLD_API: (method did not exist)
NEW_API: MutableOperandRange getDpsInitsMutable() { return getOutputMutable(); }
GREP_PATTERNS: getDpsInitsMutable
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg structured ops region builder and iterator type methods added
OLD_API: (methods did not exist)
NEW_API: static void regionBuilder(...), static std::function<...> getRegionBuilder(), SmallVector<utils::IteratorType> getIteratorTypesArray()
GREP_PATTERNS: regionBuilder, getRegionBuilder, getIteratorTypesArray
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg MatmulOp and BatchMatmulOp builders refactored
OLD_API: (old builder signatures)
NEW_API: buildMatmulOp/buildBatchMatmulOp with resultTensorTypes, inputs, outputs, attributes, regionBuilder parameters
GREP_PATTERNS: buildMatmulOp, buildBatchMatmulOp
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg structured ops getLibraryCallName and hasUserDefinedMaps methods added
OLD_API: (methods did not exist)
NEW_API: std::string getLibraryCallName(), bool hasUserDefinedMaps()
GREP_PATTERNS: getLibraryCallName, hasUserDefinedMaps
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg BatchMatmulOp getDefaultIndexingMaps and isValidLhsRhsBroadcastMap methods added
OLD_API: (methods did not exist)
NEW_API: static SmallVector<AffineMap> getDefaultIndexingMaps(MLIRContext *context), bool isValidLhsRhsBroadcastMap(AffineMap bcastMap, bool isLHS)
GREP_PATTERNS: getDefaultIndexingMaps, isValidLhsRhsBroadcastMap
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg structured ops hasDynamicIndexingMaps method added
OLD_API: (method did not exist)
NEW_API: bool hasDynamicIndexingMaps() { return true; }
GREP_PATTERNS: hasDynamicIndexingMaps
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg structured ops getNumRegionArgs static method added
OLD_API: (method did not exist)
NEW_API: static unsigned getNumRegionArgs()
GREP_PATTERNS: getNumRegionArgs
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR LLVMOps arg_attrs and res_attrs attributes added to call operations
OLD_API: OptionalAttr<ArrayAttr>:$op_bundle_tags
NEW_API: OptionalAttr<DictArrayAttr>:$arg_attrs, OptionalAttr<DictArrayAttr>:$res_attrs, OptionalAttr<ArrayAttr>:$op_bundle_tags
GREP_PATTERNS: arg_attrs, res_attrs, op_bundle_tags
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR GlobalOp and AliasOp builders and accessors added
OLD_API: (methods did not exist)
NEW_API: AliasOp getAlias(SymbolTableCollection &symbolTable), Type getType(), Region &getInitializerRegion(), Block &getInitializerBlock(), unsigned getAddrSpace()
GREP_PATTERNS: getAlias, getInitializerRegion, getInitializerBlock, getAddrSpace
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMIR GlobalOp address space and initializer region support added
OLD_API: (features did not exist)
NEW_API: OptionalAttr<UnnamedAddr>:$unnamed_addr, initializer region support
GREP_PATTERNS: unnamed_addr, getInitializerRegion
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV control flow ops arg_attrs and res_attrs attributes added
OLD_API: (attributes did not exist)
NEW_API: OptionalAttr<DictArrayAttr>:$arg_attrs, OptionalAttr<DictArrayAttr>:$res_attrs
GREP_PATTERNS: arg_attrs, res_attrs
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV image ops image_operands attribute added
OLD_API: (attribute did not exist)
NEW_API: OptionalAttr<SPIRV_ImageOperandsAttr>:$image_operands
GREP_PATTERNS: image_operands
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV matrix operations documentation and constraints added
OLD_API: (constraints did not exist)
NEW_API: SPIRV_MatrixOfType, SPIRV_MatrixOf type constraints
GREP_PATTERNS: SPIRV_MatrixOfType, SPIRV_MatrixOf
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV NonUniform ops SPIRV_AttrIs and SPIRV_ExecutionScopeAttrIs traits added
OLD_API: (traits did not exist)
NEW_API: class SPIRV_AttrIs<string operand, string type, string value>, class SPIRV_ExecutionScopeAttrIs<string operand, string value>
GREP_PATTERNS: SPIRV_AttrIs, SPIRV_ExecutionScopeAttrIs
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Async ops arg_attrs and res_attrs attributes added
OLD_API: (attributes did not exist)
NEW_API: OptionalAttr<DictArrayAttr>:$arg_attrs, OptionalAttr<DictArrayAttr>:$res_attrs
GREP_PATTERNS: arg_attrs, res_attrs
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: EmitC ops arg_attrs and res_attrs attributes added
OLD_API: (attributes did not exist)
NEW_API: OptionalAttr<DictArrayAttr>:$arg_attrs, OptionalAttr<DictArrayAttr>:$res_attrs
GREP_PATTERNS: arg_attrs, res_attrs
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Func ops arg_attrs and res_attrs attributes added with builders
OLD_API: (attributes did not exist)
NEW_API: OptionalAttr<DictArrayAttr>:$arg_attrs, OptionalAttr<DictArrayAttr>:$res_attrs with OpBuilder
GREP_PATTERNS: arg_attrs, res_attrs
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Transform ops arg_attrs and res_attrs attributes added
OLD_API: (attributes did not exist)
NEW_API: OptionalAttr<DictArrayAttr>:$arg_attrs, OptionalAttr<DictArrayAttr>:$res_attrs
GREP_PATTERNS: arg_attrs, res_attrs
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IRDL dialect doc generation command updated
OLD_API: add_mlir_doc(IRDLOps IRDL Dialects/ -gen-dialect-doc)
NEW_API: add_mlir_doc(IRDLOps IRDL Dialects/ -gen-dialect-doc -dialect=irdl)
GREP_PATTERNS: add_mlir_doc, IRDLOps
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector dialect kMaskPoisonValue constant renamed to kPoisonIndex
OLD_API: static constexpr int64_t kMaskPoisonValue = -1
NEW_API: static constexpr int64_t kPoisonIndex = -1
GREP_PATTERNS: kMaskPoisonValue, kPoisonIndex
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector transforms populateVectorTransferLowering disableAtomicRMW parameter added
OLD_API: void populateVectorTransferLowering(RewritePatternSet &patterns)
NEW_API: void populateVectorTransferLowering(RewritePatternSet &patterns, bool disableAtomicRMW)
GREP_PATTERNS: populateVectorTransferLowering
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: X86Vector AVX512_IntrOp class signature updated
OLD_API: class AVX512_IntrOp<string mnemonic, int numResults, list<Trait> traits>
NEW_API: class AVX512_IntrOp<string mnemonic, int numResults, list<Trait> traits> (formatting change)
GREP_PATTERNS: AVX512_IntrOp
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenMP ops getAllocMoldArg renamed to getInitMoldArg with new accessor methods
OLD_API: BlockArgument getAllocMoldArg()
NEW_API: BlockArgument getInitMoldArg(), BlockArgument getInitPrivateArg(), Type getArgType()
GREP_PATTERNS: getAllocMoldArg, getInitMoldArg, getInitPrivateArg, getArgType
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenMP ops getInitRegion method added
OLD_API: (method did not exist)
NEW_API: Region &getInitRegion()
GREP_PATTERNS: getInitRegion
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MPI ops Optional result types added
OLD_API: (result types not optional)
NEW_API: outs Optional<MPI_Retval>:$retval
GREP_PATTERNS: MPI_Retval
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg interface documentation updated
OLD_API: Return true if the user has supplied an explicit indexing maps for this op
NEW_API: Returns true if the user has supplied explicit indexing maps that are
GREP_PATTERNS: indexing_maps
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg structured ops indexing_maps attribute formatting changed
OLD_API: DefaultValuedOptionalAttr<AffineMapArrayAttr, "{}">:$indexing_maps
NEW_API: DefaultValuedOptionalAttr<AffineMapArrayAttr, "{}">:$indexing_maps (with updated documentation)
GREP_PATTERNS: indexing_maps
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg structured ops cast attribute added
OLD_API: (attribute did not exist)
NEW_API: DefaultValuedOptionalAttr<TypeFnAttr, "TypeFn::cast_signed">:$cast
GREP_PATTERNS: cast, TypeFn::cast_signed
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg structured ops attributes parameter added to builders
OLD_API: (attributes parameter not present)
NEW_API: CArg<"ArrayRef<NamedAttribute>", "{}">:$attributes
GREP_PATTERNS: attributes
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVGPU dialect block and grid dimension constants added
OLD_API: (constants did not exist)
NEW_API: constexpr int kMaxTotalBlockdim, kMaxBlockdimx, kMaxBlockdimy, kMaxBlockdimz, kMaxTotalGriddim, kMaxGriddimx, kMaxGriddimy, kMaxGriddimz
GREP_PATTERNS: kMaxTotalBlockdim, kMaxBlockdimx, kMaxBlockdimy, kMaxBlockdimz, kMaxTotalGriddim, kMaxGriddimx, kMaxGriddimy, kMaxGriddimz
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM Tcgen05 ops intrinsic ID and args methods added
OLD_API: (methods did not exist)
NEW_API: static llvm::Intrinsic::ID getIntrinsicIDAndArgs(Operation &op, LLVM::ModuleTranslation &mt, llvm::SmallVector<llvm::Value *> &args)
GREP_PATTERNS: getIntrinsicIDAndArgs, Tcgen05AllocOp, Tcgen05DeallocOp, Tcgen05CommitOp
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM Tcgen05 ops address space and intrinsic selection logic added
OLD_API: (logic did not exist)
NEW_API: addrSpace detection, isSharedMemory flag, intrinsic ID selection based on memory space
GREP_PATTERNS: addrSpace, isSharedMemory, nvvm_mapa_shared_cluster, nvvm_mapa
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ROCDL dialect V2I16Type added
OLD_API: (type did not exist)
NEW_API: def ROCDL_V2I16Type : FixedVectorOfLengthAndType<[2], [I16]>
GREP_PATTERNS: ROCDL_V2I16Type
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ROCDL fp8 and bf8 conversion ops added
OLD_API: (ops did not exist)
NEW_API: Scale and convert f32 to fp8/bf8 using stochastic rounding ops
GREP_PATTERNS: fp8, bf8, stochastic rounding
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ROCDL atomic ops refactored to use ROCDL_ConcreteNonMemIntrOp base class
OLD_API: (old implementation)
NEW_API: class ROCDL_ConcreteNonMemIntrOp<string mnemonic, list<Trait> traits, int numResults, list<int> immArgPositions>
GREP_PATTERNS: ROCDL_ConcreteNonMemIntrOp
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DataFlowFramework isRunning flag added
OLD_API: (flag did not exist)
NEW_API: bool isRunning = false
GREP_PATTERNS: isRunning
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SparseTensor Transforms OneShotAnalysis include added
OLD_API: #include "mlir/Transforms/OneToNTypeConversion.h"
NEW_API: #include "mlir/Dialect/Bufferization/Transforms/OneShotAnalysis.h"
GREP_PATTERNS: OneShotAnalysis, OneToNTypeConversion
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRef dialect InferIntRangeInterface include added
OLD_API: (include did not exist)
NEW_API: #include "mlir/Interfaces/InferIntRangeInterface.h"
GREP_PATTERNS: InferIntRangeInterface
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tosa ops header includes updated
OLD_API: (includes did not exist)
NEW_API: #include "mlir/Dialect/Quant/IR/QuantTypes.h", #include "mlir/IR/Matchers.h", #include "mlir/Transforms/DialectConversion.h"
GREP_PATTERNS: QuantTypes, Matchers, DialectConversion
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tosa ops type casting patterns updated
OLD_API: auto resElemType = getElementTypeOrSelf(op->getResult(0)), IntegerType lhsIntType = cast<IntegerType>(...)
NEW_API: Type resElemType = getElementTypeOrSelf(op->getResult(0)), Type lhsElemType = getElementTypeOrSelf(op->getOperand(0)), auto lhsIntType = cast<IntegerType>(lhsElemType)
GREP_PATTERNS: resElemType, lhsElemType, rhsElemType
---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: LLVM version bumped from 20 to 21
OLD_API: LLVM_VERSION_MAJOR 20
NEW_API: LLVM_VERSION_MAJOR 21
GREP_PATTERNS: LLVM_VERSION_MAJOR
---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: AArch64BuildAttributes namespace renamed to AArch64BuildAttrs
OLD_API: namespace AArch64BuildAttributes
NEW_API: namespace AArch64BuildAttrs
GREP_PATTERNS: AArch64BuildAttributes, AArch64BuildAttrs
---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: BasicBlock getFirstNonPHI deprecated in favor of getFirstNonPHIIt
OLD_API: Instruction* getFirstNonPHI()
NEW_API: LLVM_DEPRECATED("Use iterators as instruction positions", "getFirstNonPHIIt")
GREP_PATTERNS: getFirstNonPHI, getFirstNonPHIIt
---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Instruction moveBeforePreserving deprecated in favor of iterator-based versions
OLD_API: void moveBeforePreserving(BasicBlock &BB, InstListType::iterator I)
NEW_API: LLVM_DEPRECATED("Use iterators as instruction positions", ""), void moveBeforePreserving(InstListType::iterator MovePos), void moveBeforePreserving(BasicBlock &BB, InstListType::iterator I)
GREP_PATTERNS: moveBeforePreserving
---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIBuilder createClassType and createForwardDecl signatures updated with EnumKind and Annotations parameters
OLD_API: DICompositeType *createClassType(..., StringRef UniqueIdentifier = "", bool IsScoped = false)
NEW_API: DICompositeType *createClassType(..., StringRef UniqueIdentifier = "", bool IsScoped = false, DINodeArray Annotations = nullptr, std::optional<uint32_t> EnumKind = std::nullopt)
GREP_PATTERNS: createClassType, createForwardDecl, EnumKind
---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DICompositeType constructor and factory methods updated with EnumKind parameter
OLD_API: DICompositeType(..., unsigned RuntimeLang, DIType *VTableHolder, ...)
NEW_API: DICompositeType(..., unsigned RuntimeLang, std::optional<uint32_t> EnumKind, DIType *VTableHolder, ...)
GREP_