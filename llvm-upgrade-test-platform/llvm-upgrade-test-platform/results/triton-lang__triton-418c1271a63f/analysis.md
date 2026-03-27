# LLVM Changelog Analysis
**From:** e12cbd8339b8
**To:** 8957e64a20fc

## Breaking Changes

- **[llvm-ir]** Attribute API requires LLVM_ABI annotations
  - Old: `static Attribute get(LLVMContext &Context, AttrKind Kind, uint64_t Val = 0)`
  - New: `LLVM_ABI static Attribute get(LLVMContext &Context, AttrKind Kind, uint64_t Val = 0)`
  - Grep patterns: Attribute::get, LLVM_ABI, llvm/include/llvm/IR/Attributes.h
- **[llvm-ir]** ConstantRange API requires LLVM_ABI annotations
  - Old: `ConstantRange makeGuaranteedNoWrapRegion(Instruction::BinaryOps BinOp, const ConstantRange &Other, unsigned NoWrapKind)`
  - New: `LLVM_ABI static ConstantRange makeGuaranteedNoWrapRegion(Instruction::BinaryOps BinOp, const ConstantRange &Other, unsigned NoWrapKind)`
  - Grep patterns: makeGuaranteedNoWrapRegion, makeExactNoWrapRegion, LLVM_ABI
- **[llvm-ir]** Constants API requires LLVM_ABI annotations
  - Old: `static Constant *get(Type *Ty, uint64_t V, bool IsSigned = false)`
  - New: `LLVM_ABI static Constant *get(Type *Ty, uint64_t V, bool IsSigned = false)`
  - Grep patterns: ConstantInt::get, ConstantFP::get, LLVM_ABI
- **[llvm-ir]** BasicBlock API requires LLVM_ABI annotations
  - Old: `explicit BasicBlock(LLVMContext &C, const Twine &Name = "", BasicBlock *InsertBefore = nullptr)`
  - New: `LLVM_ABI explicit BasicBlock(LLVMContext &C, const Twine &Name = "", BasicBlock *InsertBefore = nullptr)`
  - Grep patterns: BasicBlock::, LLVM_ABI, llvm/include/llvm/IR/BasicBlock.h
- **[llvm-ir]** DataLayout API requires LLVM_ABI annotations
  - Old: `explicit DataLayout(StringRef LayoutString)`
  - New: `LLVM_ABI explicit DataLayout(StringRef LayoutString)`
  - Grep patterns: DataLayout::, LLVM_ABI, llvm/include/llvm/IR/DataLayout.h
- **[llvm-ir]** DIBuilder API requires LLVM_ABI annotations
  - Old: `explicit DIBuilder(Module &M, bool AllowUnresolved = true, DICompileUnit *CU = nullptr)`
  - New: `LLVM_ABI explicit DIBuilder(Module &M, bool AllowUnresolved = true, DICompileUnit *CU = nullptr)`
  - Grep patterns: DIBuilder::, LLVM_ABI, llvm/include/llvm/IR/DIBuilder.h
- **[llvm-cmake]** LLVM_USE_STATIC_ZSTD CMake option handling changed
  - Old: `set(LLVM_ENABLE_ZSTD ${zstd_FOUND})`
  - New: `if(LLVM_USE_STATIC_ZSTD AND NOT TARGET zstd::libzstd_static) ... else() set(LLVM_ENABLE_ZSTD ${zstd_FOUND}) endif()`
  - Grep patterns: LLVM_USE_STATIC_ZSTD, LLVM_ENABLE_ZSTD, config-ix.cmake
- **[llvm-cmake]** CrossCompile.cmake CMAKE_MAKE_PROGRAM quoting changed
  - Old: `-DCMAKE_MAKE_PROGRAM="${CMAKE_MAKE_PROGRAM}"`
  - New: `"-DCMAKE_MAKE_PROGRAM=${CMAKE_MAKE_PROGRAM}"`
  - Grep patterns: CMAKE_MAKE_PROGRAM, CMAKE_C_COMPILER_LAUNCHER, CrossCompile.cmake
- **[mlir-dialect-amx]** AMX dialect refactored to use interfaces instead of separate IntrOp class
  - Old: `class AMX_IntrOp<string mnemonic, int numResults, list<Trait> traits = []>`
  - New: `class AMX_Op<string mnemonic, list<Trait> traits = []> with AMXIntrinsicOpInterface`
  - Grep patterns: AMX_IntrOp, AMXIntrinsicOpInterface, AMX.td
- **[mlir-dialect-amx]** AMX dialect CMakeLists.txt changed to use add_mlir_interface
  - Old: `set(LLVM_TARGET_DEFINITIONS AMX.td) mlir_tablegen(AMXConversions.inc -gen-llvmir-conversions) add_public_tablegen_target(MLIRAMXConversionsIncGen)`
  - New: `add_mlir_interface(AMXInterfaces) add_dependencies(MLIRAMXIncGen MLIRAMXInterfacesIncGen)`
  - Grep patterns: AMXConversions.inc, add_mlir_interface, AMX/CMakeLists.txt
- **[mlir-bufferization]** BufferizableOpInterface requires BufferizationState parameter
  - Old: `getBufferType(opOperand->get(), options)`
  - New: `getBufferType(opOperand->get(), options, state)`
  - Grep patterns: getBufferType, BufferizationState, BufferizableOpInterface.h
- **[mlir-bufferization]** DeallocationState constructor requires SymbolTableCollection parameter
  - Old: `DeallocationState(Operation *op)`
  - New: `DeallocationState(Operation *op, SymbolTableCollection &symbolTables)`
  - Grep patterns: DeallocationState, SymbolTableCollection, BufferDeallocationOpInterface.h
