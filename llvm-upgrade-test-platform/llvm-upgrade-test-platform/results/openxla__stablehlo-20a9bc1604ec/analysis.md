# LLVM Changelog Analysis
**From:** 2b8bff6f66fd
**To:** 842377882a3f

## Breaking Changes

- **[llvm-ir]** Argument.h methods now marked with LLVM_ABI
  - Old: `Argument::hasNonNullAttr(), Argument::getDereferenceableBytes(), etc.`
  - New: `LLVM_ABI Argument::hasNonNullAttr(), LLVM_ABI Argument::getDereferenceableBytes(), etc.`
  - Grep patterns: hasNonNullAttr, getDereferenceableBytes, Argument.h
- **[llvm-ir]** Attributes.h API marked with LLVM_ABI for stability
  - Old: `Attribute::get(), AttributeSet::get(), AttributeList::get()`
  - New: `LLVM_ABI Attribute::get(), LLVM_ABI AttributeSet::get(), LLVM_ABI AttributeList::get()`
  - Grep patterns: Attribute::get, AttributeSet::get, AttributeList::get, Attributes.h
- **[llvm-ir]** Constants.h API marked with LLVM_ABI
  - Old: `ConstantInt::get(), ConstantFP::get(), ConstantArray::get()`
  - New: `LLVM_ABI ConstantInt::get(), LLVM_ABI ConstantFP::get(), LLVM_ABI ConstantArray::get()`
  - Grep patterns: ConstantInt::get, ConstantFP::get, ConstantArray::get, Constants.h
- **[llvm-ir]** ConstantRange API marked with LLVM_ABI
  - Old: `ConstantRange::makeAllowedICmpRegion(), ConstantRange::binaryOp()`
  - New: `LLVM_ABI ConstantRange::makeAllowedICmpRegion(), LLVM_ABI ConstantRange::binaryOp()`
  - Grep patterns: ConstantRange::makeAllowedICmpRegion, ConstantRange::binaryOp, ConstantRange.h
- **[llvm-ir]** BasicBlock.h API marked with LLVM_ABI
  - Old: `BasicBlock::getModule(), BasicBlock::splitBasicBlock()`
  - New: `LLVM_ABI BasicBlock::getModule(), LLVM_ABI BasicBlock::splitBasicBlock()`
  - Grep patterns: BasicBlock::getModule, BasicBlock::splitBasicBlock, BasicBlock.h
- **[llvm-ir]** DataLayout API marked with LLVM_ABI
  - Old: `DataLayout::getABITypeAlign(), DataLayout::getPointerSize()`
  - New: `LLVM_ABI DataLayout::getABITypeAlign(), LLVM_ABI DataLayout::getPointerSize()`
  - Grep patterns: DataLayout::getABITypeAlign, DataLayout::getPointerSize, DataLayout.h
- **[llvm-ir]** DIBuilder API marked with LLVM_ABI
  - Old: `DIBuilder::createBasicType(), DIBuilder::createFunction()`
  - New: `LLVM_ABI DIBuilder::createBasicType(), LLVM_ABI DIBuilder::createFunction()`
  - Grep patterns: DIBuilder::createBasicType, DIBuilder::createFunction, DIBuilder.h
- **[llvm-ir]** AutoUpgrade API marked with LLVM_ABI
  - Old: `UpgradeIntrinsicFunction(), UpgradeIntrinsicCall()`
  - New: `LLVM_ABI UpgradeIntrinsicFunction(), LLVM_ABI UpgradeIntrinsicCall()`
  - Grep patterns: UpgradeIntrinsicFunction, UpgradeIntrinsicCall, AutoUpgrade.h
- **[llvm-cmake]** CrossCompile.cmake CMAKE_MAKE_PROGRAM quoting fixed
  - Old: `-DCMAKE_MAKE_PROGRAM="${CMAKE_MAKE_PROGRAM}"`
  - New: `"-DCMAKE_MAKE_PROGRAM=${CMAKE_MAKE_PROGRAM}"`
  - Grep patterns: CMAKE_MAKE_PROGRAM, CMAKE_C_COMPILER_LAUNCHER, CrossCompile.cmake
- **[mlir-dataflow]** buildOperationEquivalentLatticeAnchor empty body syntax
  - Old: `virtual void buildOperationEquivalentLatticeAnchor(Operation *op) { return; }`
  - New: `virtual void buildOperationEquivalentLatticeAnchor(Operation *op) {}`
  - Grep patterns: buildOperationEquivalentLatticeAnchor, DenseAnalysis.h, SparseAnalysis.h
- **[mlir-dataflow]** initializeEquivalentLatticeAnchor empty body syntax
  - Old: `virtual void initializeEquivalentLatticeAnchor(Operation *top) { return; }`
  - New: `virtual void initializeEquivalentLatticeAnchor(Operation *top) {}`
  - Grep patterns: initializeEquivalentLatticeAnchor, DataFlowFramework.h
- **[mlir-amx]** AMX dialect refactored to use AMXIntrinsicOpInterface
  - Old: `class AMX_IntrOp<string mnemonic, int numResults, list<Trait> traits>`
  - New: `class AMX_Op with AMXIntrinsicOpInterface trait`
  - Grep patterns: AMX_IntrOp, AMXIntrinsicOpInterface, AMX.td
- **[mlir-amx]** AMX CMakeLists.txt refactored to use add_mlir_interface
  - Old: `mlir_tablegen(AMXConversions.inc -gen-llvmir-conversions)`
  - New: `add_mlir_interface(AMXInterfaces)`
  - Grep patterns: add_mlir_interface, AMXInterfaces, AMX/CMakeLists.txt
- **[mlir-arith]** Arith dialect adds scaling_extf and scaling_truncf operations
  - Old: `No scaling operations in arith dialect`
  - New: `arith.scaling_extf and arith.scaling_truncf with scale attributes`
  - Grep patterns: scaling_extf, scaling_truncf, ArithOps.td
- **[mlir-arith]** Arith dialect adds F8E8M0 expansion patterns
  - Old: `No F8E8M0 expansion support`
  - New: `populateExpandF8E8M0Patterns() in Arith Transforms`
  - Grep patterns: populateExpandF8E8M0Patterns, populateExpandScalingExtTruncPatterns, Passes.h
- **[mlir-armsve]** ArmSVE adds populateLowerContractionToSVEI8MMPatternPatterns
  - Old: `No SVE I8MM contraction lowering patterns`
  - New: `populateLowerContractionToSVEI8MMPatternPatterns() in Transforms.h`
  - Grep patterns: populateLowerContractionToSVEI8MMPatternPatterns, ArmSVE/Transforms/Transforms.h
