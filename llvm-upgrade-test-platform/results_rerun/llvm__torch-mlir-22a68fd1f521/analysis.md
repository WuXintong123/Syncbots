# LLVM Changelog Analysis
**From:** eda3e96b401a
**To:** 03f616eb3acf

## Breaking Changes

- **[llvm-cmake]** LLVM_USE_STATIC_ZSTD CMake option handling improved
  - Old: `set(LLVM_ENABLE_ZSTD ${zstd_FOUND})`
  - New: `if(LLVM_USE_STATIC_ZSTD AND NOT TARGET zstd::libzstd_static) ... else() set(LLVM_ENABLE_ZSTD ${zstd_FOUND}) endif()`
  - Grep patterns: LLVM_USE_STATIC_ZSTD, LLVM_ENABLE_ZSTD, zstd_FOUND
- **[llvm-cmake]** CMake variable quoting in CrossCompile.cmake for CMAKE_MAKE_PROGRAM
  - Old: `-DCMAKE_MAKE_PROGRAM="${CMAKE_MAKE_PROGRAM}"`
  - New: `"-DCMAKE_MAKE_PROGRAM=${CMAKE_MAKE_PROGRAM}"`
  - Grep patterns: CMAKE_MAKE_PROGRAM, CMAKE_C_COMPILER_LAUNCHER, CMAKE_CXX_COMPILER_LAUNCHER
- **[mlir-dialect-armneon]** ArmNeon dialect now has TransformOps subdirectory
  - Old: `mlir/include/mlir/Dialect/ArmNeon/CMakeLists.txt (no TransformOps)`
  - New: `mlir/include/mlir/Dialect/ArmNeon/CMakeLists.txt (add_subdirectory(TransformOps))`
  - Grep patterns: ArmNeonVectorTransformOps, registerTransformDialectExtension
- **[mlir-dialect-armsve]** ArmSVE dialect now has TransformOps subdirectory
  - Old: `mlir/include/mlir/Dialect/ArmSVE/CMakeLists.txt (no TransformOps)`
  - New: `mlir/include/mlir/Dialect/ArmSVE/CMakeLists.txt (add_subdirectory(TransformOps))`
  - Grep patterns: ArmSVEVectorTransformOps, registerTransformDialectExtension
- **[mlir-bufferization]** DeallocationState constructor now requires SymbolTableCollection parameter
  - Old: `DeallocationState(Operation *op)`
  - New: `DeallocationState(Operation *op, SymbolTableCollection &symbolTables)`
  - Grep patterns: DeallocationState::DeallocationState, SymbolTableCollection
- **[mlir-bufferization]** BufferizableOpInterface methods now require BufferizationState parameter
  - Old: `getBufferType(opOperand->get(), options, copy = true)`
  - New: `getBufferType(opOperand->get(), options, state, copy = true)`
  - Grep patterns: getBufferType, BufferizationState, BufferizableOpInterface
- **[mlir-nvvm]** NVVM dialect renames CvtFloatToTF32Op to ConvertFloatToTF32Op
  - Old: `NVVM::CvtFloatToTF32Op`
  - New: `NVVM::ConvertFloatToTF32Op`
  - Grep patterns: CvtFloatToTF32Op, ConvertFloatToTF32Op, CvtF32x2ToF6x2Op, ConvertF32x2ToF6x2Op
- **[mlir-nvvm]** NVVM dialect renames CVTFP6Type to ConvertFP6Type
  - Old: `NVVM::CVTFP6Type`
  - New: `NVVM::ConvertFP6Type`
  - Grep patterns: CVTFP6Type, ConvertFP6Type, CVTFP8Type, ConvertFP8Type
- **[mlir-nvvm]** NVVM dialect renames DotAccumulate4WayType to DotAccumulateType
  - Old: `NVVM::DotAccumulate4WayType`
  - New: `NVVM::DotAccumulateType`
  - Grep patterns: DotAccumulate4WayType, DotAccumulateType, DotAccumulate4WayOp, DotAccumulate2WayOp
- **[mlir-tosa]** TOSA dialect VariableOp parser/printer methods renamed
  - Old: `parseTypeOrAttr, printTypeOrAttr`
  - New: `parseVariableOpTypeOrInitialValue, printVariableOpTypeOrInitialValue`
  - Grep patterns: parseTypeOrAttr, printTypeOrAttr, parseVariableOpTypeOrInitialValue, getVariableType