- **[mlir-bufferization]** insertTensorCopies signature changed to use BufferizationState
  - Old: `LogicalResult insertTensorCopies(Operation *op, const AnalysisState &state)`
  - New: `LogicalResult insertTensorCopies(Operation *op, const BufferizationState &state)`
  - Grep patterns: insertTensorCopies, BufferizationState, Transforms.h
- **[mlir-bufferization]** deallocateBuffersOwnershipBased return type changed
  - Old: `LogicalResult deallocateBuffersOwnershipBased(FunctionOpInterface op, ...)`
  - New: `LogicalResult deallocateBuffersOwnershipBased(FunctionOpInterface op, ...)`
  - Grep patterns: deallocateBuffersOwnershipBased, Passes.h
- **[mlir-dialect-llvmir]** NVVM dialect renamed CvtFloatToTF32Op to ConvertFloatToTF32Op
  - Old: `NVVM::CvtFloatToTF32Op`
  - New: `NVVM::ConvertFloatToTF32Op`
  - Grep patterns: CvtFloatToTF32Op, ConvertFloatToTF32Op, NVVMOps.td
- **[mlir-dialect-llvmir]** NVVM dialect renamed CVTFP6Type to ConvertFP6Type
  - Old: `NVVM::CVTFP6Type`
  - New: `NVVM::ConvertFP6Type`
  - Grep patterns: CVTFP6Type, ConvertFP6Type, NVVMOps.td
- **[mlir-dialect-llvmir]** NVVM dialect renamed CvtF32x2ToF6x2Op to ConvertF32x2ToF6x2Op
  - Old: `NVVM::CvtF32x2ToF6x2Op`
  - New: `NVVM::ConvertF32x2ToF6x2Op`
  - Grep patterns: CvtF32x2ToF6x2Op, ConvertF32x2ToF6x2Op, NVVMOps.td
- **[mlir-dialect-llvmir]** NVVM dialect renamed CVTFP8Type to ConvertFP8Type
  - Old: `NVVM::CVTFP8Type`
  - New: `NVVM::ConvertFP8Type`
  - Grep patterns: CVTFP8Type, ConvertFP8Type, NVVMOps.td
- **[mlir-dialect-llvmir]** NVVM dialect renamed CvtF32x2ToF8x2Op to ConvertF32x2ToF8x2Op
  - Old: `NVVM::CvtF32x2ToF8x2Op`
  - New: `NVVM::ConvertF32x2ToF8x2Op`
  - Grep patterns: CvtF32x2ToF8x2Op, ConvertF32x2ToF8x2Op, NVVMOps.td
- **[mlir-dialect-llvmir]** NVVM dialect renamed CvtF16x2ToF8x2Op to ConvertF16x2ToF8x2Op
  - Old: `NVVM::CvtF16x2ToF8x2Op`
  - New: `NVVM::ConvertF16x2ToF8x2Op`
  - Grep patterns: CvtF16x2ToF8x2Op, ConvertF16x2ToF8x2Op, NVVMOps.td
- **[mlir-dialect-llvmir]** NVVM dialect renamed CvtBF16x2ToF8x2Op to ConvertBF16x2ToF8x2Op
  - Old: `NVVM::CvtBF16x2ToF8x2Op`
  - New: `NVVM::ConvertBF16x2ToF8x2Op`
  - Grep patterns: CvtBF16x2ToF8x2Op, ConvertBF16x2ToF8x2Op, NVVMOps.td
- **[mlir-dialect-llvmir]** NVVM dialect renamed DotAccumulate4WayType to DotAccumulateType
  - Old: `NVVM::DotAccumulate4WayType`
  - New: `NVVM::DotAccumulateType`
  - Grep patterns: DotAccumulate4WayType, DotAccumulateType, NVVMOps.td
- **[mlir-dialect-llvmir]** NVVM dialect DotAccumulate ops now use getIntrinsicIDAndArgs
  - Old: `getIntrinsicID(NVVM::DotAccumulate4WayType a_type, NVVM::DotAccumulate4WayType b_type)`
  - New: `getIntrinsicIDAndArgs(Operation &op, LLVM::ModuleTranslation &mt, ...)`
  - Grep patterns: DotAccumulate4WayOp, DotAccumulate2WayOp, getIntrinsicIDAndArgs, NVVMOps.td
- **[mlir-dialect-rocdl]** ROCDL dialect refactored vector type definitions to use ROCDL_ConcreteVector
  - Old: `def ROCDL_V2I16Type : FixedVectorOfLengthAndType<[2], [I16]>`
  - New: `def ROCDL_V2I16Type : ROCDL_ConcreteVector<I16, 2>`
  - Grep patterns: ROCDL_ConcreteVector, FixedVectorOfLengthAndType, ROCDLOps.td
- **[mlir-dialect-rocdl]** ROCDL dialect refactored scale and convert operations with ScaleArgInfo
  - Old: `let summary = "Scale and convert f16 to packed fp8 using stochastic rounding"`
  - New: `class ScaleArgInfo<TypeConstraint argTyVal, string typeName>`
  - Grep patterns: ScaleArgInfo, stochastic rounding, ROCDLOps.td
- **[mlir-dialect-tosa]** TOSA dialect refactored VariableOp parsing and printing
  - Old: `ParseResult parseTypeOrAttr(OpAsmParser &parser, TypeAttr &typeAttr, Attribute &initialValue), void printTypeOrAttr(OpAsmPrinter &p, Operation *op, TypeAttr type, Attribute initialValue)`
  - New: `ParseResult parseVariableOpTypeOrInitialValue(...), void printVariableOpTypeOrInitialValue(...)`
  - Grep patterns: parseVariableOpTypeOrInitialValue, printVariableOpTypeOrInitialValue, TosaOps.h