- **[mlir-bufferization]** DeallocationState constructor now requires SymbolTableCollection
  - Old: `DeallocationState(Operation *op)`
  - New: `DeallocationState(Operation *op, SymbolTableCollection &symbolTables)`
  - Grep patterns: DeallocationState, SymbolTableCollection, BufferDeallocationOpInterface.h
- **[mlir-bufferization]** BufferizableOpInterface adds BufferizationState parameter
  - Old: `getBufferType(opOperand->get(), options, ...)`
  - New: `getBufferType(opOperand->get(), options, state, ...)`
  - Grep patterns: getBufferType, BufferizationState, BufferizableOpInterface.h
- **[mlir-bufferization]** Bufferization adds removeSymbol and insertSymbol utilities
  - Old: `No symbol manipulation utilities in BufferUtils`
  - New: `removeSymbol(Operation *op, BufferizationState &state), insertSymbol(Operation *op, BufferizationState &state)`
  - Grep patterns: removeSymbol, insertSymbol, BufferUtils.h
- **[mlir-bufferization]** deallocateBuffersOwnershipBased now returns LogicalResult
  - Old: `void deallocateBuffersOwnershipBased(FunctionOpInterface op, ...)`
  - New: `LogicalResult deallocateBuffersOwnershipBased(FunctionOpInterface op, ...)`
  - Grep patterns: deallocateBuffersOwnershipBased, Passes.h
- **[mlir-bufferization]** insertTensorCopies signature changed
  - Old: `LogicalResult insertTensorCopies(Operation *op, const AnalysisState &state)`
  - New: `LogicalResult insertTensorCopies(Operation *op, ...)`
  - Grep patterns: insertTensorCopies, Transforms.h
- **[mlir-dlti]** DLTI dialect adds function pointer alignment and legal int widths
  - Old: `No function pointer alignment or legal int widths in DLTI`
  - New: `getFunctionPointerAlignmentIdentifier(), getLegalIntWidthsIdentifier(), getFunctionPointerAlignment(), getLegalIntWidths()`
  - Grep patterns: getFunctionPointerAlignmentIdentifier, getLegalIntWidthsIdentifier, DLTIAttrs.td
- **[mlir-gpu]** GPU dialect documentation clarified for lowering targets
  - Old: `GPU ops with implicit lowering assumptions`
  - New: `GPU ops with explicit notes about SPIR-V and other lowering targets`
  - Grep patterns: lowering to SPIR-V, GPUOps.td
- **[mlir-nvvm]** NVVM CvtFloatToTF32Op renamed to ConvertFloatToTF32Op
  - Old: `NVVM::CvtFloatToTF32Op`
  - New: `NVVM::ConvertFloatToTF32Op`
  - Grep patterns: CvtFloatToTF32Op, ConvertFloatToTF32Op, NVVMOps.td
- **[mlir-nvvm]** NVVM CVTFP6Type renamed to ConvertFP6Type
  - Old: `def CVTFP6Type, NVVM::CVTFP6Type`
  - New: `def ConvertFP6Type, NVVM::ConvertFP6Type`
  - Grep patterns: CVTFP6Type, ConvertFP6Type, NVVMOps.td
- **[mlir-nvvm]** NVVM CvtF32x2ToF6x2Op renamed to ConvertF32x2ToF6x2Op
  - Old: `NVVM::CvtF32x2ToF6x2Op`
  - New: `NVVM::ConvertF32x2ToF6x2Op`
  - Grep patterns: CvtF32x2ToF6x2Op, ConvertF32x2ToF6x2Op, NVVMOps.td
- **[mlir-nvvm]** NVVM CVTFP8Type renamed to ConvertFP8Type
  - Old: `def CVTFP8Type, NVVM::CVTFP8Type`
  - New: `def ConvertFP8Type, NVVM::ConvertFP8Type`
  - Grep patterns: CVTFP8Type, ConvertFP8Type, NVVMOps.td
- **[mlir-nvvm]** NVVM CvtF32x2ToF8x2Op renamed to ConvertF32x2ToF8x2Op
  - Old: `NVVM::CvtF32x2ToF8x2Op`
  - New: `NVVM::ConvertF32x2ToF8x2Op`
  - Grep patterns: CvtF32x2ToF8x2Op, ConvertF32x2ToF8x2Op, NVVMOps.td
- **[mlir-nvvm]** NVVM CvtF16x2ToF8x2Op renamed to ConvertF16x2ToF8x2Op
  - Old: `NVVM::CvtF16x2ToF8x2Op`
  - New: `NVVM::ConvertF16x2ToF8x2Op`
  - Grep patterns: CvtF16x2ToF8x2Op, ConvertF16x2ToF8x2Op, NVVMOps.td
- **[mlir-nvvm]** NVVM CvtBF16x2ToF8x2Op renamed to ConvertBF16x2ToF8x2Op
  - Old: `NVVM::CvtBF16x2ToF8x2Op`
  - New: `NVVM::ConvertBF16x2ToF8x2Op`
  - Grep patterns: CvtBF16x2ToF8x2Op, ConvertBF16x2ToF8x2Op, NVVMOps.td
- **[mlir-nvvm]** NVVM adds CpAsyncBulkPrefetchOp with evictPriority and l2CacheHint
  - Old: `No cp.async.bulk.prefetch operation`
  - New: `CpAsyncBulkPrefetchOp with CacheEvictionPriorityAttr and l2CacheHint`
  - Grep patterns: CpAsyncBulkPrefetchOp, evictPriority, l2CacheHint, NVVMOps.td
- **[mlir-nvvm]** NVVM DotAccumulate4WayType renamed to DotAccumulateType
  - Old: `def DotAccumulate4WayType, NVVM::DotAccumulate4WayType`
  - New: `def DotAccumulateType, NVVM::DotAccumulateType`
  - Grep patterns: DotAccumulate4WayType, DotAccumulateType, NVVMOps.td
- **[mlir-nvvm]** NVVM dot operations refactored to use getIntrinsicIDAndArgs
  - Old: `getIntrinsicID(NVVM::DotAccumulate4WayType, ...)`
  - New: `getIntrinsicIDAndArgs(Operation &op, LLVM::ModuleTranslation &mt, ...)`
  - Grep patterns: getIntrinsicIDAndArgs, DotAccumulate4WayOp, DotAccumulate2WayOp, NVVMOps.td
- **[mlir-scf]** TileUsingInterface parameter renamed from tileSize to tileSizes
  - Old: `ArrayRef<OpFoldResult> tileSize`
  - New: `ArrayRef<OpFoldResult> tileSizes`
  - Grep patterns: tileSizes, tileSize, TileUsingInterface.h
