# LLVM Changelog Analysis
**From:** a854c266b984
**To:** 65e44b4301eb

## Breaking Changes

- **[mlir]** Linalg pack/unpack ops moved from tensor dialect to linalg dialect
  - Old: `tensor::PackOp, tensor::UnPackOp`
  - New: `linalg::PackOp, linalg::UnPackOp`
  - Grep patterns: tensor::PackOp, tensor::UnPackOp, lowerUnPack, packTranspose
- **[mlir]** Pass macro names standardized with Pass suffix
  - Old: `GEN_PASS_DECL_CONVERTAMDGPUTOROCDL`
  - New: `GEN_PASS_DECL_CONVERTAMDGPUTOROCDLPASS`
  - Grep patterns: GEN_PASS_DECL_CONVERT, GEN_PASS_DECL_TOSA, GEN_PASS_DECL_LOWER
- **[mlir]** Conversion pass factory function renamed
  - Old: `createPDLToPDLInterpPass`
  - New: `createConvertPDLToPDLInterpPass`
  - Grep patterns: createPDLToPDLInterpPass, PDLToPDLInterp
- **[mlir]** TOSA dialect enums and attributes now generated from tablegen
  - Old: `string-based tosa attributes`
  - New: `TosaEnums.h.inc generated enum types`
  - Grep patterns: TosaEnums, TosaAvailability, TosaProfileCompliance
- **[mlir]** Linalg relayout ops (pack/unpack) moved to separate tablegen file
  - Old: `tensor::PackOp in TensorOps.td`
  - New: `linalg::PackOp in LinalgRelayoutOps.td`
  - Grep patterns: LinalgRelayoutOps, Tensor_RelayoutOp, Linalg_RelayoutOp
- **[mlir]** Complex division conversion helpers extracted to separate header
  - Old: `inline division conversion in ComplexToLLVM/ComplexToStandard`
  - New: `mlir::complex::convertDivToLLVMUsingAlgebraic and variants in DivisionConverter.h`
  - Grep patterns: convertDivToLLVM, convertDivToStandard, DivisionConverter
- **[mlir]** Affine analysis graph API made const-correct
  - Old: `Node *getNode(unsigned id)`
  - New: `const Node *getNode(unsigned id) const; Node *getNode(unsigned id)`
  - Grep patterns: getNode, hasNode, writesToLiveInOrEscapingMemrefs, hasEdge, hasDependencePath
- **[mlir]** MemRef subview type inference methods return MemRefType instead of Type
  - Old: `static Type inferResultType(...)`
  - New: `static MemRefType inferResultType(...)`
  - Grep patterns: inferResultType, inferRankReducedResultType
- **[mlir]** Affine loop unroll pass now uses InterfacePass instead of OperationPass
  - Old: `createLoopUnrollPass returns OperationPass<func::FuncOp>`
  - New: `createLoopUnrollPass returns InterfacePass<FunctionOpInterface>`
  - Grep patterns: createLoopUnrollPass, InterfacePass, FunctionOpInterface
- **[mlir]** Tensor interface headers removed, functionality moved to Tensor.h
  - Old: `mlir/Dialect/Tensor/IR/TensorInterfaces.h.inc`
  - New: `mlir/Dialect/Tensor/IR/Tensor.h with hasFoldableTensorCastOperand`
  - Grep patterns: TensorInterfaces, hasFoldableTensorCastOperand, getUpdatedOperandsAfterCastOpFolding
- **[mlir]** TOSA zero point tensor type renamed to scalar tensor
  - Old: `Tosa_ZeroPointTensor`
  - New: `Tosa_ScalarTensor`
  - Grep patterns: Tosa_ZeroPointTensor, Tosa_ScalarTensor, Tosa_Rank0Tensor
- **[mlir]** TOSA profile and extension validation moved to separate header
  - Old: `inline validation in Passes.h`
  - New: `TosaProfileCompliance.h with TargetEnv and ProfileInfoDepot`
  - Grep patterns: TosaProfileCompliance, TargetEnv, ProfileInfoDepot, CheckCondition
- **[mlir]** Mesh dialect getMesh() now handles optional mesh attribute
  - Old: `::llvm::StringRef getMesh() const { return mesh.getValue(); }`
  - New: `::llvm::StringRef getMesh() const { return mesh ? mesh.getValue() : ""; }`
  - Grep patterns: getMesh, mesh.getValue
- **[mlir]** OpenACC ops now use acc::PointerLikeType for type checking
  - Old: `direct varPtr type usage`
  - New: `dyn_cast<acc::PointerLikeType> with accVar/var naming`
  - Grep patterns: PointerLikeType, accPtr, accVar, varPtr
- **[mlir]** EmitC dialect now uses variant-based replacement items
  - Old: `StringRef-only format string replacements`
  - New: `std::variant<StringRef, Placeholder> ReplacementItem`
  - Grep patterns: ReplacementItem, Placeholder, parseFormatString
- **[mlir]** DLTI dialect query method now takes optional emitError parameter
  - Old: `FailureOr<Attribute> query(Operation *op, ArrayRef<StringRef> keys)`
  - New: `FailureOr<Attribute> query(Operation *op, ArrayRef<StringRef> keys, bool emitError = false)`
  - Grep patterns: emitError
- **[mlir]** Math dialect adds erfc polynomial approximation pattern
  - Old: `no ErfcPolynomialApproximation pattern`
  - New: `ErfcPolynomialApproximation struct and populatePolynomialApproximateErfcPattern`
  - Grep patterns: ErfcPolynomialApproximation, populatePolynomialApproximateErfcPattern
- **[mlir]** SCF utils adds loopUnrollFull function
  - Old: `no loopUnrollFull`
  - New: `LogicalResult loopUnrollFull(scf::ForOp forOp)`
  - Grep patterns: loopUnrollFull