- **[mlir-ir]** MLIR IR Properties system refactored with interfaceType parameter
  - Old: `class Property<string storageTypeParam = "", string desc = "">`
  - New: `class Property<string storageTypeParam = "", string desc = "", string interfaceTypeParam = storageTypeParam>`
  - Grep patterns: interfaceTypeParam, Property, Properties.td
- **[mlir-ir]** MLIR IR StringProp now uses interfaceType parameter
  - Old: `class _cls_StringProp : Property<"std::string", "string">`
  - New: `class _cls_StringProp : Property<"std::string", "string", "::llvm::StringRef">`
  - Grep patterns: _cls_StringProp, interfaceType, Properties.td
- **[mlir-ir]** MLIR IR ArrayProperty now uses interfaceType parameter
  - Old: `let interfaceType = "::llvm::ArrayRef<" # elem.storageType # ">"`
  - New: `Property<..., "::llvm::ArrayRef<" # elem.storageType # ">">`
  - Grep patterns: ArrayProperty, interfaceType, Properties.td
- **[mlir-ir]** MLIR IR OptionalProperty now uses interfaceType parameter
  - Old: `let interfaceType = "std::optional<" # p.interfaceType # ">"`
  - New: `Property<..., "optional " # p.summary, "std::optional<" # p.interfaceType # ">">`
  - Grep patterns: OptionalProperty, interfaceType, Properties.td
- **[mlir-ir]** MLIR SymbolTableCollection made virtual with override methods
  - Old: `Operation *lookupSymbolIn(Operation *symbolTableOp, StringAttr symbol)`
  - New: `virtual Operation *lookupSymbolIn(Operation *symbolTableOp, StringAttr symbol)`
  - Grep patterns: SymbolTableCollection, lookupSymbolIn, SymbolTable.h
- **[mlir-interfaces]** FunctionInterfaces eraseResult now returns LogicalResult
  - Old: `LogicalResult eraseResult(unsigned resultIndex)`
  - New: `::llvm::LogicalResult eraseResult(unsigned resultIndex)`
  - Grep patterns: eraseResult, LogicalResult, FunctionInterfaces.td
- **[mlir-lsp]** MLIR LSP server main function signature changed
  - Old: `llvm::LogicalResult MlirLspServerMain(int argc, char **argv, ...)`
  - New: `llvm::LogicalResult MlirLspServerMain(int argc, char **argv, ...) with MlirLspRegistryFunction.h include`
  - Grep patterns: MlirLspServerMain, MlirLspRegistryFunction.h
- **[mlir-dataflow]** DataFlow analysis framework virtual methods return empty instead of void
  - Old: `virtual void buildOperationEquivalentLatticeAnchor(Operation *op) { return; }`
  - New: `virtual void buildOperationEquivalentLatticeAnchor(Operation *op) {}`
  - Grep patterns: buildOperationEquivalentLatticeAnchor, DenseAnalysis.h, SparseAnalysis.h
- **[mlir-dataflow]** DataFlowFramework initializeEquivalentLatticeAnchor returns void instead of void
  - Old: `virtual void initializeEquivalentLatticeAnchor(Operation *top) { return; }`
  - New: `virtual void initializeEquivalentLatticeAnchor(Operation *top) {}`
  - Grep patterns: initializeEquivalentLatticeAnchor, DataFlowFramework.h
- **[mlir-analysis]** SliceAnalysis getBackwardSlice now returns LogicalResult
  - Old: `void getBackwardSlice(Operation *op, SetVector<Operation *> *backwardSlice, ...)`
  - New: `LogicalResult getBackwardSlice(Operation *op, SetVector<Operation *> *backwardSlice, ...)`
  - Grep patterns: getBackwardSlice, LogicalResult, SliceAnalysis.h
- **[mlir-ir]** MLIR IR OperationSupport changed LLVM_MARK_AS_BITMASK_ENUM largest value
  - Old: `LLVM_MARK_AS_BITMASK_ENUM(/* LargestValue = */ IgnoreLocations)`
  - New: `LLVM_MARK_AS_BITMASK_ENUM(/* LargestValue = */ IgnoreProperties)`
  - Grep patterns: LLVM_MARK_AS_BITMASK_

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: LLVM_ABI macro added to IR API for ABI stability
OLD_API: void someFunction()
NEW_API: LLVM_ABI void someFunction()
GREP_PATTERNS: LLVM_ABI, llvm/include/llvm/IR/
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Attribute API requires LLVM_ABI annotations
OLD_API: static Attribute get(LLVMContext &Context, AttrKind Kind, uint64_t Val = 0)
NEW_API: LLVM_ABI static Attribute get(LLVMContext &Context, AttrKind Kind, uint64_t Val = 0)
GREP_PATTERNS: Attribute::get, LLVM_ABI, llvm/include/llvm/IR/Attributes.h
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: ConstantRange API requires LLVM_ABI annotations
OLD_API: ConstantRange makeGuaranteedNoWrapRegion(Instruction::BinaryOps BinOp, const ConstantRange &Other, unsigned NoWrapKind)
NEW_API: LLVM_ABI static ConstantRange makeGuaranteedNoWrapRegion(Instruction::BinaryOps BinOp, const ConstantRange &Other, unsigned NoWrapKind)
GREP_PATTERNS: makeGuaranteedNoWrapRegion, makeExactNoWrapRegion, LLVM_ABI
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Constants API requires LLVM_ABI annotations
OLD_API: static Constant *get(Type *Ty, uint64_t V, bool IsSigned = false)
NEW_API: LLVM_ABI static Constant *get(Type *Ty, uint64_t V, bool IsSigned = false)
GREP_PATTERNS: ConstantInt::get, ConstantFP::get, LLVM_ABI
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: BasicBlock API requires LLVM_ABI annotations
OLD_API: explicit BasicBlock(LLVMContext &C, const Twine &Name = "", BasicBlock *InsertBefore = nullptr)
NEW_API: LLVM_ABI explicit BasicBlock(LLVMContext &C, const Twine &Name = "", BasicBlock *InsertBefore = nullptr)
GREP_PATTERNS: BasicBlock::, LLVM_ABI, llvm/include/llvm/IR/BasicBlock.h
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: DataLayout API requires LLVM_ABI annotations
OLD_API: explicit DataLayout(StringRef LayoutString)
NEW_API: LLVM_ABI explicit DataLayout(StringRef LayoutString)
GREP_PATTERNS: DataLayout::, LLVM_ABI, llvm/include/llvm/IR/DataLayout.h
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: DIBuilder API requires LLVM_ABI annotations
OLD_API: explicit DIBuilder(Module &M, bool AllowUnresolved = true, DICompileUnit *CU = nullptr)
NEW_API: LLVM_ABI explicit DIBuilder(Module &M, bool AllowUnresolved = true, DICompileUnit *CU = nullptr)
GREP_PATTERNS: DIBuilder::, LLVM_ABI, llvm/include/llvm/IR/DIBuilder.h
---