- **[mlir-spirv]** SPIRV GL operations documentation improved
  - Old: `SPIRV GL ops with minimal documentation`
  - New: `SPIRV GL ops with detailed result type and computation documentation`
  - Grep patterns: Result Type and the type of x must be the same type, SPIRVGLOps.td
- **[mlir-spirv]** SPIRV NonUniform operations documentation improved
  - Old: `SPIRV NonUniform ops with minimal documentation`
  - New: `SPIRV NonUniform ops with detailed result type and semantics documentation`
  - Grep patterns: Result Type must be a Boolean type, SPIRVNonUniformOps.td
- **[mlir-tensor]** Tensor dialect adds populateFoldCollapseExtractPatterns
  - Old: `No fold collapse extract patterns in tensor dialect`
  - New: `populateFoldCollapseExtractPatterns(RewritePatternSet &patterns)`
  - Grep patterns: populateFoldCollapseExtractPatterns, Tensor.h
- **[mlir-tensor]** Tensor dialect adds runtime operation verification
  - Old: `No runtime verification interface for tensor ops`
  - New: `registerRuntimeVerifiableOpInterfaceExternalModels() in RuntimeOpVerification.h`
  - Grep patterns: registerRuntimeVerifiableOpInterfaceExternalModels, RuntimeOpVerification.h
- **[mlir-tensor]** Tensor utilities add dropGivenUnitDims for CollapseShapeOp
  - Old: `No dropGivenUnitDims utility`
  - New: `CollapseShapeOp dropGivenUnitDims(OpBuilder &b, Location loc, Value src, ...)`
  - Grep patterns: dropGivenUnitDims, Utils.h
- **[mlir-tosa]** TOSA VariableOp refactored with parseVariableOpTypeOrInitialValue
  - Old: `parseTypeOrAttr(OpAsmParser &parser, TypeAttr &typeAttr, ...)`
  - New: `parseVariableOpTypeOrInitialValue(OpAsmParser &parser, ...)`
  - Grep patterns: parseVariableOpTypeOrInitialValue, printVariableOpTypeOrInitialValue, TosaOps.h
- **[mlir-tosa]** TOSA VariableOp adds getVariableType utility
  - Old: `No getVariableType utility for VariableOp`
  - New: `RankedTensorType getVariableType(VariableOp variableOp)`
  - Grep patterns: getVariableType, VariableOp, TosaOps.h
- **[mlir-transform]** Transform dialect applyToOne signature changed
  - Old: `::mlir::DiagnosedSilenceableFailure applyToOne(::mlir::Operation *target, ...)`
  - New: `applyToOne signature updated (details in TransformOps.td)`
  - Grep patterns: applyToOne, TransformOps.td
- **[mlir-xegpu]** XeGPU utilities add layout and extraction functions
  - Old: `No layout or extraction utilities in XeGPU`
  - New: `getLayoutName(), getLayoutAttr(), setLayoutAttr(), extractVectorsWithShapeFromValue(), etc.`
  - Grep patterns: getLayoutName, getLayoutAttr, setLayoutAttr, XeGPUUtils.h
- **[mlir-xegpu]** XeGPU adds structural type conversion for tensor types
  - Old: `No tensor type conversion in XeGPU`
  - New: `doSCFStructuralTypeConversionWithTensorType(Operation *op, ...)`
  - Grep patterns: doSCFStructuralTypeConversionWithTensorType, XeGPUUtils.h
- **[mlir-ir]** Builders add getF8E8M0Type() method
  - Old: `No getF8E8M0Type() in Builders`
  - New: `FloatType getF8E8M0Type()`
  - Grep patterns: getF8E8M0Type, Builders.h
- **[mlir-ir]** Constraints.td adds PropConstraint class
  - Old: `No PropConstraint in Constraints.td`
  - New: `class PropConstraint<Pred predicate, string summary, string interfaceTypeParam>`
  - Grep patterns: PropConstraint, Constraints.td
- **[mlir-ir]** Location.h adds findInstanceOfOrUnknown template method
  - Old: `No findInstanceOfOrUnknown in Location.h`
  - New: `LocationAttr findInstanceOfOrUnknown()`
  - Grep patterns: findInstanceOfOrUnknown, Location.h
- **[mlir-ir]** OperationSupport.h LLVM_MARK_AS_BITMASK_ENUM updated
  - Old: `LLVM_MARK_AS_BITMASK_ENUM(/* LargestValue = */ IgnoreLocations)`
  - New: `LLVM_MARK_AS_BITMASK_ENUM(/* LargestValue = */ IgnoreProperties)`
  - Grep patterns: LLVM_MARK_AS_BITMASK_ENUM, IgnoreProperties, OperationSupport.h
- **[mlir-ir]** Properties.td refactored with interfaceTypeParam
  - Old: `class Property<string storageTypeParam, string desc> with separate interfaceType`
  - New: `class Property<string storageTypeParam, string desc, string interfaceTypeParam>`
  - Grep patterns: interfaceTypeParam, Properties.td
- **[mlir-ir]** Properties.td StringProp uses interfaceTypeParam
  - Old: `class _cls_StringProp : Property<"std::string", "string">`
  - New: `class _cls_StringProp : Property<"std::string", "string", "::llvm::StringRef">`
  - Grep patterns: _cls_StringProp, interfaceTypeParam, Properties.td
- **[mlir-ir]** Properties.td ArrayProperty uses interfaceTypeParam
  - Old: `let interfaceType = "::llvm::ArrayRef<" # elem.storageType # ">"`
  - New: `Property with interfaceTypeParam in class definition`
  - Grep patterns: ArrayProperty, interfaceTypeParam, Properties.td
- **[mlir-ir]** Properties.td OptionalProperty uses interfaceTypeParam
  - Old: `let interfaceType = "std::optional<" # p.interfaceType # ">"`
  - New: `Property with interfaceTypeParam in class definition`
  - Grep patterns: OptionalProperty, interfaceTypeParam, Properties.td
- **[mlir-ir]** SymbolTable now uses virtual methods in SymbolTableCollection
  - Old: `Non-virtual lookupSymbolIn, lookupNearestSymbolFrom, getSymbolTable, invalidateSymbolTable`
  - New: `virtual lookupSymbolIn, lookupNearestSymbolFrom, getSymbolTable, invalidateSymbolTable`
  - Grep patterns: SymbolTableCollection, lookupSymbolIn, SymbolTable.h
- **[mlir-ir]** Value adds getNumUses, hasNUses, hasNUsesOrMore methods
  - Old: `No getNumUses, hasNUses, hasNUsesOrMore in Value`
  - New: `unsigned getNumUses(), bool hasNUses(unsigned n), bool hasNUsesOrMore(unsigned n)`
  - Grep patterns: getNumUses, hasNUses, hasNUsesOrMore, Value.h