- **[mlir]** Linalg transforms now include pack/unpack folding patterns
  - Old: `no populateFoldIntoPackAndUnpackPatterns`
  - New: `populateFoldIntoPackAndUnpackPatterns, populateFoldPackUnpackIntoTensorEmptyPatterns, populateSimplifyPackAndUnpackPatterns`
  - Grep patterns: populateFoldIntoPackAndUnpackPatterns, populateFoldPackUnpackIntoTensorEmptyPatterns, populateSimplifyPackAndUnpackPatterns
- **[mlir]** Linalg utils adds pack/unpack inverse permutation helpers
  - Old: `no getPackInverseDestPerm, getUnPackInverseSrcPerm`
  - New: `SmallVector<int64_t> getPackInverseDestPerm(linalg::PackOp), getUnPackInverseSrcPerm variants`
  - Grep patterns: getPackInverseDestPerm, getUnPackInverseSrcPerm
- **[mlir]** Affine value map now has equality operators
  - Old: `no operator== or operator!=`
  - New: `bool operator==(const AffineValueMap &other) const; bool operator!=(const AffineValueMap &other) const`
  - Grep patterns: AffineValueMap, operator==, operator!=
- **[mlir]** Arith dialect adds sharding interface external models
  - Old: `no registerShardingInterfaceExternalModels`
  - New: `void registerShardingInterfaceExternalModels(DialectRegistry &registry)`
  - Grep patterns: registerShardingInterfaceExternalModels, ShardingInterfaceImpl
- **[mlir]** Bufferization interface adds mutual exclusion check
  - Old: `no insideMutuallyExclusiveRegions`
  - New: `bool insideMutuallyExclusiveRegions(Operation *op0, Operation *op1)`
  - Grep patterns: insideMutuallyExclusiveRegions
- **[mlir]** Bufferization deallocateBuffers function removed
  - Old: `LogicalResult deallocateBuffers(Operation *op)`
  - New: `removed`
  - Grep patterns: deallocateBuffers
- **[mlir]** Complex dialect now generates enum declarations
  - Old: `no ComplexEnums.h.inc`
  - New: `ComplexEnums.h.inc generated from tablegen`
  - Grep patterns: ComplexEnums, mlir_tablegen
- **[mlir]** GPU compilation interface adds command option tokenization
  - Old: `no tokenizeAndRemoveSuffixCmdOptions`
  - New: `std::pair<llvm::BumpPtrAllocator, SmallVector<const char *>> tokenizeAndRemoveSuffixCmdOptions(llvm::StringRef startsWith)`
  - Grep patterns: tokenizeAndRemoveSuffixCmdOptions, CompilationInterfaces
- **[mlir]** NVVM ops add intrinsic ID and command option support
  - Old: `no getIntrinsicID, hasCmdOptions`
  - New: `static llvm::Intrinsic::ID getIntrinsicID(Operation &op); bool hasCmdOptions() const`
  - Grep patterns: getIntrinsicID, hasCmdOptions, Tcgen05
- **[mlir]** ROCDL ops add getAccessedOperands method
  - Old: `no getAccessedOperands`
  - New: `::llvm::SmallVector<::mlir::Value> getAccessedOperands()`
  - Grep patterns: getAccessedOperands, ROCDLOps
- **[mlir]** Linalg generic op now has dynamic indexing maps support
  - Old: `static indexing maps only`
  - New: `hasDynamicIndexingMaps, getDefaultIndexingMaps, regionBuilder`
  - Grep patterns: hasDynamicIndexingMaps, getDefaultIndexingMaps, regionBuilder
- **[mlir]** Linalg generic op adds cast attribute
  - Old: `no cast attribute`
  - New: `DefaultValuedOptionalAttr<TypeFnAttr, "TypeFn::cast_signed">:$cast`
  - Grep patterns: cast_signed, TypeFnAttr
- **[mlir]** Linalg tiling interface adds pack/unpack support
  - Old: `no registerTilingInterfaceExternalModelsForPackUnPackOps`
  - New: `void registerTilingInterfaceExternalModelsForPackUnPackOps(DialectRegistry &registry)`
  - Grep patterns: registerTilingInterfaceExternalModelsForPackUnPackOps
- **[mlir]** Tensor utils dynOutDim parameter renamed to dynOutDims
  - Old: `SmallVector<Value> dynOutDim`
  - New: `SmallVector<Value> dynOutDims`
  - Grep patterns: dynOutDim, dynOutDims
- **[mlir]** Tensor pack/unpack utility functions removed
  - Old: `getPackInverseDestPerm, getUnPackInverseSrcPerm in tensor utils`
  - New: `moved to linalg utils`
  - Grep patterns: tensor::getPackInverseDestPerm, tensor::getUnPackInverseSrcPerm
- **[mlir]** Tensor pack/unpack pattern functions removed
  - Old: `populateSimplifyPackAndUnpackPatterns, populateFoldIntoPackAndUnpackPatterns in tensor transforms`
  - New: `moved to linalg transforms`
  - Grep patterns: tensor::populateSimplifyPackAndUnpackPatterns, tensor::populateFoldIntoPackAndUnpackPatterns
- **[mlir]** SPIRV dialect adds mesh operations
  - Old: `no SPIRVMeshOps`
  - New: `SPIRVMeshOps.td with mesh-related operations`
  - Grep patterns: SPIRVMeshOps, TaskPayloadWorkgroupEXT
- **[mlir]** SPIRV control flow ops documentation updated
  - Old: `OpDemoteToHelperInvocation description`
  - New: `Deprecated (use OpTerminateInvocation or OpDemoteToHelperInvocation)`
  - Grep patterns: OpDemoteToHelperInvocation, OpTerminateInvocation