CATEGORY: breaking
COMPONENT: llvm-cmake
SUMMARY: LLVM_USE_STATIC_ZSTD CMake option handling changed
OLD_API: set(LLVM_ENABLE_ZSTD ${zstd_FOUND})
NEW_API: if(LLVM_USE_STATIC_ZSTD AND NOT TARGET zstd::libzstd_static) ... else() set(LLVM_ENABLE_ZSTD ${zstd_FOUND}) endif()
GREP_PATTERNS: LLVM_USE_STATIC_ZSTD, LLVM_ENABLE_ZSTD, config-ix.cmake
---

CATEGORY: breaking
COMPONENT: llvm-cmake
SUMMARY: CrossCompile.cmake CMAKE_MAKE_PROGRAM quoting changed
OLD_API: -DCMAKE_MAKE_PROGRAM="${CMAKE_MAKE_PROGRAM}"
NEW_API: "-DCMAKE_MAKE_PROGRAM=${CMAKE_MAKE_PROGRAM}"
GREP_PATTERNS: CMAKE_MAKE_PROGRAM, CMAKE_C_COMPILER_LAUNCHER, CrossCompile.cmake
---

CATEGORY: breaking
COMPONENT: mlir-dialect-amx
SUMMARY: AMX dialect refactored to use interfaces instead of separate IntrOp class
OLD_API: class AMX_IntrOp<string mnemonic, int numResults, list<Trait> traits = []>
NEW_API: class AMX_Op<string mnemonic, list<Trait> traits = []> with AMXIntrinsicOpInterface
GREP_PATTERNS: AMX_IntrOp, AMXIntrinsicOpInterface, AMX.td
---

CATEGORY: breaking
COMPONENT: mlir-dialect-amx
SUMMARY: AMX dialect CMakeLists.txt changed to use add_mlir_interface
OLD_API: set(LLVM_TARGET_DEFINITIONS AMX.td) mlir_tablegen(AMXConversions.inc -gen-llvmir-conversions) add_public_tablegen_target(MLIRAMXConversionsIncGen)
NEW_API: add_mlir_interface(AMXInterfaces) add_dependencies(MLIRAMXIncGen MLIRAMXInterfacesIncGen)
GREP_PATTERNS: AMXConversions.inc, add_mlir_interface, AMX/CMakeLists.txt
---

CATEGORY: breaking
COMPONENT: mlir-dialect-arith
SUMMARY: Arith dialect added scaling extension and truncation operations
OLD_API: N/A
NEW_API: arith.scaling_extf, arith.scaling_truncf operations with scale attributes
GREP_PATTERNS: scaling_extf, scaling_truncf, ArithOps.td
---

CATEGORY: breaking
COMPONENT: mlir-dialect-arith
SUMMARY: Arith dialect added F8E8M0 expansion patterns
OLD_API: N/A
NEW_API: populateExpandF8E8M0Patterns, populateExpandScalingExtTruncPatterns
GREP_PATTERNS: populateExpandF8E8M0Patterns, populateExpandScalingExtTruncPatterns, Passes.h
---

CATEGORY: breaking
COMPONENT: mlir-dialect-arm-neon
SUMMARY: ArmNeon dialect added TransformOps subdirectory
OLD_API: N/A
NEW_API: mlir/Dialect/ArmNeon/TransformOps/ArmNeonVectorTransformOps.h
GREP_PATTERNS: ArmNeonVectorTransformOps, TransformOps, CMakeLists.txt
---

CATEGORY: breaking
COMPONENT: mlir-dialect-arm-sve
SUMMARY: ArmSVE dialect added TransformOps subdirectory
OLD_API: N/A
NEW_API: mlir/Dialect/ArmSVE/TransformOps/ArmSVEVectorTransformOps.h
GREP_PATTERNS: ArmSVEVectorTransformOps, TransformOps, CMakeLists.txt
---

CATEGORY: breaking
COMPONENT: mlir-dialect-arm-sve
SUMMARY: ArmSVE dialect added populateLowerContractionToSVEI8MMPatternPatterns
OLD_API: N/A
NEW_API: void populateLowerContractionToSVEI8MMPatternPatterns(RewritePatternSet &patterns)
GREP_PATTERNS: populateLowerContractionToSVEI8MMPatternPatterns, Transforms.h
---

CATEGORY: breaking
COMPONENT: mlir-bufferization
SUMMARY: BufferizableOpInterface requires BufferizationState parameter
OLD_API: getBufferType(opOperand->get(), options)
NEW_API: getBufferType(opOperand->get(), options, state)
GREP_PATTERNS: getBufferType, BufferizationState, BufferizableOpInterface.h
---