- **[mlir-pass]** Pass pipeline printAsTextualPipeline now accepts pretty parameter
  - Old: `void printAsTextualPipeline(raw_ostream &os)`
  - New: `void printAsTextualPipeline(raw_ostream &os, bool pretty = false)`
  - Grep patterns: printAsTextualPipeline, pretty
- **[mlir-ir]** OperationSupport.h updates LLVM_MARK_AS_BITMASK_ENUM largest value
  - Old: `LLVM_MARK_AS_BITMASK_ENUM(/* LargestValue = */ IgnoreLocations)`
  - New: `LLVM_MARK_AS_BITMASK_ENUM(/* LargestValue = */ IgnoreProperties)`
  - Grep patterns: LLVM_MARK_AS_BITMASK_ENUM, IgnoreProperties
- **[mlir-ir]** Properties.td adds interfaceTypeParam to Property class
  - Old: `class Property<string storageTypeParam = "", string desc = "">`
  - New: `class Property<string storageTypeParam = "", string desc = "", string interfaceTypeParam = storageTypeParam>`
  - Grep patterns: Property, interfaceType, interfaceTypeParam, _cls_StringProp
- **[mlir-symboltable]** SymbolTableCollection methods now virtual
  - Old: `Operation *lookupSymbolIn(Operation *symbolTableOp, StringAttr symbol)`
  - New: `virtual Operation *lookupSymbolIn(Operation *symbolTableOp, StringAttr symbol)`
  - Grep patterns: SymbolTableCollection, lookupSymbolIn, lookupNearestSymbolFrom

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: LLVM_ABI macro added to IR API for ABI stability
OLD_API: AbstractCallSite(const Use *U)
NEW_API: LLVM_ABI AbstractCallSite(const Use *U)
GREP_PATTERNS: AbstractCallSite, LLVM_ABI
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: LLVM_ABI macro added to Argument class methods
OLD_API: bool hasNonNullAttr(bool AllowUndefOrPoison = true) const
NEW_API: LLVM_ABI bool hasNonNullAttr(bool AllowUndefOrPoison = true) const
GREP_PATTERNS: hasNonNullAttr, hasByValAttr, hasSwiftSelfAttr, LLVM_ABI
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: LLVM_ABI macro added to Attributes class methods
OLD_API: static bool canUseAsFnAttr(AttrKind Kind)
NEW_API: LLVM_ABI static bool canUseAsFnAttr(AttrKind Kind)
GREP_PATTERNS: canUseAsFnAttr, canUseAsParamAttr, Attribute::get, LLVM_ABI
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: LLVM_ABI macro added to Constant class methods
OLD_API: bool isNullValue() const
NEW_API: LLVM_ABI bool isNullValue() const
GREP_PATTERNS: isNullValue, isOneValue, isAllOnesValue, LLVM_ABI
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: LLVM_ABI macro added to ConstantRange class methods
OLD_API: explicit ConstantRange(uint32_t BitWidth, bool isFullSet)
NEW_API: LLVM_ABI explicit ConstantRange(uint32_t BitWidth, bool isFullSet)
GREP_PATTERNS: ConstantRange, isFullSet, isEmptySet, LLVM_ABI
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: LLVM_ABI macro added to Constants class factory methods
OLD_API: static ConstantInt *getTrue(LLVMContext &Context)
NEW_API: LLVM_ABI static ConstantInt *getTrue(LLVMContext &Context)
GREP_PATTERNS: ConstantInt::getTrue, ConstantInt::getFalse, LLVM_ABI
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: LLVM_ABI macro added to BasicBlock class methods
OLD_API: explicit BasicBlock(LLVMContext &C, const Twine &Name = "", BasicBlock *InsertBefore = nullptr)
NEW_API: LLVM_ABI explicit BasicBlock(LLVMContext &C, const Twine &Name = "", BasicBlock *InsertBefore = nullptr)
GREP_PATTERNS: BasicBlock::BasicBlock, removeFromParent, moveBefore, LLVM_ABI
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: LLVM_ABI macro added to DataLayout class methods
OLD_API: explicit DataLayout(StringRef LayoutString)
NEW_API: LLVM_ABI explicit DataLayout(StringRef LayoutString)
GREP_PATTERNS: DataLayout::DataLayout, getPointerABIAlignment, getABITypeAlign, LLVM_ABI
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: LLVM_ABI macro added to DIBuilder class methods
OLD_API: explicit DIBuilder(Module &M, bool AllowUnresolved = true, DICompileUnit *CU = nullptr)
NEW_API: LLVM_ABI explicit DIBuilder(Module &M, bool AllowUnresolved = true, DICompileUnit *CU = nullptr)
GREP_PATTERNS: DIBuilder::DIBuilder, createBasicType, createClassType, LLVM_ABI
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: LLVM_ABI macro added to AutoUpgrade functions
OLD_API: bool UpgradeIntrinsicFunction(Function *F, Function *&NewFn, bool CanUpgradeDebugIntrinsicsToRecords = true)
NEW_API: LLVM_ABI bool UpgradeIntrinsicFunction(Function *F, Function *&NewFn, bool CanUpgradeDebugIntrinsicsToRecords = true)
GREP_PATTERNS: UpgradeIntrinsicFunction, UpgradeIntrinsicCall, UpgradeModuleFlags, LLVM_ABI
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: LLVM_ABI macro added to DebugInfo functions
OLD_API: TinyPtrVector<DbgDeclareInst *> findDbgDeclares(Value *V)
NEW_API: LLVM_ABI TinyPtrVector<DbgDeclareInst *> findDbgDeclares(Value *V)
GREP_PATTERNS: findDbgDeclares, findDVRDeclares, StripDebugInfo, LLVM_ABI
---