- **[mlir-interfaces]** DataLayoutInterfaces adds function pointer alignment and legal int widths
  - Old: `No function pointer alignment or legal int widths in DataLayoutInterfaces`
  - New: `getDefaultFunctionPointerAlignment(), getDefaultLegalIntWidths(), getFunctionPointerAlignment(), getLegalIntWidths()`
  - Grep patterns: getFunctionPointerAlignment, getLegalIntWidths, DataLayoutInterfaces.h
- **[mlir-pass]** Pass::printAsTextualPipeline adds pretty parameter
  - Old: `void printAsTextualPipeline(raw_ostream &os)`
  - New: `void printAsTextualPipeline(raw_ostream &os, bool pretty = false)`
  - Grep patterns: printAsTextualPipeline, pretty, Pass.h
- **[mlir-pass]** PassManager::printAsTextualPipeline adds pretty parameter
  - Old: `void printAsTextualPipeline(raw_ostream &os) const`
  - New: `void printAsTextualPipeline(raw_ostream &os, bool pretty = false) const`
  - Grep patterns: printAsTextualPipeline, pretty, PassManager.h
- **[mlir-lsp]** MLIR LSP server adds MlirLspRegistryFunction header
  - Old: `No MlirLspRegistryFunction.h`
  - New: `MlirLspRegistryFunction.h with DialectRegistryFn typedef`
  - Grep patterns: MlirLspRegistryFunction, DialectRegistryFn, mlir-lsp-server
- **[mlir-cmake]** MLIR CMake adds MLIR_CONFIG_IRDL_TO_CPP_EXE
  - Old: `No MLIR_CONFIG_IRDL_TO_CPP_EXE in CMakeLists.txt`
  - New: `set(MLIR_CONFIG_IRDL_TO_CPP_EXE mlir-irdl-to-cpp)`
  - Grep patterns: MLIR_CONFIG_IRDL_TO_CPP_EXE, CMakeLists.txt
- **[mlir-cmake]** MLIR CMake adds IRDLToCpp.cmake module
  - Old: `No IRDLToCpp.cmake`
  - New: `IRDLToCpp.cmake with add_irdl_to_cpp_target function`
  - Grep patterns: IRDLToCpp.cmake, add_irdl_to_cpp_target
- **[mlir-linalg]** Linalg Transforms adds BufferizationState forward declaration
  - Old: `No BufferizationState forward declaration in Linalg Transforms`
  - New: `class BufferizationState forward declaration`
  - Grep patterns: BufferizationState, Transforms.h
- **[mlir-llvm]** LLVM conversion pattern adds getStridedElementPtr method
  - Old: `No getStridedElementPtr in LLVM conversion pattern`
  - New: `Value getStridedElementPtr(MemRefType type, Value memRefDesc, ValueRange indices, ...)`
  - Grep patterns: getStridedElementPtr, Pattern.h

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: LLVM_ABI macro added to IR API for ABI stability
OLD_API: Various IR classes without LLVM_ABI annotation
NEW_API: Same classes with LLVM_ABI macro prefix
GREP_PATTERNS: LLVM_ABI, llvm/include/llvm/IR/
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Argument.h methods now marked with LLVM_ABI
OLD_API: Argument::hasNonNullAttr(), Argument::getDereferenceableBytes(), etc.
NEW_API: LLVM_ABI Argument::hasNonNullAttr(), LLVM_ABI Argument::getDereferenceableBytes(), etc.
GREP_PATTERNS: hasNonNullAttr, getDereferenceableBytes, Argument.h
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Attributes.h API marked with LLVM_ABI for stability
OLD_API: Attribute::get(), AttributeSet::get(), AttributeList::get()
NEW_API: LLVM_ABI Attribute::get(), LLVM_ABI AttributeSet::get(), LLVM_ABI AttributeList::get()
GREP_PATTERNS: Attribute::get, AttributeSet::get, AttributeList::get, Attributes.h
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Constants.h API marked with LLVM_ABI
OLD_API: ConstantInt::get(), ConstantFP::get(), ConstantArray::get()
NEW_API: LLVM_ABI ConstantInt::get(), LLVM_ABI ConstantFP::get(), LLVM_ABI ConstantArray::get()
GREP_PATTERNS: ConstantInt::get, ConstantFP::get, ConstantArray::get, Constants.h
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: ConstantRange API marked with LLVM_ABI
OLD_API: ConstantRange::makeAllowedICmpRegion(), ConstantRange::binaryOp()
NEW_API: LLVM_ABI ConstantRange::makeAllowedICmpRegion(), LLVM_ABI ConstantRange::binaryOp()
GREP_PATTERNS: ConstantRange::makeAllowedICmpRegion, ConstantRange::binaryOp, ConstantRange.h
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: BasicBlock.h API marked with LLVM_ABI
OLD_API: BasicBlock::getModule(), BasicBlock::splitBasicBlock()
NEW_API: LLVM_ABI BasicBlock::getModule(), LLVM_ABI BasicBlock::splitBasicBlock()
GREP_PATTERNS: BasicBlock::getModule, BasicBlock::splitBasicBlock, BasicBlock.h
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: DataLayout API marked with LLVM_ABI
OLD_API: DataLayout::getABITypeAlign(), DataLayout::getPointerSize()
NEW_API: LLVM_ABI DataLayout::getABITypeAlign(), LLVM_ABI DataLayout::getPointerSize()
GREP_PATTERNS: DataLayout::getABITypeAlign, DataLayout::getPointerSize, DataLayout.h
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: DIBuilder API marked with LLVM_ABI
OLD_API: DIBuilder::createBasicType(), DIBuilder::createFunction()
NEW_API: LLVM_ABI DIBuilder::createBasicType(), LLVM_ABI DIBuilder::createFunction()
GREP_PATTERNS: DIBuilder::createBasicType, DIBuilder::createFunction, DIBuilder.h
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: AutoUpgrade API marked with LLVM_ABI
OLD_API: UpgradeIntrinsicFunction(), UpgradeIntrinsicCall()
NEW_API: LLVM_ABI UpgradeIntrinsicFunction(), LLVM_ABI UpgradeIntrinsicCall()
GREP_PATTERNS: UpgradeIntrinsicFunction, UpgradeIntrinsicCall, AutoUpgrade.h
---

CATEGORY: breaking
COMPONENT: llvm-cmake
SUMMARY: ZSTD static library detection logic added to config-ix.cmake
OLD_API: set(LLVM_ENABLE_ZSTD ${zstd_FOUND})
NEW_API: Conditional logic checking LLVM_USE_STATIC_ZSTD and zstd::libzstd_static target
GREP_PATTERNS: LLVM_USE_STATIC_ZSTD, LLVM_ENABLE_ZSTD, config-ix.cmake
---