CATEGORY: breaking
COMPONENT: mlir-bufferization
SUMMARY: DeallocationState constructor requires SymbolTableCollection parameter
OLD_API: DeallocationState(Operation *op)
NEW_API: DeallocationState(Operation *op, SymbolTableCollection &symbolTables)
GREP_PATTERNS: DeallocationState, SymbolTableCollection, BufferDeallocationOpInterface.h
---

CATEGORY: breaking
COMPONENT: mlir-bufferization
SUMMARY: BufferizationState class added to bufferization infrastructure
OLD_API: N/A
NEW_API: class BufferizationState
GREP_PATTERNS: BufferizationState, BufferizableOpInterface.h
---

CATEGORY: breaking
COMPONENT: mlir-bufferization
SUMMARY: insertTensorCopies signature changed to use BufferizationState
OLD_API: LogicalResult insertTensorCopies(Operation *op, const AnalysisState &state)
NEW_API: LogicalResult insertTensorCopies(Operation *op, const BufferizationState &state)
GREP_PATTERNS: insertTensorCopies, BufferizationState, Transforms.h
---

CATEGORY: breaking
COMPONENT: mlir-bufferization
SUMMARY: deallocateBuffersOwnershipBased return type changed
OLD_API: LogicalResult deallocateBuffersOwnershipBased(FunctionOpInterface op, ...)
NEW_API: LogicalResult deallocateBuffersOwnershipBased(FunctionOpInterface op, ...)
GREP_PATTERNS: deallocateBuffersOwnershipBased, Passes.h
---

CATEGORY: breaking
COMPONENT: mlir-bufferization
SUMMARY: Bufferization utilities added removeSymbol and insertSymbol functions
OLD_API: N/A
NEW_API: void removeSymbol(Operation *op, BufferizationState &state), void insertSymbol(Operation *op, BufferizationState &state)
GREP_PATTERNS: removeSymbol, insertSymbol, BufferUtils.h
---

CATEGORY: breaking
COMPONENT: mlir-dlti
SUMMARY: DLTI dialect added function pointer alignment and legal int widths identifiers
OLD_API: N/A
NEW_API: StringAttr getFunctionPointerAlignmentIdentifier(MLIRContext *context), StringAttr getLegalIntWidthsIdentifier(MLIRContext *context)
GREP_PATTERNS: getFunctionPointerAlignmentIdentifier, getLegalIntWidthsIdentifier, DLTIAttrs.td
---

CATEGORY: breaking
COMPONENT: mlir-dialect-llvmir
SUMMARY: NVVM dialect renamed CvtFloatToTF32Op to ConvertFloatToTF32Op
OLD_API: NVVM::CvtFloatToTF32Op
NEW_API: NVVM::ConvertFloatToTF32Op
GREP_PATTERNS: CvtFloatToTF32Op, ConvertFloatToTF32Op, NVVMOps.td
---

CATEGORY: breaking
COMPONENT: mlir-dialect-llvmir
SUMMARY: NVVM dialect renamed CVTFP6Type to ConvertFP6Type
OLD_API: NVVM::CVTFP6Type
NEW_API: NVVM::ConvertFP6Type
GREP_PATTERNS: CVTFP6Type, ConvertFP6Type, NVVMOps.td
---

CATEGORY: breaking
COMPONENT: mlir-dialect-llvmir
SUMMARY: NVVM dialect renamed CvtF32x2ToF6x2Op to ConvertF32x2ToF6x2Op
OLD_API: NVVM::CvtF32x2ToF6x2Op
NEW_API: NVVM::ConvertF32x2ToF6x2Op
GREP_PATTERNS: CvtF32x2ToF6x2Op, ConvertF32x2ToF6x2Op, NVVMOps.td
---

CATEGORY: breaking
COMPONENT: mlir-dialect-llvmir
SUMMARY: NVVM dialect renamed CVTFP8Type to ConvertFP8Type
OLD_API: NVVM::CVTFP8Type
NEW_API: NVVM::ConvertFP8Type
GREP_PATTERNS: CVTFP8Type, ConvertFP8Type, NVVMOps.td
---

CATEGORY: breaking
COMPONENT: mlir-dialect-llvmir
SUMMARY: NVVM dialect renamed CvtF32x2ToF8x2Op to ConvertF32x2ToF8x2Op
OLD_API: NVVM::CvtF32x2ToF8x2Op
NEW_API: NVVM::ConvertF32x2ToF8x2Op
GREP_PATTERNS: CvtF32x2ToF8x2Op, ConvertF32x2ToF8x2Op, NVVMOps.td
---

CATEGORY: breaking
COMPONENT: mlir-dialect-llvmir
SUMMARY: NVVM dialect renamed CvtF16x2ToF8x2Op to ConvertF16x2ToF8x2Op
OLD_API: NVVM::CvtF16x2ToF8x2Op
NEW_API: NVVM::ConvertF16x2ToF8x2Op
GREP_PATTERNS: CvtF16x2ToF8x2Op, ConvertF16x2ToF8x2Op, NVVMOps.td
---

CATEGORY: breaking
COMPONENT: mlir-dialect-llvmir
SUMMARY: NVVM dialect renamed CvtBF16x2ToF8x2Op to ConvertBF16x2ToF8x2Op
OLD_API: NVVM::CvtBF16x2ToF8x2Op
NEW_API: NVVM::ConvertBF16x2ToF8x2Op
GREP_PATTERNS: CvtBF16x2ToF8x2Op, ConvertBF16x2ToF8x2Op, NVVMOps.td
---

CATEGORY: breaking
COMPONENT: mlir-dialect-llvmir
SUMMARY: NVVM dialect added PrefetchOp with cache eviction priority
OLD_API: N/A
NEW_API: nvvm.cp.async.bulk.prefetch with OptionalAttr<CacheEvictionPriorityAttr>
GREP_PATTERNS: PrefetchOp, CacheEvictionPriorityAttr, NVVMOps.td
---