---
CATEGORY: breaking
COMPONENT: llvm-cmake
SUMMARY: LLVM_USE_STATIC_ZSTD CMake option handling improved
OLD_API: set(LLVM_ENABLE_ZSTD ${zstd_FOUND})
NEW_API: if(LLVM_USE_STATIC_ZSTD AND NOT TARGET zstd::libzstd_static) ... else() set(LLVM_ENABLE_ZSTD ${zstd_FOUND}) endif()
GREP_PATTERNS: LLVM_USE_STATIC_ZSTD, LLVM_ENABLE_ZSTD, zstd_FOUND
---

---
CATEGORY: breaking
COMPONENT: llvm-cmake
SUMMARY: CMake variable quoting in CrossCompile.cmake for CMAKE_MAKE_PROGRAM
OLD_API: -DCMAKE_MAKE_PROGRAM="${CMAKE_MAKE_PROGRAM}"
NEW_API: "-DCMAKE_MAKE_PROGRAM=${CMAKE_MAKE_PROGRAM}"
GREP_PATTERNS: CMAKE_MAKE_PROGRAM, CMAKE_C_COMPILER_LAUNCHER, CMAKE_CXX_COMPILER_LAUNCHER
---

---
CATEGORY: breaking
COMPONENT: mlir-dialect-armneon
SUMMARY: ArmNeon dialect now has TransformOps subdirectory
OLD_API: mlir/include/mlir/Dialect/ArmNeon/CMakeLists.txt (no TransformOps)
NEW_API: mlir/include/mlir/Dialect/ArmNeon/CMakeLists.txt (add_subdirectory(TransformOps))
GREP_PATTERNS: ArmNeonVectorTransformOps, registerTransformDialectExtension
---

---
CATEGORY: breaking
COMPONENT: mlir-dialect-armsve
SUMMARY: ArmSVE dialect now has TransformOps subdirectory
OLD_API: mlir/include/mlir/Dialect/ArmSVE/CMakeLists.txt (no TransformOps)
NEW_API: mlir/include/mlir/Dialect/ArmSVE/CMakeLists.txt (add_subdirectory(TransformOps))
GREP_PATTERNS: ArmSVEVectorTransformOps, registerTransformDialectExtension
---

---
CATEGORY: breaking
COMPONENT: mlir-bufferization
SUMMARY: DeallocationState constructor now requires SymbolTableCollection parameter
OLD_API: DeallocationState(Operation *op)
NEW_API: DeallocationState(Operation *op, SymbolTableCollection &symbolTables)
GREP_PATTERNS: DeallocationState::DeallocationState, SymbolTableCollection
---