CATEGORY: breaking
COMPONENT: llvm-cmake
SUMMARY: CrossCompile.cmake CMAKE_MAKE_PROGRAM quoting fixed
OLD_API: -DCMAKE_MAKE_PROGRAM="${CMAKE_MAKE_PROGRAM}"
NEW_API: "-DCMAKE_MAKE_PROGRAM=${CMAKE_MAKE_PROGRAM}"
GREP_PATTERNS: CMAKE_MAKE_PROGRAM, CMAKE_C_COMPILER_LAUNCHER, CrossCompile.cmake
---

CATEGORY: breaking
COMPONENT: mlir-dataflow
SUMMARY: buildOperationEquivalentLatticeAnchor empty body syntax
OLD_API: virtual void buildOperationEquivalentLatticeAnchor(Operation *op) { return; }
NEW_API: virtual void buildOperationEquivalentLatticeAnchor(Operation *op) {}
GREP_PATTERNS: buildOperationEquivalentLatticeAnchor, DenseAnalysis.h, SparseAnalysis.h
---

CATEGORY: breaking
COMPONENT: mlir-dataflow
SUMMARY: initializeEquivalentLatticeAnchor empty body syntax
OLD_API: virtual void initializeEquivalentLatticeAnchor(Operation *top) { return; }
NEW_API: virtual void initializeEquivalentLatticeAnchor(Operation *top) {}
GREP_PATTERNS: initializeEquivalentLatticeAnchor, DataFlowFramework.h
---

CATEGORY: breaking
COMPONENT: mlir-amx
SUMMARY: AMX dialect refactored to use AMXIntrinsicOpInterface
OLD_API: class AMX_IntrOp<string mnemonic, int numResults, list<Trait> traits>
NEW_API: class AMX_Op with AMXIntrinsicOpInterface trait
GREP_PATTERNS: AMX_IntrOp, AMXIntrinsicOpInterface, AMX.td
---

CATEGORY: breaking
COMPONENT: mlir-amx
SUMMARY: AMX dialect now includes AMXInterfaces.td
OLD_API: AMX.td without AMXInterfaces.td include
NEW_API: include "mlir/Dialect/AMX/AMXInterfaces.td" in AMX.td
GREP_PATTERNS: AMXInterfaces.td, AMX.td, AMXDialect.h
---

CATEGORY: breaking
COMPONENT: mlir-amx
SUMMARY: AMX CMakeLists.txt refactored to use add_mlir_interface
OLD_API: mlir_tablegen(AMXConversions.inc -gen-llvmir-conversions)
NEW_API: add_mlir_interface(AMXInterfaces)
GREP_PATTERNS: add_mlir_interface, AMXInterfaces, AMX/CMakeLists.txt
---

CATEGORY: breaking
COMPONENT: mlir-arith
SUMMARY: Arith dialect adds scaling_extf and scaling_truncf operations
OLD_API: No scaling operations in arith dialect
NEW_API: arith.scaling_extf and arith.scaling_truncf with scale attributes
GREP_PATTERNS: scaling_extf, scaling_truncf, ArithOps.td
---

CATEGORY: breaking
COMPONENT: mlir-arith
SUMMARY: Arith dialect adds F8E8M0 expansion patterns
OLD_API: No F8E8M0 expansion support
NEW_API: populateExpandF8E8M0Patterns() in Arith Transforms
GREP_PATTERNS: populateExpandF8E8M0Patterns, populateExpandScalingExtTruncPatterns, Passes.h
---

CATEGORY: breaking
COMPONENT: mlir-armneon
SUMMARY: ArmNeon dialect adds TransformOps subdirectory
OLD_API: ArmNeon dialect without transform operations
NEW_API: ArmNeon/TransformOps with ArmNeonVectorTransformOps
GREP_PATTERNS: ArmNeonVectorTransformOps, TransformOps, ArmNeon/CMakeLists.txt
---

CATEGORY: breaking
COMPONENT: mlir-armsve
SUMMARY: ArmSVE dialect adds TransformOps subdirectory
OLD_API: ArmSVE dialect without transform operations
NEW_API: ArmSVE/TransformOps with ArmSVEVectorTransformOps
GREP_PATTERNS: ArmSVEVectorTransformOps, TransformOps, ArmSVE/CMakeLists.txt
---

CATEGORY: breaking
COMPONENT: mlir-armsve
SUMMARY: ArmSVE adds populateLowerContractionToSVEI8MMPatternPatterns
OLD_API: No SVE I8MM contraction lowering patterns
NEW_API: populateLowerContractionToSVEI8MMPatternPatterns() in Transforms.h
GREP_PATTERNS: populateLowerContractionToSVEI8MMPatternPatterns, ArmSVE/Transforms/Transforms.h
---

CATEGORY: breaking
COMPONENT: mlir-bufferization
SUMMARY: DeallocationState constructor now requires SymbolTableCollection
OLD_API: DeallocationState(Operation *op)
NEW_API: DeallocationState(Operation *op, SymbolTableCollection &symbolTables)
GREP_PATTERNS: DeallocationState, SymbolTableCollection, BufferDeallocationOpInterface.h
---

CATEGORY: breaking
COMPONENT: mlir-bufferization
SUMMARY: BufferizableOpInterface adds BufferizationState parameter
OLD_API: getBufferType(opOperand->get(), options, ...)
NEW_API: getBufferType(opOperand->get(), options, state, ...)
GREP_PATTERNS: getBufferType, BufferizationState, BufferizableOpInterface.h
---

CATEGORY: breaking
COMPONENT: mlir-bufferization
SUMMARY: Bufferization adds removeSymbol and insertSymbol utilities
OLD_API: No symbol manipulation utilities in BufferUtils
NEW_API: removeSymbol(Operation *op, BufferizationState &state), insertSymbol(Operation *op, BufferizationState &state)
GREP_PATTERNS: removeSymbol, insertSymbol, BufferUtils.h
---

CATEGORY: breaking
COMPONENT: mlir-bufferization
SUMMARY: deallocateBuffersOwnershipBased now returns LogicalResult
OLD_API: void deallocateBuffersOwnershipBased(FunctionOpInterface op, ...)
NEW_API: LogicalResult deallocateBuffersOwnershipBased(FunctionOpInterface op, ...)
GREP_PATTERNS: deallocateBuffersOwnershipBased, Passes.h
---

CATEGORY: breaking
COMPONENT: mlir-bufferization
SUMMARY: insertTensorCopies signature changed
OLD_API: LogicalResult insertTensorCopies(Operation *op, const AnalysisState &state)
NEW_API: LogicalResult insertTensorCopies(Operation *op, ...)
GREP_PATTERNS: insertTensorCopies, Transforms.h
---