CATEGORY: breaking
COMPONENT: mlir-dialect-llvmir
SUMMARY: NVVM dialect added CpAsyncBulkPrefetchOp with getIntrinsicIDAndArgs
OLD_API: N/A
NEW_API: CpAsyncBulkPrefetchOp::getIntrinsicIDAndArgs, createSmemDescriptor
GREP_PATTERNS: CpAsyncBulkPrefetchOp, getIntrinsicIDAndArgs, NVVMOps.td
---

CATEGORY: breaking
COMPONENT: mlir-dialect-llvmir
SUMMARY: NVVM dialect renamed DotAccumulate4WayType to DotAccumulateType
OLD_API: NVVM::DotAccumulate4WayType
NEW_API: NVVM::DotAccumulateType
GREP_PATTERNS: DotAccumulate4WayType, DotAccumulateType, NVVMOps.td
---

CATEGORY: breaking
COMPONENT: mlir-dialect-llvmir
SUMMARY: NVVM dialect DotAccumulate ops now use getIntrinsicIDAndArgs
OLD_API: getIntrinsicID(NVVM::DotAccumulate4WayType a_type, NVVM::DotAccumulate4WayType b_type)
NEW_API: getIntrinsicIDAndArgs(Operation &op, LLVM::ModuleTranslation &mt, ...)
GREP_PATTERNS: DotAccumulate4WayOp, DotAccumulate2WayOp, getIntrinsicIDAndArgs, NVVMOps.td
---

CATEGORY: breaking
COMPONENT: mlir-dialect-rocdl
SUMMARY: ROCDL dialect refactored vector type definitions to use ROCDL_ConcreteVector
OLD_API: def ROCDL_V2I16Type : FixedVectorOfLengthAndType<[2], [I16]>
NEW_API: def ROCDL_V2I16Type : ROCDL_ConcreteVector<I16, 2>
GREP_PATTERNS: ROCDL_ConcreteVector, FixedVectorOfLengthAndType, ROCDLOps.td
---

CATEGORY: breaking
COMPONENT: mlir-dialect-rocdl
SUMMARY: ROCDL dialect added new vector type definitions
OLD_API: N/A
NEW_API: ROCDL_V2F32Type, ROCDL_V6I32Type, ROCDL_V8I32Type, ROCDL_V16F32Type, ROCDL_V32F16Type, ROCDL_V32BF16Type, ROCDL_V32F32Type
GREP_PATTERNS: ROCDL_V2F32Type, ROCDL_V6I32Type, ROCDL_V8I32Type, ROCDLOps.td
---

CATEGORY: breaking
COMPONENT: mlir-dialect-rocdl
SUMMARY: ROCDL dialect refactored scale and convert operations with ScaleArgInfo
OLD_API: let summary = "Scale and convert f16 to packed fp8 using stochastic rounding"
NEW_API: class ScaleArgInfo<TypeConstraint argTyVal, string typeName>
GREP_PATTERNS: ScaleArgInfo, stochastic rounding, ROCDLOps.td
---

CATEGORY: breaking
COMPONENT: mlir-dialect-openmp
SUMMARY: OpenMP dialect added private_needs_barrier attribute to parallel ops
OLD_API: type($private_vars), $private_syms) attr-dict
NEW_API: type($private_vars), $private_syms, $private_needs_barrier) attr-dict
GREP_PATTERNS: private_needs_barrier, OpenMPOps.td
---

CATEGORY: breaking
COMPONENT: mlir-dialect-spirv
SUMMARY: SPIRV CooperativeMatrixType now implements ShapedType interface
OLD_API: N/A
NEW_API: operator ShapedType() const, getShape(), hasRank(), cloneWith()
GREP_PATTERNS: CooperativeMatrixType, ShapedType, SPIRVTypes.h
---

CATEGORY: breaking
COMPONENT: mlir-dialect-spirv
SUMMARY: SPIRV LayoutUtils added MatrixType decoration support
OLD_API: N/A
NEW_API: static Type decorateType(spirv::MatrixType matrixType, Size &size, ...)
GREP_PATTERNS: decorateType, MatrixType, LayoutUtils.h
---

CATEGORY: breaking
COMPONENT: mlir-dialect-tensor
SUMMARY: Tensor dialect added populateFoldCollapseExtractPatterns
OLD_API: N/A
NEW_API: void populateFoldCollapseExtractPatterns(RewritePatternSet &patterns)
GREP_PATTERNS: populateFoldCollapseExtractPatterns, Tensor.h
---

CATEGORY: breaking
COMPONENT: mlir-dialect-tensor
SUMMARY: Tensor dialect added RuntimeOpVerification header
OLD_API: N/A
NEW_API: void registerRuntimeVerifiableOpInterfaceExternalModels(DialectRegistry &registry)
GREP_PATTERNS: RuntimeOpVerification.h, registerRuntimeVerifiableOpInterfaceExternalModels
---

CATEGORY: breaking
COMPONENT: mlir-dialect-tensor
SUMMARY: Tensor dialect added dropGivenUnitDims utility
OLD_API: N/A
NEW_API: CollapseShapeOp dropGivenUnitDims(OpBuilder &b, Location loc, Value src, ArrayRef<unsigned> unitDims)
GREP_PATTERNS: dropGivenUnitDims, Utils.h
---

CATEGORY: breaking
COMPONENT: mlir-dialect-tosa
SUMMARY: TOSA dialect refactored VariableOp parsing and printing
OLD_API: ParseResult parseTypeOrAttr(OpAsmParser &parser, TypeAttr &typeAttr, Attribute &initialValue), void printTypeOrAttr(OpAsmPrinter &p, Operation *op, TypeAttr type, Attribute initialValue)
NEW_API: ParseResult parseVariableOpTypeOrInitialValue(...), void printVariableOpTypeOrInitialValue(...)
GREP_PATTERNS: parseVariableOpTypeOrInitialValue, printVariableOpTypeOrInitialValue, TosaOps.h
---