---
CATEGORY: breaking
COMPONENT: mlir-bufferization
SUMMARY: BufferizableOpInterface methods now require BufferizationState parameter
OLD_API: getBufferType(opOperand->get(), options, copy = true)
NEW_API: getBufferType(opOperand->get(), options, state, copy = true)
GREP_PATTERNS: getBufferType, BufferizationState, BufferizableOpInterface
---

---
CATEGORY: breaking
COMPONENT: mlir-nvvm
SUMMARY: NVVM dialect renames CvtFloatToTF32Op to ConvertFloatToTF32Op
OLD_API: NVVM::CvtFloatToTF32Op
NEW_API: NVVM::ConvertFloatToTF32Op
GREP_PATTERNS: CvtFloatToTF32Op, ConvertFloatToTF32Op, CvtF32x2ToF6x2Op, ConvertF32x2ToF6x2Op
---

---
CATEGORY: breaking
COMPONENT: mlir-nvvm
SUMMARY: NVVM dialect renames CVTFP6Type to ConvertFP6Type
OLD_API: NVVM::CVTFP6Type
NEW_API: NVVM::ConvertFP6Type
GREP_PATTERNS: CVTFP6Type, ConvertFP6Type, CVTFP8Type, ConvertFP8Type
---

---
CATEGORY: breaking
COMPONENT: mlir-nvvm
SUMMARY: NVVM dialect adds PrefetchOp and CpAsyncBulkPrefetchOp
OLD_API: (no prefetch operations)
NEW_API: NVVM::PrefetchOp, NVVM::CpAsyncBulkPrefetchOp with getIntrinsicIDAndArgs
GREP_PATTERNS: PrefetchOp, CpAsyncBulkPrefetchOp, getIntrinsicIDAndArgs, CacheEvictionPriorityAttr
---

---
CATEGORY: breaking
COMPONENT: mlir-nvvm
SUMMARY: NVVM dialect renames DotAccumulate4WayType to DotAccumulateType
OLD_API: NVVM::DotAccumulate4WayType
NEW_API: NVVM::DotAccumulateType
GREP_PATTERNS: DotAccumulate4WayType, DotAccumulateType, DotAccumulate4WayOp, DotAccumulate2WayOp
---

---
CATEGORY: breaking
COMPONENT: mlir-tosa
SUMMARY: TOSA dialect VariableOp parser/printer methods renamed
OLD_API: parseTypeOrAttr, printTypeOrAttr
NEW_API: parseVariableOpTypeOrInitialValue, printVariableOpTypeOrInitialValue
GREP_PATTERNS: parseTypeOrAttr, printTypeOrAttr, parseVariableOpTypeOrInitialValue, getVariableType
---

---
CATEGORY: breaking
COMPONENT: mlir-xegpu
SUMMARY: XeGPU dialect adds utility functions for layout attributes
OLD_API: (no layout utility functions)
NEW_API: getLayoutName, getLayoutAttr, setLayoutAttr, setLayoutAttrs, extractVectorsWithShapeFromValue, createVectorWithShapeFromValues
GREP_PATTERNS: getLayoutName, getLayoutAttr, setLayoutAttr, XeGPUUtils
---

---
CATEGORY: breaking
COMPONENT: mlir-pass
SUMMARY: Pass pipeline printAsTextualPipeline now accepts pretty parameter
OLD_API: void printAsTextualPipeline(raw_ostream &os)
NEW_API: void printAsTextualPipeline(raw_ostream &os, bool pretty = false)
GREP_PATTERNS: printAsTextualPipeline, pretty
---

---
CATEGORY: breaking
COMPONENT: mlir-ir
SUMMARY: OperationSupport.h updates LLVM_MARK_AS_BITMASK_ENUM largest value
OLD_API: LLVM_MARK_AS_BITMASK_ENUM(/* LargestValue = */ IgnoreLocations)
NEW_API: LLVM_MARK_AS_BITMASK_ENUM(/* LargestValue = */ IgnoreProperties)
GREP_PATTERNS: LLVM_MARK_AS_BITMASK_ENUM, IgnoreProperties
---