CATEGORY: breaking
COMPONENT: mlir-dlti
SUMMARY: DLTI dialect adds function pointer alignment and legal int widths
OLD_API: No function pointer alignment or legal int widths in DLTI
NEW_API: getFunctionPointerAlignmentIdentifier(), getLegalIntWidthsIdentifier(), getFunctionPointerAlignment(), getLegalIntWidths()
GREP_PATTERNS: getFunctionPointerAlignmentIdentifier, getLegalIntWidthsIdentifier, DLTIAttrs.td
---

CATEGORY: breaking
COMPONENT: mlir-gpu
SUMMARY: GPU dialect documentation clarified for lowering targets
OLD_API: GPU ops with implicit lowering assumptions
NEW_API: GPU ops with explicit notes about SPIR-V and other lowering targets
GREP_PATTERNS: lowering to SPIR-V, GPUOps.td
---

CATEGORY: breaking
COMPONENT: mlir-llvm
SUMMARY: LLVM dialect adds reciprocal_estimates and prefer_vector_width attributes
OLD_API: LLVM ops without reciprocal_estimates or prefer_vector_width
NEW_API: OptionalAttr<StrAttr>:$reciprocal_estimates, OptionalAttr<StrAttr>:$prefer_vector_width
GREP_PATTERNS: reciprocal_estimates, prefer_vector_width, LLVMOps.td
---

CATEGORY: breaking
COMPONENT: mlir-nvvm
SUMMARY: NVVM barrier operations refactored with barrierId parameter
OLD_API: nvvm_barrier, nvvm_barrier_n without barrierId
NEW_API: barrierId parameter with default value 0
GREP_PATTERNS: nvvm_barrier, barrierId, NVVMOps.td
---

CATEGORY: breaking
COMPONENT: mlir-nvvm
SUMMARY: NVVM CvtFloatToTF32Op renamed to ConvertFloatToTF32Op
OLD_API: NVVM::CvtFloatToTF32Op
NEW_API: NVVM::ConvertFloatToTF32Op
GREP_PATTERNS: CvtFloatToTF32Op, ConvertFloatToTF32Op, NVVMOps.td
---

CATEGORY: breaking
COMPONENT: mlir-nvvm
SUMMARY: NVVM CVTFP6Type renamed to ConvertFP6Type
OLD_API: def CVTFP6Type, NVVM::CVTFP6Type
NEW_API: def ConvertFP6Type, NVVM::ConvertFP6Type
GREP_PATTERNS: CVTFP6Type, ConvertFP6Type, NVVMOps.td
---

CATEGORY: breaking
COMPONENT: mlir-nvvm
SUMMARY: NVVM CvtF32x2ToF6x2Op renamed to ConvertF32x2ToF6x2Op
OLD_API: NVVM::CvtF32x2ToF6x2Op
NEW_API: NVVM::ConvertF32x2ToF6x2Op
GREP_PATTERNS: CvtF32x2ToF6x2Op, ConvertF32x2ToF6x2Op, NVVMOps.td
---

CATEGORY: breaking
COMPONENT: mlir-nvvm
SUMMARY: NVVM CVTFP8Type renamed to ConvertFP8Type
OLD_API: def CVTFP8Type, NVVM::CVTFP8Type
NEW_API: def ConvertFP8Type, NVVM::ConvertFP8Type
GREP_PATTERNS: CVTFP8Type, ConvertFP8Type, NVVMOps.td
---

CATEGORY: breaking
COMPONENT: mlir-nvvm
SUMMARY: NVVM CvtF32x2ToF8x2Op renamed to ConvertF32x2ToF8x2Op
OLD_API: NVVM::CvtF32x2ToF8x2Op
NEW_API: NVVM::ConvertF32x2ToF8x2Op
GREP_PATTERNS: CvtF32x2ToF8x2Op, ConvertF32x2ToF8x2Op, NVVMOps.td
---

CATEGORY: breaking
COMPONENT: mlir-nvvm
SUMMARY: NVVM CvtF16x2ToF8x2Op renamed to ConvertF16x2ToF8x2Op
OLD_API: NVVM::CvtF16x2ToF8x2Op
NEW_API: NVVM::ConvertF16x2ToF8x2Op
GREP_PATTERNS: CvtF16x2ToF8x2Op, ConvertF16x2ToF8x2Op, NVVMOps.td
---

CATEGORY: breaking
COMPONENT: mlir-nvvm
SUMMARY: NVVM CvtBF16x2ToF8x2Op renamed to ConvertBF16x2ToF8x2Op
OLD_API: NVVM::CvtBF16x2ToF8x2Op
NEW_API: NVVM::ConvertBF16x2ToF8x2Op
GREP_PATTERNS: CvtBF16x2ToF8x2Op, ConvertBF16x2ToF8x2Op, NVVMOps.td
---

CATEGORY: breaking
COMPONENT: mlir-nvvm
SUMMARY: NVVM adds CpAsyncBulkPrefetchOp with evictPriority and l2CacheHint
OLD_API: No cp.async.bulk.prefetch operation
NEW_API: CpAsyncBulkPrefetchOp with CacheEvictionPriorityAttr and l2CacheHint
GREP_PATTERNS: CpAsyncBulkPrefetchOp, evictPriority, l2CacheHint, NVVMOps.td
---

CATEGORY: breaking
COMPONENT: mlir-nvvm
SUMMARY: NVVM DotAccumulate4WayType renamed to DotAccumulateType
OLD_API: def DotAccumulate4WayType, NVVM::DotAccumulate4WayType
NEW_API: def DotAccumulateType, NVVM::DotAccumulateType
GREP_PATTERNS: DotAccumulate4WayType, DotAccumulateType, NVVMOps.td
---

CATEGORY: breaking
COMPONENT: mlir-nvvm
SUMMARY: NVVM dot operations refactored to use getIntrinsicIDAndArgs
OLD_API: getIntrinsicID(NVVM::DotAccumulate4WayType, ...)
NEW_API: getIntrinsicIDAndArgs(Operation &op, LLVM::ModuleTranslation &mt, ...)
GREP_PATTERNS: getIntrinsicIDAndArgs, DotAccumulate4WayOp, DotAccumulate2WayOp, NVVMOps.td
---

CATEGORY: breaking
COMPONENT: mlir-scf
SUMMARY: SCFTilingResult now explicitly returns replacements
OLD_API: SCFTilingResult without explicit replacements field
NEW_API: SCFTilingResult with SmallVector<Value> replacements and SmallVector<Operation *> mergeOps
GREP_PATTERNS: SCFTilingResult, replacements, mergeOps, TileUsingInterface.h
---