CATEGORY: breaking
COMPONENT: mlir-dialect-tosa
SUMMARY: TOSA dialect added getVariableType utility
OLD_API: N/A
NEW_API: RankedTensorType getVariableType(VariableOp variableOp)
GREP_PATTERNS: getVariableType, TosaOps.h
---

CATEGORY: breaking
COMPONENT: mlir-dialect-tosa
SUMMARY: TOSA dialect added stringifyTypeInfo utility
OLD_API: N/A
NEW_API: static llvm::SmallString<7> stringifyTypeInfo(const TypeInfo &typeInfo)
GREP_PATTERNS: stringifyTypeInfo, TosaProfileCompliance.h
---

CATEGORY: breaking
COMPONENT: mlir-dialect-xegpu
SUMMARY: XeGPU dialect added blocking support for reduce, broadcast, transpose
OLD_API: N/A
NEW_API: block_size attribute for XeGPU ops
GREP_PATTERNS: block_size, XeGPUOps.td
---

CATEGORY: breaking
COMPONENT: mlir-dialect-xegpu
SUMMARY: XeGPU dialect added XeGPUUtils header with layout utilities
OLD_API: N/A
NEW_API: getLayoutName, getLayoutAttr, setLayoutAttr, setLayoutAttrs, extractVectorsWithShapeFromValue, createVectorWithShapeFromValues, doSCFStructuralTypeConversionWithTensorType
GREP_PATTERNS: XeGPUUtils.h, getLayoutName, getLayoutAttr
---

CATEGORY: breaking
COMPONENT: mlir-ir
SUMMARY: MLIR IR added F8E8M0 float type
OLD_API: N/A
NEW_API: FloatType getF8E8M0Type()
GREP_PATTERNS: getF8E8M0Type, F8E8M0, Builders.h
---

CATEGORY: breaking
COMPONENT: mlir-ir
SUMMARY: MLIR IR Properties system refactored with interfaceType parameter
OLD_API: class Property<string storageTypeParam = "", string desc = "">
NEW_API: class Property<string storageTypeParam = "", string desc = "", string interfaceTypeParam = storageTypeParam>
GREP_PATTERNS: interfaceTypeParam, Property, Properties.td
---

CATEGORY: breaking
COMPONENT: mlir-ir
SUMMARY: MLIR IR StringProp now uses interfaceType parameter
OLD_API: class _cls_StringProp : Property<"std::string", "string">
NEW_API: class _cls_StringProp : Property<"std::string", "string", "::llvm::StringRef">
GREP_PATTERNS: _cls_StringProp, interfaceType, Properties.td
---

CATEGORY: breaking
COMPONENT: mlir-ir
SUMMARY: MLIR IR ArrayProperty now uses interfaceType parameter
OLD_API: let interfaceType = "::llvm::ArrayRef<" # elem.storageType # ">"
NEW_API: Property<..., "::llvm::ArrayRef<" # elem.storageType # ">">
GREP_PATTERNS: ArrayProperty, interfaceType, Properties.td
---

CATEGORY: breaking
COMPONENT: mlir-ir
SUMMARY: MLIR IR OptionalProperty now uses interfaceType parameter
OLD_API: let interfaceType = "std::optional<" # p.interfaceType # ">"
NEW_API: Property<..., "optional " # p.summary, "std::optional<" # p.interfaceType # ">">
GREP_PATTERNS: OptionalProperty, interfaceType, Properties.td
---

CATEGORY: breaking
COMPONENT: mlir-ir
SUMMARY: MLIR SymbolTableCollection made virtual with override methods
OLD_API: Operation *lookupSymbolIn(Operation *symbolTableOp, StringAttr symbol)
NEW_API: virtual Operation *lookupSymbolIn(Operation *symbolTableOp, StringAttr symbol)
GREP_PATTERNS: SymbolTableCollection, virtual, lookupSymbolIn, SymbolTable.h
---

CATEGORY: breaking
COMPONENT: mlir-ir
SUMMARY: MLIR Value added getNumUses, hasNUses, hasNUsesOrMore methods
OLD_API: N/A
NEW_API: unsigned getNumUses() const, bool hasNUses(unsigned n) const, bool hasNUsesOrMore(unsigned n) const
GREP_PATTERNS: getNumUses, hasNUses, hasNUsesOrMore, Value.h
---

CATEGORY: breaking
COMPONENT: mlir-interfaces
SUMMARY: DataLayoutInterfaces added function pointer alignment and legal int widths
OLD_API: N/A
NEW_API: Attribute getDefaultFunctionPointerAlignment(DataLayoutEntryInterface entry), Attribute getDefaultLegalIntWidths(DataLayoutEntryInterface entry), Attribute getFunctionPointerAlignment() const, Attribute getLegalIntWidths() const
GREP_PATTERNS: getFunctionPointerAlignment, getLegalIntWidths, DataLayoutInterfaces.h
---

CATEGORY: breaking
COMPONENT: mlir-interfaces
SUMMARY: FunctionInterfaces eraseResult now returns LogicalResult
OLD_API: LogicalResult eraseResult(unsigned resultIndex)
NEW_API: ::llvm::LogicalResult eraseResult(unsigned resultIndex)
GREP_PATTERNS: eraseResult, LogicalResult, FunctionInterfaces.td
---

CATEGORY: breaking
COMPONENT: mlir-pass
SUMMARY: Pass printAsTextualPipeline added pretty parameter
OLD_API: void printAsTextualPipeline(raw_ostream &os)
NEW_API: void printAsTextualPipeline(raw_ostream &os, bool pretty = false)
GREP_PATTERNS: printAsTextualPipeline, pretty, Pass.h
---