- **[mlir]** Vector ops documentation clarifies dimension stretching
  - Old: `generic dimension documentation`
  - New: `clarifies stretching trailing dimension`
  - Grep patterns: stretching, trailing dimension
- **[mlir]** X86Vector ops add BF16 conversion
  - Old: `no BF16 conversion ops`
  - New: `packed single-precision to BF16 conversion`
  - Grep patterns: floating-point elements
- **[mlir]** XeGPU attrs parameter structure changed
  - Old: `OptionalParameter<"MemorySpaceAttr">:$memory_space, OptionalParameter<"IntegerAttr", "1">:$chunk_size`
  - New: `removed or restructured`
  - Grep patterns: XeGPUAttrs, memory_space
- **[mlir]** IR adds OpAsmAttrInterface
  - Old: `no OpAsmAttrInterface`
  - New: `OpAsmAttrInterface.h.inc generated from tablegen`
  - Grep patterns: OpAsmAttrInterface, OpAsmAttrInterface.h.inc
- **[mlir]** TypeID adds fallback type ID support
  - Old: `MLIR_DECLARE_EXPLICIT_TYPE_ID, MLIR_DEFINE_EXPLICIT_TYPE_ID`
  - New: `MLIR_DECLARE_EXPLICIT_SELF_OWNING_TYPE_ID, MLIR_DECLARE_EXPLICIT_FALLBACK_TYPE_ID, MLIR_USE_FALLBACK_TYPE_IDS`
  - Grep patterns: MLIR_DECLARE_EXPLICIT_TYPE_ID, MLIR_DEFINE_EXPLICIT_TYPE_ID, FallbackTypeIDResolver
- **[mlir]** TypeID adds is_fully_resolved compile-time check
  - Old: `static_assert(is_fully_resolved<T>::value, ...)`
  - New: `static_assert(is_fully_resolved<T>(), ...)`
  - Grep patterns: is_fully_resolved, is_fully_resolved_t
- **[mlir]** TypeID registerImplicitTypeID now marked LLVM_ALWAYS_EXPORT
  - Old: `static TypeID registerImplicitTypeID(StringRef name)`
  - New: `LLVM_ALWAYS_EXPORT static TypeID registerImplicitTypeID(StringRef name)`
  - Grep patterns: registerImplicitTypeID, LLVM_ALWAYS_EXPORT
- **[mlir]** DataFlow framework operators now const-correct
  - Old: `inline raw_ostream &operator<<(raw_ostream &os, ProgramPoint point)`
  - New: `inline raw_ostream &operator<<(raw_ostream &os, const ProgramPoint &point)`
  - Grep patterns: operator<<, ProgramPoint, LatticeAnchor
- **[mlir]** FlatLinearValueConstraints adds pretty printing methods
  - Old: `no dumpPretty, dumpRow`
  - New: `void dumpPretty() const; void dumpRow(ArrayRef<int64_t> row, bool fixedColWidth = true) const`
  - Grep patterns: dumpPretty, dumpRow
- **[mlir]** IntegerRangeAnalysis adds staticallyNonNegative helpers
  - Old: `no staticallyNonNegative`
  - New: `LogicalResult staticallyNonNegative(DataFlowSolver &solver, Operation *op); LogicalResult staticallyNonNegative(DataFlowSolver &solver, Value v)`
  - Grep patterns: staticallyNonNegative
- **[mlir]** Presburger IntegerRelation findConstraintWithNonZeroAt made const
  - Old: `bool findConstraintWithNonZeroAt(unsigned colIdx, bool isEq, unsigned *rowIdx)`
  - New: `bool findConstraintWithNonZeroAt(unsigned colIdx, bool isEq, unsigned *rowIdx) const`
  - Grep patterns: findConstraintWithNonZeroAt
- **[llvm]** SetOperations adds set_intersects template functions
  - Old: `no set_intersects`
  - New: `template <class S1Ty, class S2Ty> bool set_intersects(const S1Ty &S1, const S2Ty &S2)`
  - Grep patterns: set_intersects, set_intersects_impl
- **[llvm]** Constants getMul and related methods removed
  - Old: `static Constant *getMul(Constant *C1, Constant *C2, bool HasNUW = false, bool HasNSW = false); getNSWMul, getNUWMul`
  - New: `removed`
  - Grep patterns: getMul, getNSWMul, getNUWMul
- **[llvm]** DIBuilder insertDeclare and insertLabel signatures changed
  - Old: `DbgInstPtr insertDeclare(..., BasicBlock *InsertBB, Instruction *InsertBefore); DbgInstPtr insertLabel(..., BasicBlock *InsertBB, Instruction *InsertBefore)`
  - New: `removed or signature changed`
  - Grep patterns: insertDeclare, insertLabel, InsertBB, InsertBefore
- **[llvm]** DIBuilder insertDbgVariableRecord signature changed
  - Old: `void insertDbgVariableRecord(DbgVariableRecord *DVR, BasicBlock *InsertBB, bool InsertAtHead = false)`
  - New: `void insertDbgVariableRecord(DbgVariableRecord *DVR, ...)`
  - Grep patterns: insertDbgVariableRecord
- **[llvm]** DIBuilder insertDbgValueIntrinsic signatures changed
  - Old: `DbgInstPtr insertDbgValueIntrinsic(..., BasicBlock *InsertBB, ...); DbgInstPtr insertDbgValueIntrinsic(..., BasicBlock *InsertAtEnd)`
  - New: `signature changed`
  - Grep patterns: insertDbgValueIntrinsic
- **[llvm]** DIBuilder createArrayType signature changed
  - Old: `no createArrayType with Subscripts parameter`
  - New: `DICompositeType *createArrayType(DIScope *Scope, StringRef Name, DIFile *File, unsigned LineNumber, uint64_t Size, uint32_t AlignInBits, DIType *Ty, DINodeArray Subscripts)`
  - Grep patterns: createArrayType