CATEGORY: breaking
COMPONENT: mlir-scf
SUMMARY: TileUsingInterface parameter renamed from tileSize to tileSizes
OLD_API: ArrayRef<OpFoldResult> tileSize
NEW_API: ArrayRef<OpFoldResult> tileSizes
GREP_PATTERNS: tileSizes, tileSize, TileUsingInterface.h
---

CATEGORY: breaking
COMPONENT: mlir-spirv
SUMMARY: SPIRV GL operations documentation improved
OLD_API: SPIRV GL ops with minimal documentation
NEW_API: SPIRV GL ops with detailed result type and computation documentation
GREP_PATTERNS: Result Type and the type of x must be the same type, SPIRVGLOps.td
---

CATEGORY: breaking
COMPONENT: mlir-spirv
SUMMARY: SPIRV NonUniform operations documentation improved
OLD_API: SPIRV NonUniform ops with minimal documentation
NEW_API: SPIRV NonUniform ops with detailed result type and semantics documentation
GREP_PATTERNS: Result Type must be a Boolean type, SPIRVNonUniformOps.td
---

CATEGORY: breaking
COMPONENT: mlir-spirv
SUMMARY: CooperativeMatrixType now implements ShapedType interface
OLD_API: CooperativeMatrixType without ShapedType methods
NEW_API: CooperativeMatrixType with operator ShapedType(), getShape(), hasRank(), cloneWith()
GREP_PATTERNS: CooperativeMatrixType, ShapedType, SPIRVTypes.h
---

CATEGORY: breaking
COMPONENT: mlir-spirv
SUMMARY: SPIRV layout utilities add MatrixType support
OLD_API: decorateType without MatrixType handling
NEW_API: decorateType(spirv::MatrixType matrixType, Size &size, ...)
GREP_PATTERNS: decorateType, MatrixType, LayoutUtils.h
---

CATEGORY: breaking
COMPONENT: mlir-tensor
SUMMARY: Tensor dialect adds populateFoldCollapseExtractPatterns
OLD_API: No fold collapse extract patterns in tensor dialect
NEW_API: populateFoldCollapseExtractPatterns(RewritePatternSet &patterns)
GREP_PATTERNS: populateFoldCollapseExtractPatterns, Tensor.h
---

CATEGORY: breaking
COMPONENT: mlir-tensor
SUMMARY: Tensor dialect adds runtime operation verification
OLD_API: No runtime verification interface for tensor ops
NEW_API: registerRuntimeVerifiableOpInterfaceExternalModels() in RuntimeOpVerification.h
GREP_PATTERNS: registerRuntimeVerifiableOpInterfaceExternalModels, RuntimeOpVerification.h
---

CATEGORY: breaking
COMPONENT: mlir-tensor
SUMMARY: Tensor utilities add dropGivenUnitDims for CollapseShapeOp
OLD_API: No dropGivenUnitDims utility
NEW_API: CollapseShapeOp dropGivenUnitDims(OpBuilder &b, Location loc, Value src, ...)
GREP_PATTERNS: dropGivenUnitDims, Utils.h
---

CATEGORY: breaking
COMPONENT: mlir-tosa
SUMMARY: TOSA VariableOp refactored with parseVariableOpTypeOrInitialValue
OLD_API: parseTypeOrAttr(OpAsmParser &parser, TypeAttr &typeAttr, ...)
NEW_API: parseVariableOpTypeOrInitialValue(OpAsmParser &parser, ...)
GREP_PATTERNS: parseVariableOpTypeOrInitialValue, printVariableOpTypeOrInitialValue, TosaOps.h
---

CATEGORY: breaking
COMPONENT: mlir-tosa
SUMMARY: TOSA VariableOp adds getVariableType utility
OLD_API: No getVariableType utility for VariableOp
NEW_API: RankedTensorType getVariableType(VariableOp variableOp)
GREP_PATTERNS: getVariableType, VariableOp, TosaOps.h
---

CATEGORY: breaking
COMPONENT: mlir-transform
SUMMARY: Transform dialect applyToOne signature changed
OLD_API: ::mlir::DiagnosedSilenceableFailure applyToOne(::mlir::Operation *target, ...)
NEW_API: applyToOne signature updated (details in TransformOps.td)
GREP_PATTERNS: applyToOne, TransformOps.td
---

CATEGORY: breaking
COMPONENT: mlir-xegpu
SUMMARY: XeGPU block operation added to Passes
OLD_API: No block operation in XeGPU passes
NEW_API: Block XeGPU ops into smaller size pass
GREP_PATTERNS: Block XeGPU ops, Passes.td
---

CATEGORY: breaking
COMPONENT: mlir-xegpu
SUMMARY: XeGPU utilities add layout and extraction functions
OLD_API: No layout or extraction utilities in XeGPU
NEW_API: getLayoutName(), getLayoutAttr(), setLayoutAttr(), extractVectorsWithShapeFromValue(), etc.
GREP_PATTERNS: getLayoutName, getLayoutAttr, setLayoutAttr, XeGPUUtils.h
---

CATEGORY: breaking
COMPONENT: mlir-xegpu
SUMMARY: XeGPU adds structural type conversion for tensor types
OLD_API: No tensor type conversion in XeGPU
NEW_API: doSCFStructuralTypeConversionWithTensorType(Operation *op, ...)
GREP_PATTERNS: doSCFStructuralTypeConversionWithTensorType, XeGPUUtils.h
---

CATEGORY: breaking
COMPONENT: mlir-ir
SUMMARY: Builders add getF8E8M0Type() method
OLD_API: No getF8E8M0Type() in Builders
NEW_API: FloatType getF8E8M0Type()
GREP_PATTERNS: getF8E8M0Type, Builders.h
---

CATEGORY: breaking
COMPONENT: mlir-ir
SUMMARY: Constraints.td adds PropConstraint class
OLD_API: No PropConstraint in Constraints.td
NEW_API: class PropConstraint<Pred predicate, string summary, string interfaceTypeParam>
GREP_PATTERNS: PropConstraint, Constraints.td
---

CATEGORY: breaking
COMPONENT: mlir-ir
SUMMARY: Location.h adds findInstanceOfOrUnknown template method
OLD_API: No findInstanceOfOrUnknown in Location.h
NEW_API: LocationAttr findInstanceOfOrUnknown()
GREP_PATTERNS: findInstanceOfOrUnknown, Location.h
---

CATEGORY: breaking
COMPONENT: mlir-ir
SUMMARY: OperationSupport.h LLVM_MARK_AS_BITMASK_ENUM updated
OLD_API: LLVM_MARK_AS_BITMASK_ENUM(/* LargestValue = */ IgnoreLocations)
NEW_API: LLVM_MARK_AS_BITMASK_ENUM(/* LargestValue = */ IgnoreProperties)
GREP_PATTERNS: LLVM_MARK_AS_BITMASK_ENUM, IgnoreProperties, OperationSupport.h
---