---
CATEGORY: breaking
COMPONENT: mlir-ir
SUMMARY: Properties.td adds interfaceTypeParam to Property class
OLD_API: class Property<string storageTypeParam = "", string desc = "">
NEW_API: class Property<string storageTypeParam = "", string desc = "", string interfaceTypeParam = storageTypeParam>
GREP_PATTERNS: Property, interfaceType, interfaceTypeParam, _cls_StringProp
---

---
CATEGORY: breaking
COMPONENT: mlir-symboltable
SUMMARY: SymbolTableCollection methods now virtual
OLD_API: Operation *lookupSymbolIn(Operation *symbolTableOp, StringAttr symbol)
NEW_API: virtual Operation *lookupSymbolIn(Operation *symbolTableOp, StringAttr symbol)
GREP_PATTERNS: SymbolTableCollection, lookupSymbolIn, lookupNearestSymbolFrom, virtual
---

---
CATEGORY: breaking
COMPONENT: mlir-ir
SUMMARY: Value class adds use counting methods
OLD_API: (no getNumUses, hasNUses, hasNUsesOrMore methods)
NEW_API: unsigned getNumUses() const, bool hasNUses(unsigned n) const, bool hasNUsesOrMore(unsigned n) const
GREP_PATTERNS: getNumUses, hasNUses, hasNUsesOrMore
---

---
CATEGORY: breaking
COMPONENT: mlir-datalayout
SUMMARY: DataLayoutInterfaces adds getLegalIntWidths method
OLD_API: (no getLegalIntWidths method)
NEW_API: Attribute getLegalIntWidths() const, Attribute getDefaultLegalIntWidths(DataLayoutEntryInterface entry)
GREP_PATTERNS: getLegalIntWidths, getDefaultLegalIntWidths, DataLayoutInterfaces
---

---
CATEGORY: breaking
COMPONENT: mlir-tensor
SUMMARY: Tensor dialect adds populateFoldCollapseExtractPatterns function
OLD_API: (no populateFoldCollapseExtractPatterns)
NEW_API: void populateFoldCollapseExtractPatterns(RewritePatternSet &patterns)
GREP_PATTERNS: populateFoldCollapseExtractPatterns, Tensor.h
---

---
CATEGORY: breaking
COMPONENT: mlir-tensor
SUMMARY: Tensor dialect adds RuntimeOpVerification header
OLD_API: (no RuntimeOpVerification.h)
NEW_API: mlir/Dialect/Tensor/Transforms/RuntimeOpVerification.h with registerRuntimeVerifiableOpInterfaceExternalModels
GREP_PATTERNS: RuntimeOpVerification, registerRuntimeVerifiableOpInterfaceExternalModels
---

---
CATEGORY: breaking
COMPONENT: mlir-lsp-server
SUMMARY: mlir-lsp-server adds MlirLspRegistryFunction header
OLD_API: (no MlirLspRegistryFunction.h)
NEW_API: mlir/Tools/mlir-lsp-server/MlirLspRegistryFunction.h with DialectRegistryFn typedef
GREP_PATTERNS: MlirLspRegistryFunction, DialectRegistryFn, MlirLspServerMain
---

---
CATEGORY: breaking
COMPONENT: mlir-dataflow
SUMMARY: SparseAnalysis adds visitCallOperation and visitCallableOperation methods
OLD_API: (no visitCallOperation, visitCallableOperation)
NEW_API: virtual LogicalResult visitCallOperation(...), virtual void visitCallableOperation(...)
GREP_PATTERNS: visitCallOperation, visitCallableOperation, SparseAnalysis
---

---
CATEGORY: breaking
COMPONENT: mlir-constraints
SUMMARY: Constraints.td adds PropConstraint class
OLD_API: (no PropConstraint)
NEW_API: class PropConstraint<Pred predicate, string summary = "", string interfaceTypeParam = "">
GREP_PATTERNS: PropConstraint, interfaceTypeParam
---

---
CATEGORY: breaking
COMPONENT: mlir-location
SUMMARY: Location.h adds findInstanceOfOrUnknown template method
OLD_API: (no findInstanceOfOrUnknown)
NEW_API: LocationAttr findInstanceOfOrUnknown()
GREP_PATTERNS: findInstanceOfOrUnknown, UnknownLoc
---