CATEGORY: breaking
COMPONENT: mlir-pass
SUMMARY: PassManager printAsTextualPipeline added pretty parameter
OLD_API: void printAsTextualPipeline(raw_ostream &os) const
NEW_API: void printAsTextualPipeline(raw_ostream &os, bool pretty = false) const
GREP_PATTERNS: printAsTextualPipeline, pretty, PassManager.h
---

CATEGORY: breaking
COMPONENT: mlir-lsp
SUMMARY: LSP Protocol added workDoneProgress capability
OLD_API: N/A
NEW_API: bool workDoneProgress = false
GREP_PATTERNS: workDoneProgress, Protocol.h
---

CATEGORY: breaking
COMPONENT: mlir-lsp
SUMMARY: MLIR LSP server added MlirLspRegistryFunction header
OLD_API: N/A
NEW_API: using DialectRegistryFn = llvm::function_ref<void(DialectRegistry &)>
GREP_PATTERNS: MlirLspRegistryFunction.h, DialectRegistryFn
---

CATEGORY: breaking
COMPONENT: mlir-lsp
SUMMARY: MLIR LSP server main function signature changed
OLD_API: llvm::LogicalResult MlirLspServerMain(int argc, char **argv, ...)
NEW_API: llvm::LogicalResult MlirLspServerMain(int argc, char **argv, ...) with MlirLspRegistryFunction.h include
GREP_PATTERNS: MlirLspServerMain, MlirLspRegistryFunction.h
---

CATEGORY: breaking
COMPONENT: mlir-dataflow
SUMMARY: DataFlow analysis framework virtual methods return empty instead of void
OLD_API: virtual void buildOperationEquivalentLatticeAnchor(Operation *op) { return; }
NEW_API: virtual void buildOperationEquivalentLatticeAnchor(Operation *op) {}
GREP_PATTERNS: buildOperationEquivalentLatticeAnchor, DenseAnalysis.h, SparseAnalysis.h
---

CATEGORY: breaking
COMPONENT: mlir-dataflow
SUMMARY: SparseAnalysis added virtual visitCallOperation and visitCallableOperation methods
OLD_API: N/A
NEW_API: virtual LogicalResult visitCallOperation(...), virtual void visitCallableOperation(CallableOpInterface callable, ...), virtual LogicalResult visitCallableOperation(Operation *op, CallableOpInterface callable, ...)
GREP_PATTERNS: visitCallOperation, visitCallableOperation, SparseAnalysis.h
---

CATEGORY: breaking
COMPONENT: mlir-dataflow
SUMMARY: DataFlowFramework initializeEquivalentLatticeAnchor returns void instead of void
OLD_API: virtual void initializeEquivalentLatticeAnchor(Operation *top) { return; }
NEW_API: virtual void initializeEquivalentLatticeAnchor(Operation *top) {}
GREP_PATTERNS: initializeEquivalentLatticeAnchor, DataFlowFramework.h
---

CATEGORY: breaking
COMPONENT: mlir-analysis
SUMMARY: SliceAnalysis getBackwardSlice now returns LogicalResult
OLD_API: void getBackwardSlice(Operation *op, SetVector<Operation *> *backwardSlice, ...)
NEW_API: LogicalResult getBackwardSlice(Operation *op, SetVector<Operation *> *backwardSlice, ...)
GREP_PATTERNS: getBackwardSlice, LogicalResult, SliceAnalysis.h
---

CATEGORY: breaking
COMPONENT: mlir-conversion
SUMMARY: LLVMCommon Pattern added getStridedElementPtr method
OLD_API: N/A
NEW_API: Value getStridedElementPtr(MemRefType type, Value memRefDesc, ValueRange indices, ...)
GREP_PATTERNS: getStridedElementPtr, Pattern.h
---

CATEGORY: breaking
COMPONENT: mlir-linalg
SUMMARY: Linalg Transforms added BufferizationState forward declaration
OLD_API: N/A
NEW_API: class BufferizationState
GREP_PATTERNS: BufferizationState, Transforms.h
---

CATEGORY: breaking
COMPONENT: mlir-memref
SUMMARY: MemRef dialect added FlattenMemrefsPass
OLD_API: N/A
NEW_API: def FlattenMemrefsPass : Pass<"flatten-memref">
GREP_PATTERNS: FlattenMemrefsPass, flatten-memref, Passes.td
---

CATEGORY: breaking
COMPONENT: mlir-memref
SUMMARY: MemRef dialect added populateFlattenMemrefsPatterns
OLD_API: N/A
NEW_API: void populateFlattenMemrefsPatterns(RewritePatternSet &patterns)
GREP_PATTERNS: populateFlattenMemrefsPatterns, Transforms.h
---

CATEGORY: breaking
COMPONENT: mlir-cmake
SUMMARY: MLIR CMake added MLIR_CONFIG_IRDL_TO_CPP_EXE and IRDLToCpp.cmake
OLD_API: N/A
NEW_API: set(MLIR_CONFIG_IRDL_TO_CPP_EXE mlir-irdl-to-cpp), add_irdl_to_cpp_target function
GREP_PATTERNS: MLIR_CONFIG_IRDL_TO_CPP_EXE, IRDLToCpp.cmake, add_irdl_to_cpp_target
---

CATEGORY: breaking
COMPONENT: mlir-ir
SUMMARY: MLIR IR OperationSupport changed LLVM_MARK_AS_BITMASK_ENUM largest value
OLD_API: LLVM_MARK_AS_BITMASK_ENUM(/* LargestValue = */ IgnoreLocations)
NEW_API: LLVM_MARK_AS_BITMASK_ENUM(/* LargestValue = */ IgnoreProperties)
GREP_PATTERNS: LLVM_MARK_AS_BITMASK_