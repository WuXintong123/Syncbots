# LLVM Changelog Analysis
**From:** cd2ed4afc6a7
**To:** 3e223e3a202c

## Breaking Changes

- **[mlir]** DLTI query interface now supports StringRef keys in addition to DataLayoutEntryKey
  - Old: `FailureOr<Attribute> query(Operation *op, ArrayRef<DataLayoutEntryKey> keys, bool emitError = false)`
  - New: `FailureOr<Attribute> query(Operation *op, ArrayRef<StringRef> keys, bool emitError = false)`
  - Grep patterns: dlti::query, DLTI.h
- **[mlir]** Mesh dialect getMesh() now returns empty string instead of asserting when mesh is null
  - Old: `::llvm::StringRef getMesh() const { return mesh.getValue(); }`
  - New: `::llvm::StringRef getMesh() const { return mesh ? mesh.getValue() : ""; }`
  - Grep patterns: getMesh, MeshOps.h
- **[mlir]** Mesh dialect ShardingInterface constructor now requires closing brace
  - Old: `: shardingArray(std::move(shardingArray)), mesh(mesh) {}`
  - New: `: shardingArray(std::move(shardingArray)), mesh(mesh) {`
  - Grep patterns: ShardingInterface, MeshOps
- **[mlir]** OpenACC dialect builders refactored to use PointerLikeType casting
  - Old: `build($_builder, $_state, varPtr.getType(), varPtr, ...)`
  - New: `auto ptrLikeTy = ::mlir::dyn_cast<::mlir::acc::PointerLikeType>(...); build($_builder, $_state, accVar, var, ...)`
  - Grep patterns: OpenACCOps.td, PointerLikeType
- **[mlir]** TOSA dialect ZeroPointTensor type replaced with ScalarTensor
  - Old: `Optional<Tosa_ZeroPointTensor>:$input_zp`
  - New: `Optional<Tosa_ScalarTensor>:$input_zp`
  - Grep patterns: Tosa_ZeroPointTensor, TosaOps.td
- **[mlir]** TOSA dialect shift parameter changed from optional rank-1 tensor to required
  - Old: `Optional<TosaTensorRankOf<[Tosa_Int8], [1]>>:$shift`
  - New: `(removed or changed to required parameter)`
  - Grep patterns: TosaOps.td
- **[mlir]** TOSA dialect pad_const changed from ScalarTensor to Rank0Tensor
  - Old: `Optional<Tosa_ScalarTensor>:$pad_const`
  - New: `Optional<Tosa_Rank0Tensor>:$pad_const`
  - Grep patterns: TosaOps.td, pad_const
- **[mlir]** Tensor dialect now exports hasFoldableTensorCastOperand and getUpdatedOperandsAfterCastOpFolding utilities
  - Old: `(functions not exported)`
  - New: `bool hasFoldableTensorCastOperand(Operation *op); SmallVector<Value> getUpdatedOperandsAfterCastOpFolding(DestinationStyleOpInterface op, SmallVector<Type> &newResTy)`
  - Grep patterns: Tensor.h, hasFoldableTensorCastOperand, getUpdatedOperandsAfterCastOpFolding
- **[mlir]** MLIRConfig.cmake no longer exports MLIR_INCLUDE_DIR and MLIR_MAIN_SRC_DIR variables
  - Old: `set(MLIR_INCLUDE_DIR "@MLIR_INCLUDE_DIR@"); set(MLIR_MAIN_SRC_DIR "@MLIR_MAIN_SRC_DIR@")`
  - New: `(variables removed from MLIRConfig.cmake.in)`
  - Grep patterns: MLIRConfig.cmake.in, MLIR_INCLUDE_DIR, MLIR_MAIN_SRC_DIR