- **[llvm]** IRBuilder constructor overloads changed
  - Old: `IRBuilder(LLVMContext &C, FolderTy Folder, InserterTy Inserter = InserterTy(), ...)`
  - New: `IRBuilder(LLVMContext &C, FolderTy Folder, InserterTy Inserter, ...); IRBuilder(LLVMContext &C, FolderTy Folder, MDNode *FPMathTag = nullptr, ArrayRef<OperandBundleDef> OpBundles = {})`
  - Grep patterns: IRBuilder, FolderTy, InserterTy
- **[llvm]** IRBuilder adds CreateDereferenceableAssumption method
  - Old: `no CreateDereferenceableAssumption`
  - New: `CallInst *CreateDereferenceableAssumption(Value *PtrValue, Value *SizeValue)`
  - Grep patterns: CreateDereferenceableAssumption
- **[llvm]** InstrTypes adds addRetAttrs and addParamAttrs methods
  - Old: `no addRetAttrs, addParamAttrs`
  - New: `void addRetAttrs(const AttrBuilder &B); void addParamAttrs(unsigned ArgNo, const AttrBuilder &B)`
  - Grep patterns: addRetAttrs, addParamAttrs
- **[llvm]** IntrinsicsNVVM adds StrJoin template class
  - Old: `no StrJoin`
  - New: `class StrJoin<string sep, list<string> str_list>`
  - Grep patterns: StrJoin
- **[llvm]** RuntimeLibcalls adds sincospi functions and changes float conversion names
  - Old: `FPEXT_F16_F32 "__gnu_h2f_ieee", FPROUND_F32_F16 "__gnu_f2h_ieee"`
  - New: `FPEXT_F16_F32 "__extendhfsf2", FPROUND_F32_F16 "__truncsfhf2", SINCOSPI_F32 "sincospif", SINCOSPI_F64 "sincospi", etc.`
  - Grep patterns: SINCOSPI, FPEXT_F16_F32, FPROUND_F32_F16, sincospif, extendhfsf2, truncsfhf2
- **[llvm]** DebugCounter auto reference changed
  - Old: `auto &C = Counters[Result]`
  - New: `auto &C = Counters[Result]`
  - Grep patterns: DebugCounter, Counters
- **[llvm]** Error.h removes AlignOf.h dependency
  - Old: `#include "llvm/Support/AlignOf.h"; AlignedCharArrayUnion<error_type> ErrorStorage`
  - New: `error_type ErrorStorage`
  - Grep patterns: AlignedCharArrayUnion, ErrorStorage
- **[llvm]** ErrorOr.h removes AlignOf.h dependency
  - Old: `#include "llvm/Support/AlignOf.h"; AlignedCharArrayUnion<std::error_code> ErrorStorage`
  - New: `std::error_code ErrorStorage`
  - Grep patterns: AlignedCharArrayUnion, ErrorStorage
- **[llvm]** ModRef.h adds errno and other memory effect methods
  - Old: `no errnoMemOnly, otherMemOnly, onlyAccessesErrnoMem`
  - New: `static MemoryEffectsBase errnoMemOnly(ModRefInfo MR = ModRefInfo::ModRef); static MemoryEffectsBase otherMemOnly(ModRefInfo MR = ModRefInfo::ModRef); bool onlyAccessesErrnoMem() const`
  - Grep patterns: errnoMemOnly, otherMemOnly, onlyAccessesErrnoMem
- **[llvm]** ScopedPrinter DelimitedScope now has virtual methods
  - Old: `struct DelimitedScope (forward declaration)`
  - New: `struct DelimitedScope with virtual ~DelimitedScope() and virtual void setPrinter(ScopedPrinter &W)`
  - Grep patterns: DelimitedScope, setPrinter
- **[llvm]** TrailingObjects.h removes AlignOf.h dependency
  - Old: `#include "llvm/Support/AlignOf.h"`
  - New: `removed`
  - Grep patterns: TrailingObjects, AlignOf
- **[llvm]** TypeName.h completely rewritten with constexpr support
  - Old: `getTypeNameImpl, getTypeName using __PRETTY_FUNCTION__/__FUNCSIG__`
  - New: `constexpr getTypeName with std::string_view and compile-time parsing`
  - Grep patterns: getTypeName, LLVM_GET_TYPE_NAME_CONSTEXPR, LLVM_GET_TYPE_NAME_STATIC_ASSERT
- **[cmake]** CMake adds getauxval symbol check
  - Old: `no HAVE_GETAUXVAL check`
  - New: `check_symbol_exists(getauxval sys/auxv.h HAVE_GETAUXVAL)`
  - Grep patterns: HAVE_GETAUXVAL, getauxval
- **[cmake]** CMake adds PDB file installation for tools
  - Old: `no PDB installation`
  - New: `if (LLVM_ENABLE_PDB) install(FILES $<TARGET_PDB_FILE:${name}> ...)`
  - Grep patterns: LLVM_ENABLE_PDB, TARGET_PDB_FILE
- **[cmake]** MLIRConfig.cmake removes MLIR_INCLUDE_DIR and MLIR_MAIN_SRC_DIR
  - Old: `set(MLIR_INCLUDE_DIR "@MLIR_INCLUDE_DIR@"); set(MLIR_MAIN_SRC_DIR "@MLIR_MAIN_SRC_DIR@")`
  - New: `removed`
  - Grep patterns: MLIR_INCLUDE_DIR, MLIR_MAIN_SRC_DIR