CATEGORY: breaking
COMPONENT: mlir-ir
SUMMARY: Properties.td refactored with interfaceTypeParam
OLD_API: class Property<string storageTypeParam, string desc> with separate interfaceType
NEW_API: class Property<string storageTypeParam, string desc, string interfaceTypeParam>
GREP_PATTERNS: interfaceTypeParam, Properties.td
---

CATEGORY: breaking
COMPONENT: mlir-ir
SUMMARY: Properties.td StringProp uses interfaceTypeParam
OLD_API: class _cls_StringProp : Property<"std::string", "string">
NEW_API: class _cls_StringProp : Property<"std::string", "string", "::llvm::StringRef">
GREP_PATTERNS: _cls_StringProp, interfaceTypeParam, Properties.td
---

CATEGORY: breaking
COMPONENT: mlir-ir
SUMMARY: Properties.td ArrayProperty uses interfaceTypeParam
OLD_API: let interfaceType = "::llvm::ArrayRef<" # elem.storageType # ">"
NEW_API: Property with interfaceTypeParam in class definition
GREP_PATTERNS: ArrayProperty, interfaceTypeParam, Properties.td
---

CATEGORY: breaking
COMPONENT: mlir-ir
SUMMARY: Properties.td OptionalProperty uses interfaceTypeParam
OLD_API: let interfaceType = "std::optional<" # p.interfaceType # ">"
NEW_API: Property with interfaceTypeParam in class definition
GREP_PATTERNS: OptionalProperty, interfaceTypeParam, Properties.td
---

CATEGORY: breaking
COMPONENT: mlir-ir
SUMMARY: SymbolTable now uses virtual methods in SymbolTableCollection
OLD_API: Non-virtual lookupSymbolIn, lookupNearestSymbolFrom, getSymbolTable, invalidateSymbolTable
NEW_API: virtual lookupSymbolIn, lookupNearestSymbolFrom, getSymbolTable, invalidateSymbolTable
GREP_PATTERNS: SymbolTableCollection, virtual, lookupSymbolIn, SymbolTable.h
---

CATEGORY: breaking
COMPONENT: mlir-ir
SUMMARY: Value adds getNumUses, hasNUses, hasNUsesOrMore methods
OLD_API: No getNumUses, hasNUses, hasNUsesOrMore in Value
NEW_API: unsigned getNumUses(), bool hasNUses(unsigned n), bool hasNUsesOrMore(unsigned n)
GREP_PATTERNS: getNumUses, hasNUses, hasNUsesOrMore, Value.h
---

CATEGORY: breaking
COMPONENT: mlir-interfaces
SUMMARY: DataLayoutInterfaces adds function pointer alignment and legal int widths
OLD_API: No function pointer alignment or legal int widths in DataLayoutInterfaces
NEW_API: getDefaultFunctionPointerAlignment(), getDefaultLegalIntWidths(), getFunctionPointerAlignment(), getLegalIntWidths()
GREP_PATTERNS: getFunctionPointerAlignment, getLegalIntWidths, DataLayoutInterfaces.h
---

CATEGORY: breaking
COMPONENT: mlir-pass
SUMMARY: Pass::printAsTextualPipeline adds pretty parameter
OLD_API: void printAsTextualPipeline(raw_ostream &os)
NEW_API: void printAsTextualPipeline(raw_ostream &os, bool pretty = false)
GREP_PATTERNS: printAsTextualPipeline, pretty, Pass.h
---

CATEGORY: breaking
COMPONENT: mlir-pass
SUMMARY: PassManager::printAsTextualPipeline adds pretty parameter
OLD_API: void printAsTextualPipeline(raw_ostream &os) const
NEW_API: void printAsTextualPipeline(raw_ostream &os, bool pretty = false) const
GREP_PATTERNS: printAsTextualPipeline, pretty, PassManager.h
---

CATEGORY: breaking
COMPONENT: mlir-lsp
SUMMARY: LSP Protocol adds workDoneProgress capability
OLD_API: ServerCapabilities without workDoneProgress
NEW_API: bool workDoneProgress = false
GREP_PATTERNS: workDoneProgress, Protocol.h
---

CATEGORY: breaking
COMPONENT: mlir-lsp
SUMMARY: MLIR LSP server adds MlirLspRegistryFunction header
OLD_API: No MlirLspRegistryFunction.h
NEW_API: MlirLspRegistryFunction.h with DialectRegistryFn typedef
GREP_PATTERNS: MlirLspRegistryFunction, DialectRegistryFn, mlir-lsp-server
---

CATEGORY: breaking
COMPONENT: mlir-lsp
SUMMARY: MLIR LSP server main includes MlirLspRegistryFunction
OLD_API: MlirLspServerMain.h without MlirLspRegistryFunction include
NEW_API: #include "mlir/Tools/mlir-lsp-server/MlirLspRegistryFunction.h"
GREP_PATTERNS: MlirLspRegistryFunction, MlirLspServerMain.h
---

CATEGORY: breaking
COMPONENT: mlir-cmake
SUMMARY: MLIR CMake adds MLIR_CONFIG_IRDL_TO_CPP_EXE
OLD_API: No MLIR_CONFIG_IRDL_TO_CPP_EXE in CMakeLists.txt
NEW_API: set(MLIR_CONFIG_IRDL_TO_CPP_EXE mlir-irdl-to-cpp)
GREP_PATTERNS: MLIR_CONFIG_IRDL_TO_CPP_EXE, CMakeLists.txt
---

CATEGORY: breaking
COMPONENT: mlir-cmake
SUMMARY: MLIR CMake adds IRDLToCpp.cmake module
OLD_API: No IRDLToCpp.cmake
NEW_API: IRDLToCpp.cmake with add_irdl_to_cpp_target function
GREP_PATTERNS: IRDLToCpp.cmake, add_irdl_to_cpp_target
---

CATEGORY: breaking
COMPONENT: mlir-linalg
SUMMARY: Linalg Transforms adds BufferizationState forward declaration
OLD_API: No BufferizationState forward declaration in Linalg Transforms
NEW_API: class BufferizationState forward declaration
GREP_PATTERNS: BufferizationState, Transforms.h
---

CATEGORY: breaking
COMPONENT: mlir-llvm
SUMMARY: LLVM conversion pattern adds getStridedElementPtr method
OLD_API: No getStridedElementPtr in LLVM conversion pattern
NEW_API: Value getStridedElementPtr(MemRefType type, Value memRefDesc, ValueRange indices, ...)
GREP_PATTERNS: getStridedElementPtr, Pattern.h

---