- **[llvm]** IRBuilder template constructor signature changed to remove default parameter
  - Old: `IRBuilder(LLVMContext &C, FolderTy Folder, InserterTy Inserter = InserterTy(), ...)`
  - New: `IRBuilder(LLVMContext &C, FolderTy Folder, InserterTy Inserter, ...)`
  - Grep patterns: IRBuilder.h, IRBuilder constructor

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DLTI query interface now supports StringRef keys in addition to DataLayoutEntryKey
OLD_API: FailureOr<Attribute> query(Operation *op, ArrayRef<DataLayoutEntryKey> keys, bool emitError = false)
NEW_API: FailureOr<Attribute> query(Operation *op, ArrayRef<StringRef> keys, bool emitError = false)
GREP_PATTERNS: dlti::query, DLTI.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Mesh dialect getMesh() now returns empty string instead of asserting when mesh is null
OLD_API: ::llvm::StringRef getMesh() const { return mesh.getValue(); }
NEW_API: ::llvm::StringRef getMesh() const { return mesh ? mesh.getValue() : ""; }
GREP_PATTERNS: getMesh, MeshOps.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Mesh dialect ShardingInterface constructor now requires closing brace
OLD_API: : shardingArray(std::move(shardingArray)), mesh(mesh) {}
NEW_API: : shardingArray(std::move(shardingArray)), mesh(mesh) {
GREP_PATTERNS: ShardingInterface, MeshOps
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC dialect builders refactored to use PointerLikeType casting
OLD_API: build($_builder, $_state, varPtr.getType(), varPtr, ...)
NEW_API: auto ptrLikeTy = ::mlir::dyn_cast<::mlir::acc::PointerLikeType>(...); build($_builder, $_state, accVar, var, ...)
GREP_PATTERNS: OpenACCOps.td, build, PointerLikeType
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA dialect ZeroPointTensor type replaced with ScalarTensor
OLD_API: Optional<Tosa_ZeroPointTensor>:$input_zp
NEW_API: Optional<Tosa_ScalarTensor>:$input_zp
GREP_PATTERNS: Tosa_ZeroPointTensor, TosaOps.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA dialect shift parameter changed from optional rank-1 tensor to required
OLD_API: Optional<TosaTensorRankOf<[Tosa_Int8], [1]>>:$shift
NEW_API: (removed or changed to required parameter)
GREP_PATTERNS: TosaOps.td, shift
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA dialect pad_const changed from ScalarTensor to Rank0Tensor
OLD_API: Optional<Tosa_ScalarTensor>:$pad_const
NEW_API: Optional<Tosa_Rank0Tensor>:$pad_const
GREP_PATTERNS: TosaOps.td, pad_const
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: New TosaScalarTensorOf type constraint added to TOSA type system
OLD_API: (no TosaScalarTensorOf constraint)
NEW_API: class TosaScalarTensorOf<list<Type> allowedTypes, list<int> ranks>
GREP_PATTERNS: TosaTypesBase.td, TosaScalarTensorOf
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA ConversionUtils now provides getTosaConstShape utility function
OLD_API: (no getTosaConstShape function)
NEW_API: Value getTosaConstShape(ImplicitLocOpBuilder &builder, llvm::ArrayRef<int64_t> shape)
GREP_PATTERNS: ConversionUtils.h, getTosaConstShape
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tensor dialect now exports hasFoldableTensorCastOperand and getUpdatedOperandsAfterCastOpFolding utilities
OLD_API: (functions not exported)
NEW_API: bool hasFoldableTensorCastOperand(Operation *op); SmallVector<Value> getUpdatedOperandsAfterCastOpFolding(DestinationStyleOpInterface op, SmallVector<Type> &newResTy)
GREP_PATTERNS: Tensor.h, hasFoldableTensorCastOperand, getUpdatedOperandsAfterCastOpFolding
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: New Arith ShardingInterfaceImpl header for registering sharding interface external models
OLD_API: (no ShardingInterfaceImpl.h)
NEW_API: mlir/include/mlir/Dialect/Arith/Transforms/ShardingInterfaceImpl.h with registerShardingInterfaceExternalModels function
GREP_PATTERNS: ShardingInterfaceImpl.h, registerShardingInterfaceExternalModels
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MLIRConfig.cmake no longer exports MLIR_INCLUDE_DIR and MLIR_MAIN_SRC_DIR variables
OLD_API: set(MLIR_INCLUDE_DIR "@MLIR_INCLUDE_DIR@"); set(MLIR_MAIN_SRC_DIR "@MLIR_MAIN_SRC_DIR@")
NEW_API: (variables removed from MLIRConfig.cmake.in)
GREP_PATTERNS: MLIRConfig.cmake.in, MLIR_INCLUDE_DIR, MLIR_MAIN_SRC_DIR
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IRBuilder template constructor signature changed to remove default parameter
OLD_API: IRBuilder(LLVMContext &C, FolderTy Folder, InserterTy Inserter = InserterTy(), ...)
NEW_API: IRBuilder(LLVMContext &C, FolderTy Folder, InserterTy Inserter, ...)
GREP_PATTERNS: IRBuilder.h, IRBuilder constructor
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IRBuilder now has overload taking FPMathTag and OpBundles
OLD_API: (no overload with FPMathTag and OpBundles)
NEW_API: IRBuilder(LLVMContext &C, FolderTy Folder, MDNode *FPMathTag = nullptr, ArrayRef<OperandBundleDef> OpBundles = {})
GREP_PATTERNS: IRBuilder.h, FPMathTag, OpBundles
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: InstrTypes now provides addRetAttrs and addParamAttrs methods
OLD_API: (no addRetAttrs or addParamAttrs methods)
NEW_API: void addRetAttrs(const AttrBuilder &B); void addParamAttrs(unsigned ArgNo, const AttrBuilder &B)
GREP_PATTERNS: InstrTypes.h, addRetAttrs, addParamAttrs
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: New sincospi libcall entries added to RuntimeLibcalls
OLD_API: (no SINCOSPI entries)
NEW_API: HANDLE_LIBCALL(SINCOSPI_F32, "sincospif"); HANDLE_LIBCALL(SINCOSPI_F64, "sincospi"); HANDLE_LIBCALL(SINCOSPI_F80, "sincospil"); HANDLE_LIBCALL(SINCOSPI_F128, "sincospil"); HANDLE_LIBCALL(SINCOSPI_PPCF128, "sincospil")
GREP_PATTERNS: RuntimeLibcalls.def, SINCOSPI
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: New DroppedVariableStats header for tracking dropped debug variables
OLD_API: (no DroppedVariableStats.h)
NEW_API: llvm/include/llvm/IR/DroppedVariableStats.h with DroppedVariableStats class
GREP_PATTERNS: DroppedVariableStats.h, DroppedVariableStats
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: New DroppedVariableStatsIR header for IR-level dropped variable statistics
OLD_API: (no DroppedVariableStatsIR.h)
NEW_API: llvm/include/llvm/IR/DroppedVariableStatsIR.h with DroppedVariableStatsIR class
GREP_PATTERNS: DroppedVariableStatsIR.h, DroppedVariableStatsIR
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: CMake now checks for sys/auxv.h header availability
OLD_API: (no HAVE_SYS_AUXV_H check)
NEW_API: set(HAVE_SYS_AUXV_H 1) and check_include_file(sys/auxv.h HAVE_SYS_AUXV_H)
GREP_PATTERNS: config-ix.cmake, HAVE_SYS_AUXV_H
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: CMake now installs PDB files for tools when LLVM_ENABLE_PDB is set
OLD_API: (no PDB installation in llvm_add_tool)
NEW_API: if (LLVM_ENABLE_PDB) install(FILES $<TARGET_PDB_FILE:${name}> DESTINATION "${${project}_TOOLS_INSTALL_DIR}" COMPONENT ${name} OPTIONAL) endif()
GREP_PATTERNS: AddLLVM.cmake, LLVM_ENABLE_PDB, TARGET_PDB_FILE
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: CMake now installs PDB files for examples when LLVM_ENABLE_PDB is set
OLD_API: (no PDB installation in add_llvm_example)
NEW_API: if (LLVM_ENABLE_PDB) install(FILES $<TARGET_PDB_FILE:${name}> DESTINATION "${LLVM_EXAMPLES_INSTALL_DIR}" COMPONENT ${name} OPTIONAL) endif()
GREP_PATTERNS: AddLLVM.cmake, add_llvm_example, LLVM_ENABLE_PDB
---