- **[cmake]** MLIRDetectPythonEnv adds virtual environment consistency check
  - Old: `no Python_FIND_VIRTUALENV / Python3_FIND_VIRTUALENV check`
  - New: `warning if only one of Python_FIND_VIRTUALENV or Python3_FIND_VIRTUALENV is defined`
  - Grep patterns: Python_FIND_VIRTUALENV, Python3_FIND_VIRTUALENV

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg pack/unpack ops moved from tensor dialect to linalg dialect
OLD_API: tensor::PackOp, tensor::UnPackOp
NEW_API: linalg::PackOp, linalg::UnPackOp
GREP_PATTERNS: tensor::PackOp, tensor::UnPackOp, lowerUnPack, packTranspose
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Pass macro names standardized with Pass suffix
OLD_API: GEN_PASS_DECL_CONVERTAMDGPUTOROCDL
NEW_API: GEN_PASS_DECL_CONVERTAMDGPUTOROCDLPASS
GREP_PATTERNS: GEN_PASS_DECL_CONVERT, GEN_PASS_DECL_TOSA, GEN_PASS_DECL_LOWER
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Conversion pass factory function renamed
OLD_API: createPDLToPDLInterpPass
NEW_API: createConvertPDLToPDLInterpPass
GREP_PATTERNS: createPDLToPDLInterpPass, PDLToPDLInterp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA dialect enums and attributes now generated from tablegen
OLD_API: string-based tosa attributes
NEW_API: TosaEnums.h.inc generated enum types
GREP_PATTERNS: TosaEnums, TosaAvailability, TosaProfileCompliance
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg relayout ops (pack/unpack) moved to separate tablegen file
OLD_API: tensor::PackOp in TensorOps.td
NEW_API: linalg::PackOp in LinalgRelayoutOps.td
GREP_PATTERNS: LinalgRelayoutOps, Tensor_RelayoutOp, Linalg_RelayoutOp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Complex division conversion helpers extracted to separate header
OLD_API: inline division conversion in ComplexToLLVM/ComplexToStandard
NEW_API: mlir::complex::convertDivToLLVMUsingAlgebraic and variants in DivisionConverter.h
GREP_PATTERNS: convertDivToLLVM, convertDivToStandard, DivisionConverter
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine analysis graph API made const-correct
OLD_API: Node *getNode(unsigned id)
NEW_API: const Node *getNode(unsigned id) const; Node *getNode(unsigned id)
GREP_PATTERNS: getNode, hasNode, writesToLiveInOrEscapingMemrefs, hasEdge, hasDependencePath
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRef subview type inference methods return MemRefType instead of Type
OLD_API: static Type inferResultType(...)
NEW_API: static MemRefType inferResultType(...)
GREP_PATTERNS: inferResultType, inferRankReducedResultType
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine loop unroll pass now uses InterfacePass instead of OperationPass
OLD_API: createLoopUnrollPass returns OperationPass<func::FuncOp>
NEW_API: createLoopUnrollPass returns InterfacePass<FunctionOpInterface>
GREP_PATTERNS: createLoopUnrollPass, InterfacePass, FunctionOpInterface
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tensor interface headers removed, functionality moved to Tensor.h
OLD_API: mlir/Dialect/Tensor/IR/TensorInterfaces.h.inc
NEW_API: mlir/Dialect/Tensor/IR/Tensor.h with hasFoldableTensorCastOperand
GREP_PATTERNS: TensorInterfaces, hasFoldableTensorCastOperand, getUpdatedOperandsAfterCastOpFolding
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA zero point tensor type renamed to scalar tensor
OLD_API: Tosa_ZeroPointTensor
NEW_API: Tosa_ScalarTensor
GREP_PATTERNS: Tosa_ZeroPointTensor, Tosa_ScalarTensor, Tosa_Rank0Tensor
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA profile and extension validation moved to separate header
OLD_API: inline validation in Passes.h
NEW_API: TosaProfileCompliance.h with TargetEnv and ProfileInfoDepot
GREP_PATTERNS: TosaProfileCompliance, TargetEnv, ProfileInfoDepot, CheckCondition
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Mesh dialect getMesh() now handles optional mesh attribute
OLD_API: ::llvm::StringRef getMesh() const { return mesh.getValue(); }
NEW_API: ::llvm::StringRef getMesh() const { return mesh ? mesh.getValue() : ""; }
GREP_PATTERNS: getMesh, mesh.getValue
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC ops now use acc::PointerLikeType for type checking
OLD_API: direct varPtr type usage
NEW_API: dyn_cast<acc::PointerLikeType> with accVar/var naming
GREP_PATTERNS: PointerLikeType, accPtr, accVar, varPtr
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: EmitC dialect now uses variant-based replacement items
OLD_API: StringRef-only format string replacements
NEW_API: std::variant<StringRef, Placeholder> ReplacementItem
GREP_PATTERNS: ReplacementItem, Placeholder, parseFormatString
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DLTI dialect query method now takes optional emitError parameter
OLD_API: FailureOr<Attribute> query(Operation *op, ArrayRef<StringRef> keys)
NEW_API: FailureOr<Attribute> query(Operation *op, ArrayRef<StringRef> keys, bool emitError = false)
GREP_PATTERNS: DLTI, query, emitError
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Math dialect adds erfc polynomial approximation pattern
OLD_API: no ErfcPolynomialApproximation pattern
NEW_API: ErfcPolynomialApproximation struct and populatePolynomialApproximateErfcPattern
GREP_PATTERNS: ErfcPolynomialApproximation, populatePolynomialApproximateErfcPattern
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SCF utils adds loopUnrollFull function
OLD_API: no loopUnrollFull
NEW_API: LogicalResult loopUnrollFull(scf::ForOp forOp)
GREP_PATTERNS: loopUnrollFull
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg transforms now include pack/unpack folding patterns
OLD_API: no populateFoldIntoPackAndUnpackPatterns
NEW_API: populateFoldIntoPackAndUnpackPatterns, populateFoldPackUnpackIntoTensorEmptyPatterns, populateSimplifyPackAndUnpackPatterns
GREP_PATTERNS: populateFoldIntoPackAndUnpackPatterns, populateFoldPackUnpackIntoTensorEmptyPatterns, populateSimplifyPackAndUnpackPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg utils adds pack/unpack inverse permutation helpers
OLD_API: no getPackInverseDestPerm, getUnPackInverseSrcPerm
NEW_API: SmallVector<int64_t> getPackInverseDestPerm(linalg::PackOp), getUnPackInverseSrcPerm variants
GREP_PATTERNS: getPackInverseDestPerm, getUnPackInverseSrcPerm
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine value map now has equality operators
OLD_API: no operator== or operator!=
NEW_API: bool operator==(const AffineValueMap &other) const; bool operator!=(const AffineValueMap &other) const
GREP_PATTERNS: AffineValueMap, operator==, operator!=
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Arith dialect adds sharding interface external models
OLD_API: no registerShardingInterfaceExternalModels
NEW_API: void registerShardingInterfaceExternalModels(DialectRegistry &registry)
GREP_PATTERNS: registerShardingInterfaceExternalModels, ShardingInterfaceImpl
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Bufferization interface adds mutual exclusion check
OLD_API: no insideMutuallyExclusiveRegions
NEW_API: bool insideMutuallyExclusiveRegions(Operation *op0, Operation *op1)
GREP_PATTERNS: insideMutuallyExclusiveRegions
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Bufferization deallocateBuffers function removed
OLD_API: LogicalResult deallocateBuffers(Operation *op)
NEW_API: removed
GREP_PATTERNS: deallocateBuffers
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Complex dialect now generates enum declarations
OLD_API: no ComplexEnums.h.inc
NEW_API: ComplexEnums.h.inc generated from tablegen
GREP_PATTERNS: ComplexEnums, mlir_tablegen
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPU compilation interface adds command option tokenization
OLD_API: no tokenizeAndRemoveSuffixCmdOptions
NEW_API: std::pair<llvm::BumpPtrAllocator, SmallVector<const char *>> tokenizeAndRemoveSuffixCmdOptions(llvm::StringRef startsWith)
GREP_PATTERNS: tokenizeAndRemoveSuffixCmdOptions, CompilationInterfaces
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM ops add intrinsic ID and command option support
OLD_API: no getIntrinsicID, hasCmdOptions
NEW_API: static llvm::Intrinsic::ID getIntrinsicID(Operation &op); bool hasCmdOptions() const
GREP_PATTERNS: getIntrinsicID, hasCmdOptions, Tcgen05
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ROCDL ops add getAccessedOperands method
OLD_API: no getAccessedOperands
NEW_API: ::llvm::SmallVector<::mlir::Value> getAccessedOperands()
GREP_PATTERNS: getAccessedOperands, ROCDLOps
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg elementwise ops extended with new operations
OLD_API: limited elementwise operation set
NEW_API: extended with unary, binary, ternary operations and ElementwiseArityGroup
GREP_PATTERNS: ElementwiseArityGroup, ElementwiseKind, getArityGroup
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg generic op now has dynamic indexing maps support
OLD_API: static indexing maps only
NEW_API: hasDynamicIndexingMaps, getDefaultIndexingMaps, regionBuilder
GREP_PATTERNS: hasDynamicIndexingMaps, getDefaultIndexingMaps, regionBuilder
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg generic op adds cast attribute
OLD_API: no cast attribute
NEW_API: DefaultValuedOptionalAttr<TypeFnAttr, "TypeFn::cast_signed">:$cast
GREP_PATTERNS: cast_signed, TypeFnAttr
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg tiling interface adds pack/unpack support
OLD_API: no registerTilingInterfaceExternalModelsForPackUnPackOps
NEW_API: void registerTilingInterfaceExternalModelsForPackUnPackOps(DialectRegistry &registry)
GREP_PATTERNS: registerTilingInterfaceExternalModelsForPackUnPackOps
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tensor utils dynOutDim parameter renamed to dynOutDims
OLD_API: SmallVector<Value> dynOutDim
NEW_API: SmallVector<Value> dynOutDims
GREP_PATTERNS: dynOutDim, dynOutDims
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tensor pack/unpack utility functions removed
OLD_API: getPackInverseDestPerm, getUnPackInverseSrcPerm in tensor utils
NEW_API: moved to linalg utils
GREP_PATTERNS: tensor::getPackInverseDestPerm, tensor::getUnPackInverseSrcPerm
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tensor pack/unpack pattern functions removed
OLD_API: populateSimplifyPackAndUnpackPatterns, populateFoldIntoPackAndUnpackPatterns in tensor transforms
NEW_API: moved to linalg transforms
GREP_PATTERNS: tensor::populateSimplifyPackAndUnpackPatterns, tensor::populateFoldIntoPackAndUnpackPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV dialect adds mesh operations
OLD_API: no SPIRVMeshOps
NEW_API: SPIRVMeshOps.td with mesh-related operations
GREP_PATTERNS: SPIRVMeshOps, TaskPayloadWorkgroupEXT
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV control flow ops documentation updated
OLD_API: OpDemoteToHelperInvocation description
NEW_API: Deprecated (use OpTerminateInvocation or OpDemoteToHelperInvocation)
GREP_PATTERNS: OpDemoteToHelperInvocation, OpTerminateInvocation
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector ops documentation clarifies dimension stretching
OLD_API: generic dimension documentation
NEW_API: clarifies stretching trailing dimension
GREP_PATTERNS: stretching, trailing dimension
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: X86Vector ops add BF16 conversion
OLD_API: no BF16 conversion ops
NEW_API: packed single-precision to BF16 conversion
GREP_PATTERNS: BF16, floating-point elements
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU attrs parameter structure changed
OLD_API: OptionalParameter<"MemorySpaceAttr">:$memory_space, OptionalParameter<"IntegerAttr", "1">:$chunk_size
NEW_API: removed or restructured
GREP_PATTERNS: XeGPUAttrs, memory_space, chunk_size
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR adds OpAsmAttrInterface
OLD_API: no OpAsmAttrInterface
NEW_API: OpAsmAttrInterface.h.inc generated from tablegen
GREP_PATTERNS: OpAsmAttrInterface, OpAsmAttrInterface.h.inc
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TypeID adds fallback type ID support
OLD_API: MLIR_DECLARE_EXPLICIT_TYPE_ID, MLIR_DEFINE_EXPLICIT_TYPE_ID
NEW_API: MLIR_DECLARE_EXPLICIT_SELF_OWNING_TYPE_ID, MLIR_DECLARE_EXPLICIT_FALLBACK_TYPE_ID, MLIR_USE_FALLBACK_TYPE_IDS
GREP_PATTERNS: MLIR_DECLARE_EXPLICIT_TYPE_ID, MLIR_DEFINE_EXPLICIT_TYPE_ID, FallbackTypeIDResolver
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TypeID adds is_fully_resolved compile-time check
OLD_API: static_assert(is_fully_resolved<T>::value, ...)
NEW_API: static_assert(is_fully_resolved<T>(), ...)
GREP_PATTERNS: is_fully_resolved, is_fully_resolved_t
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TypeID registerImplicitTypeID now marked LLVM_ALWAYS_EXPORT
OLD_API: static TypeID registerImplicitTypeID(StringRef name)
NEW_API: LLVM_ALWAYS_EXPORT static TypeID registerImplicitTypeID(StringRef name)
GREP_PATTERNS: registerImplicitTypeID, LLVM_ALWAYS_EXPORT
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DataFlow framework operators now const-correct
OLD_API: inline raw_ostream &operator<<(raw_ostream &os, ProgramPoint point)
NEW_API: inline raw_ostream &operator<<(raw_ostream &os, const ProgramPoint &point)
GREP_PATTERNS: operator<<, ProgramPoint, LatticeAnchor
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: FlatLinearValueConstraints adds pretty printing methods
OLD_API: no dumpPretty, dumpRow
NEW_API: void dumpPretty() const; void dumpRow(ArrayRef<int64_t> row, bool fixedColWidth = true) const
GREP_PATTERNS: dumpPretty, dumpRow
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IntegerRangeAnalysis adds staticallyNonNegative helpers
OLD_API: no staticallyNonNegative
NEW_API: LogicalResult staticallyNonNegative(DataFlowSolver &solver, Operation *op); LogicalResult staticallyNonNegative(DataFlowSolver &solver, Value v)
GREP_PATTERNS: staticallyNonNegative
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Presburger IntegerRelation findConstraintWithNonZeroAt made const
OLD_API: bool findConstraintWithNonZeroAt(unsigned colIdx, bool isEq, unsigned *rowIdx)
NEW_API: bool findConstraintWithNonZeroAt(unsigned colIdx, bool isEq, unsigned *rowIdx) const
GREP_PATTERNS: findConstraintWithNonZeroAt
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: SetOperations adds set_intersects template functions
OLD_API: no set_intersects
NEW_API: template <class S1Ty, class S2Ty> bool set_intersects(const S1Ty &S1, const S2Ty &S2)
GREP_PATTERNS: set_intersects, set_intersects_impl
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Constants getMul and related methods removed
OLD_API: static Constant *getMul(Constant *C1, Constant *C2, bool HasNUW = false, bool HasNSW = false); getNSWMul, getNUWMul
NEW_API: removed
GREP_PATTERNS: getMul, getNSWMul, getNUWMul
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIBuilder insertDeclare and insertLabel signatures changed
OLD_API: DbgInstPtr insertDeclare(..., BasicBlock *InsertBB, Instruction *InsertBefore); DbgInstPtr insertLabel(..., BasicBlock *InsertBB, Instruction *InsertBefore)
NEW_API: removed or signature changed
GREP_PATTERNS: insertDeclare, insertLabel, InsertBB, InsertBefore
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIBuilder insertDbgVariableRecord signature changed
OLD_API: void insertDbgVariableRecord(DbgVariableRecord *DVR, BasicBlock *InsertBB, bool InsertAtHead = false)
NEW_API: void insertDbgVariableRecord(DbgVariableRecord *DVR, ...)
GREP_PATTERNS: insertDbgVariableRecord
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIBuilder insertDbgValueIntrinsic signatures changed
OLD_API: DbgInstPtr insertDbgValueIntrinsic(..., BasicBlock *InsertBB, ...); DbgInstPtr insertDbgValueIntrinsic(..., BasicBlock *InsertAtEnd)
NEW_API: signature changed
GREP_PATTERNS: insertDbgValueIntrinsic
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIBuilder createArrayType signature changed
OLD_API: no createArrayType with Subscripts parameter
NEW_API: DICompositeType *createArrayType(DIScope *Scope, StringRef Name, DIFile *File, unsigned LineNumber, uint64_t Size, uint32_t AlignInBits, DIType *Ty, DINodeArray Subscripts)
GREP_PATTERNS: createArrayType
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DroppedVariableStats new header and classes added
OLD_API: no DroppedVariableStats
NEW_API: llvm/IR/DroppedVariableStats.h with DroppedVariableStats and DroppedVariableStatsIR classes
GREP_PATTERNS: DroppedVariableStats, DroppedVariableStatsIR, VarID
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IRBuilder constructor overloads changed
OLD_API: IRBuilder(LLVMContext &C, FolderTy Folder, InserterTy Inserter = InserterTy(), ...)
NEW_API: IRBuilder(LLVMContext &C, FolderTy Folder, InserterTy Inserter, ...); IRBuilder(LLVMContext &C, FolderTy Folder, MDNode *FPMathTag = nullptr, ArrayRef<OperandBundleDef> OpBundles = {})
GREP_PATTERNS: IRBuilder, FolderTy, InserterTy
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IRBuilder adds CreateDereferenceableAssumption method
OLD_API: no CreateDereferenceableAssumption
NEW_API: CallInst *CreateDereferenceableAssumption(Value *PtrValue, Value *SizeValue)
GREP_PATTERNS: CreateDereferenceableAssumption
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: InstrTypes adds addRetAttrs and addParamAttrs methods
OLD_API: no addRetAttrs, addParamAttrs
NEW_API: void addRetAttrs(const AttrBuilder &B); void addParamAttrs(unsigned ArgNo, const AttrBuilder &B)
GREP_PATTERNS: addRetAttrs, addParamAttrs
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IntrinsicsNVVM adds StrJoin template class
OLD_API: no StrJoin
NEW_API: class StrJoin<string sep, list<string> str_list>
GREP_PATTERNS: StrJoin
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: RuntimeLibcalls adds sincospi functions and changes float conversion names
OLD_API: FPEXT_F16_F32 "__gnu_h2f_ieee", FPROUND_F32_F16 "__gnu_f2h_ieee"
NEW_API: FPEXT_F16_F32 "__extendhfsf2", FPROUND_F32_F16 "__truncsfhf2", SINCOSPI_F32 "sincospif", SINCOSPI_F64 "sincospi", etc.
GREP_PATTERNS: SINCOSPI, FPEXT_F16_F32, FPROUND_F32_F16, sincospif, extendhfsf2, truncsfhf2
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DebugCounter auto reference changed
OLD_API: auto &C = Counters[Result]
NEW_API: auto &C = Counters[Result]
GREP_PATTERNS: DebugCounter, Counters
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Error.h removes AlignOf.h dependency
OLD_API: #include "llvm/Support/AlignOf.h"; AlignedCharArrayUnion<error_type> ErrorStorage
NEW_API: error_type ErrorStorage
GREP_PATTERNS: AlignedCharArrayUnion, ErrorStorage
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ErrorOr.h removes AlignOf.h dependency
OLD_API: #include "llvm/Support/AlignOf.h"; AlignedCharArrayUnion<std::error_code> ErrorStorage
NEW_API: std::error_code ErrorStorage
GREP_PATTERNS: AlignedCharArrayUnion, ErrorStorage
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ModRef.h adds errno and other memory effect methods
OLD_API: no errnoMemOnly, otherMemOnly, onlyAccessesErrnoMem
NEW_API: static MemoryEffectsBase errnoMemOnly(ModRefInfo MR = ModRefInfo::ModRef); static MemoryEffectsBase otherMemOnly(ModRefInfo MR = ModRefInfo::ModRef); bool onlyAccessesErrnoMem() const
GREP_PATTERNS: errnoMemOnly, otherMemOnly, onlyAccessesErrnoMem
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ScopedPrinter DelimitedScope now has virtual methods
OLD_API: struct DelimitedScope (forward declaration)
NEW_API: struct DelimitedScope with virtual ~DelimitedScope() and virtual void setPrinter(ScopedPrinter &W)
GREP_PATTERNS: DelimitedScope, setPrinter
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: TrailingObjects.h removes AlignOf.h dependency
OLD_API: #include "llvm/Support/AlignOf.h"
NEW_API: removed
GREP_PATTERNS: TrailingObjects, AlignOf
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: TypeName.h completely rewritten with constexpr support
OLD_API: getTypeNameImpl, getTypeName using __PRETTY_FUNCTION__/__FUNCSIG__
NEW_API: constexpr getTypeName with std::string_view and compile-time parsing
GREP_PATTERNS: getTypeName, LLVM_GET_TYPE_NAME_CONSTEXPR, LLVM_GET_TYPE_NAME_STATIC_ASSERT
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: CMake adds getauxval symbol check
OLD_API: no HAVE_GETAUXVAL check
NEW_API: check_symbol_exists(getauxval sys/auxv.h HAVE_GETAUXVAL)
GREP_PATTERNS: HAVE_GETAUXVAL, getauxval
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: CMake adds z/OS dlopen support with _XOPEN_SOURCE
OLD_API: check_symbol_exists(dlopen dlfcn.h HAVE_DLOPEN) without z/OS handling
NEW_API: adds CMAKE_REQUIRED_DEFINITIONS "-D_XOPEN_SOURCE=600" for z/OS
GREP_PATTERNS: dlopen, _XOPEN_SOURCE, ZOS
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: CMake adds PDB file installation for tools
OLD_API: no PDB installation
NEW_API: if (LLVM_ENABLE_PDB) install(FILES $<TARGET_PDB_FILE:${name}> ...)
GREP_PATTERNS: LLVM_ENABLE_PDB, TARGET_PDB_FILE
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: MLIRConfig.cmake removes MLIR_INCLUDE_DIR and MLIR_MAIN_SRC_DIR
OLD_API: set(MLIR_INCLUDE_DIR "@MLIR_INCLUDE_DIR@"); set(MLIR_MAIN_SRC_DIR "@MLIR_MAIN_SRC_DIR@")
NEW_API: removed
GREP_PATTERNS: MLIR_INCLUDE_DIR, MLIR_MAIN_SRC_DIR
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: MLIRDetectPythonEnv adds virtual environment consistency check
OLD_API: no Python_FIND_VIRTUALENV / Python3_FIND_VIRTUALENV check
NEW_API: warning if only one of Python_FIND_VIRTUALENV or Python3_FIND_VIRTUALENV is defined
GREP_PATTERNS: Python_FIND_VIRTUALENV, Python3_FIND_VIRTUALENV
---