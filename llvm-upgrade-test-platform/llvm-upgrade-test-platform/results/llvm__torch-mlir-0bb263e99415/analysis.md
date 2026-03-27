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
- **[mlir]** Complex division conversion utilities extracted to separate header
  - Old: `Complex conversion patterns inline`
  - New: `mlir/Conversion/ComplexCommon/DivisionConverter.h`
  - Grep patterns: convertDivToLLVMUsingAlgebraic, convertDivToStandardUsingAlgebraic, convertDivToLLVMUsingRangeReduction
- **[mlir]** Affine analysis graph API made const-correct
  - Old: `Node *getNode(unsigned id), bool writesToLiveInOrEscapingMemrefs(unsigned id)`
  - New: `const Node *getNode(unsigned id) const, bool writesToLiveInOrEscapingMemrefs(unsigned id) const`
  - Grep patterns: getNode, writesToLiveInOrEscapingMemrefs, hasEdge, hasDependencePath, getIncomingMemRefAccesses, getOutEdgeCount
- **[mlir]** Affine loop unroll pass signature changed to use FunctionOpInterface
  - Old: `createLoopUnrollPass() returns OperationPass<func::FuncOp>`
  - New: `createLoopUnrollPass() returns InterfacePass<FunctionOpInterface>`
  - Grep patterns: createLoopUnrollPass, FunctionOpInterface, InterfacePass
- **[mlir]** TOSA zero point tensor type renamed to scalar tensor
  - Old: `Tosa_ZeroPointTensor`
  - New: `Tosa_ScalarTensor`
  - Grep patterns: Tosa_ZeroPointTensor, Tosa_ScalarTensor, Tosa_Rank0Tensor
- **[mlir]** Mesh dialect sharding interface terminology changed
  - Old: `mesh (ShardingInterface field)`
  - New: `grid (ShardingInterface field)`
  - Grep patterns: getMesh, mesh.getValue, ShardingInterface
- **[mlir]** OpenACC ops builder signatures updated for pointer-like types
  - Old: `build($_builder, $_state, varPtr.getType(), varPtr, ...)`
  - New: `auto ptrLikeTy = dyn_cast<acc::PointerLikeType>(...), build($_builder, $_state, accVar, var, ...)`
  - Grep patterns: PointerLikeType, accPtr, accVar, varPtr
- **[mlir]** MemRef subview inferResultType return type changed from Type to MemRefType
  - Old: `static Type inferResultType(MemRefType sourceMemRefType, ...)`
  - New: `static MemRefType inferResultType(MemRefType sourceMemRefType, ...)`
  - Grep patterns: inferResultType, inferRankReducedResultType
- **[mlir]** Tensor interface utilities moved and refactored
  - Old: `mlir/Dialect/Tensor/IR/TensorInterfaces.td, TensorInterfaces.h.inc`
  - New: `hasFoldableTensorCastOperand, getUpdatedOperandsAfterCastOpFolding in Tensor.h`
  - Grep patterns: TensorInterfaces, hasFoldableTensorCastOperand, getUpdatedOperandsAfterCastOpFolding
- **[mlir]** DLTI dialect query API signature changed
  - Old: `Attribute query(Operation *op, ArrayRef<StringRef> keys)`
  - New: `FailureOr<Attribute> query(Operation *op, ArrayRef<StringRef> keys, bool emitError = false)`
  - Grep patterns: FailureOr
- **[mlir]** Bufferization deallocateBuffers function removed
  - Old: `LogicalResult deallocateBuffers(Operation *op)`
  - New: `N/A (function removed)`
  - Grep patterns: deallocateBuffers
- **[mlir]** Math to libm conversion pass signature changed
  - Old: `void populateMathToLibmConversionPatterns(RewritePatternSet &patterns)`
  - New: `void populateMathToLibmConversionPatterns(RewritePatternSet &patterns, bool approximateLog1p = true, ...)`
  - Grep patterns: populateMathToLibmConversionPatterns, approximateLog1p
- **[mlir]** SCF to GPU pass macros renamed with Pass suffix
  - Old: `GEN_PASS_DECL_CONVERTAFFINEFORTOGPU, GEN_PASS_DECL_CONVERTPARALLELLOOPTOGPU`
  - New: `GEN_PASS_DECL_CONVERTAFFINEFORTOGPUPASS, GEN_PASS_DECL_CONVERTPARALLELLOOPTOGPUPASS`
  - Grep patterns: CONVERTAFFINEFORTOGPU, CONVERTPARALLELLOOPTOGPU
- **[mlir]** PDL to PDL interp pass factory renamed
  - Old: `createPDLToPDLInterpPass()`
  - New: `createConvertPDLToPDLInterpPass()`
  - Grep patterns: createPDLToPDLInterpPass, createConvertPDLToPDLInterpPass
- **[mlir]** Linalg generic op indexing maps made optional with default
  - Old: `DefaultValuedOptionalAttr<AffineMapArrayAttr, "{}">:$indexing_maps`
  - New: `DefaultValuedOptionalAttr<AffineMapArrayAttr, "{}">:$indexing_maps with hasDynamicIndexingMaps()`
  - Grep patterns: hasDynamicIndexingMaps, getDefaultIndexingMaps, indexing_maps
- **[mlir]** Linalg generic op region builder API changed
  - Old: `regionBuilder(ImplicitLocOpBuilder &b, Block &block, ArrayRef<NamedAttribute> attrs)`
  - New: `static regionBuilder(...), getRegionBuilder() returns function`
  - Grep patterns: regionBuilder, getRegionBuilder, ImplicitLocOpBuilder
- **[mlir]** Linalg pack/unpack pattern utilities refactored
  - Old: `populateFoldIntoPackAndUnpackPatterns, populateSimplifyPackAndUnpackPatterns in tensor`
  - New: `populateFoldIntoPackAndUnpackPatterns, populateFoldPackUnpackIntoTensorEmptyPatterns, populateSimplifyPackAndUnpackPatterns in linalg`
  - Grep patterns: populateFoldIntoPackAndUnpackPatterns, populateFoldPackUnpackIntoTensorEmptyPatterns, populateSimplifyPackAndUnpackPatterns
- **[mlir]** Linalg pack/unpack utility functions moved and extended
  - Old: `getPackInverseDestPerm, getUnPackInverseSrcPerm in tensor utils`
  - New: `getPackInverseDestPerm, getUnPackInverseSrcPerm in linalg utils`
  - Grep patterns: getPackInverseDestPerm, getUnPackInverseSrcPerm
- **[mlir]** EmitC dialect CMakeLists.txt documentation generation updated
  - Old: `add_mlir_doc(EmitC EmitC Dialects/ -gen-dialect-doc)`
  - New: `add_mlir_doc(EmitC EmitC Dialects/ -gen-dialect-doc -dialect emitc)`
  - Grep patterns: add_mlir_doc, -dialect emitc
- **[mlir]** Linalg structured ops documentation updated with examples
  - Old: `Generic op documentation`
  - New: `Updated documentation with tensor/memref mixing examples`
  - Grep patterns: linalg.generic
- **[mlir]** MemRef subview type inference return type corrected
  - Old: `static Type inferResultType(...), static Type inferRankReducedResultType(...)`
  - New: `static MemRefType inferResultType(...), static MemRefType inferRankReducedResultType(...)`
  - Grep patterns: inferResultType, inferRankReducedResultType, MemRefType
- **[mlir]** Mesh ops builder and accessor signatures updated
  - Old: `getMesh() const { return mesh.getValue(); }`
  - New: `getMesh() const { return mesh ? mesh.getValue() : ""; }`
  - Grep patterns: getMesh, mesh.getValue
- **[mlir]** Mesh sharding interface constructor fixed
  - Old: `: shardingArray(std::move(shardingArray)), mesh(mesh) {}`
  - New: `: shardingArray(std::move(shardingArray)), mesh(mesh) { ... }`
  - Grep patterns: ShardingInterface, shardingArray
- **[mlir]** Tensor CMakeLists.txt interface generation removed
  - Old: `TensorInterfaces.h.inc, TensorInterfaces.cpp.inc generation`
  - New: `Interfaces moved to Tensor.h directly`
  - Grep patterns: TensorInterfaces, mlir_tablegen
- **[mlir]** Tensor pack/unpack ops removed from tensor dialect
  - Old: `tensor::PackOp, tensor::UnPackOp in TensorOps.td`
  - New: `Moved to linalg dialect`
  - Grep patterns: tensor::PackOp, tensor::UnPackOp, Tensor_RelayoutOp
- **[mlir]** Tensor utilities refactored for pack/unpack
  - Old: `dynOutDim parameter, getPackInverseDestPerm, getUnPackInverseSrcPerm in tensor utils`
  - New: `dynOutDims parameter, functions moved to linalg utils`
  - Grep patterns: dynOutDim, dynOutDims, getPackInverseDestPerm, getUnPackInverseSrcPerm
- **[mlir]** Tosa op base tablegen refactored with availability classes
  - Old: `buildFCOpWithQuantInfo`
  - New: `Tosa_I32Enum, Tosa_I32EnumAttr, Availability, Profile, Extension classes`
  - Grep patterns: Tosa_I32Enum, Availability, Profile, Extension, queryFnRetType
- **[mlir]** Tosa ops zero point tensor type renamed to scalar tensor
  - Old: `Tosa_ZeroPointTensor`
  - New: `Tosa_ScalarTensor, Tosa_Rank0Tensor`
  - Grep patterns: Tosa_ZeroPointTensor, Tosa_ScalarTensor, Tosa_Rank0Tensor
- **[mlir]** Tosa validation options and decomposition API changed
  - Old: `void populateTosaDecomposeConv2D(MLIRContext *ctx, RewritePatternSet &patterns), ValidationOptions struct`
  - New: `ValidationOptions removed from public API`
  - Grep patterns: populateTosaDecomposeConv2D, ValidationOptions, strictOperationSpecAlignment
- **[mlir]** Tosa profile type enum removed from passes
  - Old: `def TosaProfileType : I32EnumAttr<"TosaProfileEnum", "Tosa profile", ...>`
  - New: `Moved to TosaOpBase.td as Profile class`
  - Grep patterns: TosaProfileType, TosaProfileEnum
- **[mlir]** Vector dialect reshape ops documentation updated
  - Old: `Vector reshape documentation`
  - New: `Updated with stretching dimension terminology`
  - Grep patterns: reshape, stretching
- **[mlir]** XeGPU attrs optional parameters refactored
  - Old: `OptionalParameter<"MemorySpaceAttr">: $memory_space, OptionalParameter<"IntegerAttr", "1">: $chunk_size`
  - New: `Parameters restructured`
  - Grep patterns: memory_space
- **[llvm]** Constants getMul and related methods removed
  - Old: `static Constant *getMul(Constant *C1, Constant *C2, bool HasNUW = false, bool HasNSW = false), getNSWMul, getNUWMul`
  - New: `Methods removed`
  - Grep patterns: getMul, getNSWMul, getNUWMul
- **[llvm]** DIBuilder insertDeclare and insertLabel signatures changed
  - Old: `DbgInstPtr insertDeclare(..., BasicBlock *InsertBB, Instruction *InsertBefore), DbgInstPtr insertLabel(..., BasicBlock *InsertBB, Instruction *InsertBefore)`
  - New: `Signatures changed, insertDbgVariableRecord added`
  - Grep patterns: insertDeclare, insertLabel, insertDbgVariableRecord, DbgInstPtr
- **[llvm]** IRBuilder constructor overloads changed
  - Old: `IRBuilder(LLVMContext &C, FolderTy Folder, InserterTy Inserter = InserterTy(), ...)`
  - New: `IRBuilder(LLVMContext &C, FolderTy Folder, InserterTy Inserter, ...), IRBuilder(LLVMContext &C, FolderTy Folder, MDNode *FPMathTag = nullptr, ArrayRef<OperandBundleDef> OpBundles = {})`
  - Grep patterns: IRBuilder constructor, FolderTy, InserterTy
- **[llvm]** RuntimeLibcalls sincospi and fpext/fpround libcall names changed
  - Old: `HANDLE_LIBCALL(FPEXT_F16_F32, "__gnu_h2f_ieee"), HANDLE_LIBCALL(FPROUND_F32_F16, "__gnu_f2h_ieee")`
  - New: `HANDLE_LIBCALL(FPEXT_F16_F32, "__extendhfsf2"), HANDLE_LIBCALL(FPROUND_F32_F16, "__truncsfhf2"), HANDLE_LIBCALL(SINCOSPI_F32, "sincospif"), etc.`
  - Grep patterns: SINCOSPI, __extendhfsf2, __truncsfhf2, __gnu_h2f_ieee, __gnu_f2h_ieee
- **[llvm]** Error.h AlignedCharArrayUnion removed
  - Old: `#include "llvm/Support/AlignOf.h", AlignedCharArrayUnion<error_type> ErrorStorage`
  - New: `error_type ErrorStorage`
  - Grep patterns: AlignedCharArrayUnion, ErrorStorage
- **[llvm]** ErrorOr.h AlignedCharArrayUnion removed
  - Old: `#include "llvm/Support/AlignOf.h", AlignedCharArrayUnion<std::error_code> ErrorStorage`
  - New: `std::error_code ErrorStorage`
  - Grep patterns: AlignedCharArrayUnion, ErrorStorage
- **[llvm]** ScopedPrinter DelimitedScope struct definition moved
  - Old: `struct DelimitedScope; (forward declaration)`
  - New: `struct DelimitedScope { ... } (full definition)`
  - Grep patterns: DelimitedScope, ScopedPrinter
- **[llvm]** TrailingObjects.h AlignOf.h include removed
  - Old: `#include "llvm/Support/AlignOf.h"`
  - New: `Include removed`
  - Grep patterns: TrailingObjects, AlignOf
- **[llvm]** TypeName.h completely refactored with constexpr support
  - Old: `getTypeNameImpl(), getTypeName() using __PRETTY_FUNCTION__/__FUNCSIG__`
  - New: `getTypeName() constexpr with std::string_view, LLVM_GET_TYPE_NAME_CONSTEXPR, LLVM_GET_TYPE_NAME_STATIC_ASSERT macros`
  - Grep patterns: getTypeName, LLVM_GET_TYPE_NAME_CONSTEXPR, LLVM_GET_TYPE_NAME_STATIC_ASSERT, std::string_view
- **[mlir]** DataFlow framework ProgramPoint renamed to LatticeAnchor
  - Old: `inline raw_ostream &operator<<(raw_ostream &os, ProgramPoint point), inline raw_ostream &operator<<(raw_ostream &os, LatticeAnchor anchor)`
  - New: `inline raw_ostream &operator<<(raw_ostream &os, const ProgramPoint &point), inline raw_ostream &operator<<(raw_ostream &os, const LatticeAnchor &anchor)`
  - Grep patterns: ProgramPoint, LatticeAnchor, operator<<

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
SUMMARY: TOSA dialect enums and attributes refactored with new tablegen generation
OLD_API: TosaProfileType I32EnumAttr
NEW_API: TosaEnums.h.inc, TosaAvailability.h.inc, TosaOpAvailabilityImpl.inc
GREP_PATTERNS: TosaProfileType, TosaEnums, TosaAvailability, TosaOpAvailabilityImpl
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Complex division conversion utilities extracted to separate header
OLD_API: Complex conversion patterns inline
NEW_API: mlir/Conversion/ComplexCommon/DivisionConverter.h
GREP_PATTERNS: convertDivToLLVMUsingAlgebraic, convertDivToStandardUsingAlgebraic, convertDivToLLVMUsingRangeReduction
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MPI to LLVM conversion pass added
OLD_API: N/A
NEW_API: mlir/Conversion/MPIToLLVM/MPIToLLVM.h, populateMPIToLLVMConversionPatterns
GREP_PATTERNS: MPIToLLVM, populateMPIToLLVMConversionPatterns, registerConvertMPIToLLVMInterface
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine analysis graph API made const-correct
OLD_API: Node *getNode(unsigned id), bool writesToLiveInOrEscapingMemrefs(unsigned id)
NEW_API: const Node *getNode(unsigned id) const, bool writesToLiveInOrEscapingMemrefs(unsigned id) const
GREP_PATTERNS: getNode, writesToLiveInOrEscapingMemrefs, hasEdge, hasDependencePath, getIncomingMemRefAccesses, getOutEdgeCount
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine loop unroll pass signature changed to use FunctionOpInterface
OLD_API: createLoopUnrollPass() returns OperationPass<func::FuncOp>
NEW_API: createLoopUnrollPass() returns InterfacePass<FunctionOpInterface>
GREP_PATTERNS: createLoopUnrollPass, FunctionOpInterface, InterfacePass
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tensor relayout ops (pack/unpack) moved to linalg dialect with new interface
OLD_API: tensor::PackOp, tensor::UnPackOp, Tensor_RelayoutOp
NEW_API: linalg::PackOp, linalg::UnPackOp, Linalg_RelayoutOp
GREP_PATTERNS: Tensor_RelayoutOp, tensor::PackOp, tensor::UnPackOp, linalg::PackOp, linalg::UnPackOp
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
SUMMARY: TOSA profile and extension compliance infrastructure added
OLD_API: N/A
NEW_API: mlir/Dialect/Tosa/IR/TargetEnv.h, mlir/Dialect/Tosa/IR/TosaProfileCompliance.h
GREP_PATTERNS: TargetEnv, TosaProfileCompliance, ProfileInfoDepot, allows, allowsAnyOf, allowsAllOf
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: EmitC dialect placeholder and replacement item types added
OLD_API: N/A
NEW_API: mlir/Dialect/EmitC/IR/EmitC.h Placeholder, ReplacementItem
GREP_PATTERNS: Placeholder, ReplacementItem, parseFormatString
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg elementwise operations extended with new enums
OLD_API: UnaryFn, BinaryFn, TernaryFn separate
NEW_API: JoinTwoI32EnumAttrCaseList, ConcatI32EnumAtrCaseList, ElementwiseKind
GREP_PATTERNS: JoinTwoI32EnumAttrCaseList, ConcatI32EnumAtrCaseList, ElementwiseKind, ElementwiseArityGroup
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Mesh dialect sharding interface terminology changed
OLD_API: mesh (ShardingInterface field)
NEW_API: grid (ShardingInterface field)
GREP_PATTERNS: getMesh, mesh.getValue, ShardingInterface
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC ops builder signatures updated for pointer-like types
OLD_API: build($_builder, $_state, varPtr.getType(), varPtr, ...)
NEW_API: auto ptrLikeTy = dyn_cast<acc::PointerLikeType>(...), build($_builder, $_state, accVar, var, ...)
GREP_PATTERNS: PointerLikeType, accPtr, accVar, varPtr
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRef subview inferResultType return type changed from Type to MemRefType
OLD_API: static Type inferResultType(MemRefType sourceMemRefType, ...)
NEW_API: static MemRefType inferResultType(MemRefType sourceMemRefType, ...)
GREP_PATTERNS: inferResultType, inferRankReducedResultType
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Math dialect erfc polynomial approximation pattern added
OLD_API: N/A
NEW_API: mlir/Dialect/Math/Transforms/Approximation.h ErfcPolynomialApproximation
GREP_PATTERNS: ErfcPolynomialApproximation, populatePolynomialApproximateErfcPattern
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tensor interface utilities moved and refactored
OLD_API: mlir/Dialect/Tensor/IR/TensorInterfaces.td, TensorInterfaces.h.inc
NEW_API: hasFoldableTensorCastOperand, getUpdatedOperandsAfterCastOpFolding in Tensor.h
GREP_PATTERNS: TensorInterfaces, hasFoldableTensorCastOperand, getUpdatedOperandsAfterCastOpFolding
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DLTI dialect query API signature changed
OLD_API: Attribute query(Operation *op, ArrayRef<StringRef> keys)
NEW_API: FailureOr<Attribute> query(Operation *op, ArrayRef<StringRef> keys, bool emitError = false)
GREP_PATTERNS: DLTI, query, FailureOr
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Bufferization deallocateBuffers function removed
OLD_API: LogicalResult deallocateBuffers(Operation *op)
NEW_API: N/A (function removed)
GREP_PATTERNS: deallocateBuffers
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Complex dialect conversion patterns refactored with new common header
OLD_API: populateComplexToLLVMConversionPatterns, populateComplexToStandardConversionPatterns
NEW_API: mlir/Conversion/ComplexCommon/DivisionConverter.h with shared utilities
GREP_PATTERNS: populateComplexToLLVMConversionPatterns, populateComplexToStandardConversionPatterns, DivisionConverter
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Math to libm conversion pass signature changed
OLD_API: void populateMathToLibmConversionPatterns(RewritePatternSet &patterns)
NEW_API: void populateMathToLibmConversionPatterns(RewritePatternSet &patterns, bool approximateLog1p = true, ...)
GREP_PATTERNS: populateMathToLibmConversionPatterns, approximateLog1p
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SCF to GPU pass macros renamed with Pass suffix
OLD_API: GEN_PASS_DECL_CONVERTAFFINEFORTOGPU, GEN_PASS_DECL_CONVERTPARALLELLOOPTOGPU
NEW_API: GEN_PASS_DECL_CONVERTAFFINEFORTOGPUPASS, GEN_PASS_DECL_CONVERTPARALLELLOOPTOGPUPASS
GREP_PATTERNS: CONVERTAFFINEFORTOGPU, CONVERTPARALLELLOOPTOGPU
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: PDL to PDL interp pass factory renamed
OLD_API: createPDLToPDLInterpPass()
NEW_API: createConvertPDLToPDLInterpPass()
GREP_PATTERNS: createPDLToPDLInterpPass, createConvertPDLToPDLInterpPass
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg generic op indexing maps made optional with default
OLD_API: DefaultValuedOptionalAttr<AffineMapArrayAttr, "{}">:$indexing_maps
NEW_API: DefaultValuedOptionalAttr<AffineMapArrayAttr, "{}">:$indexing_maps with hasDynamicIndexingMaps()
GREP_PATTERNS: hasDynamicIndexingMaps, getDefaultIndexingMaps, indexing_maps
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg generic op region builder API changed
OLD_API: regionBuilder(ImplicitLocOpBuilder &b, Block &block, ArrayRef<NamedAttribute> attrs)
NEW_API: static regionBuilder(...), getRegionBuilder() returns function
GREP_PATTERNS: regionBuilder, getRegionBuilder, ImplicitLocOpBuilder
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg cast operation added to generic op
OLD_API: N/A
NEW_API: DefaultValuedOptionalAttr<TypeFnAttr, "TypeFn::cast_signed">:$cast
GREP_PATTERNS: TypeFnAttr, cast_signed, cast attribute
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg pack/unpack pattern utilities refactored
OLD_API: populateFoldIntoPackAndUnpackPatterns, populateSimplifyPackAndUnpackPatterns in tensor
NEW_API: populateFoldIntoPackAndUnpackPatterns, populateFoldPackUnpackIntoTensorEmptyPatterns, populateSimplifyPackAndUnpackPatterns in linalg
GREP_PATTERNS: populateFoldIntoPackAndUnpackPatterns, populateFoldPackUnpackIntoTensorEmptyPatterns, populateSimplifyPackAndUnpackPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg pack/unpack utility functions moved and extended
OLD_API: getPackInverseDestPerm, getUnPackInverseSrcPerm in tensor utils
NEW_API: getPackInverseDestPerm, getUnPackInverseSrcPerm in linalg utils
GREP_PATTERNS: getPackInverseDestPerm, getUnPackInverseSrcPerm
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg tiling interface implementation for pack/unpack ops added
OLD_API: N/A
NEW_API: registerTilingInterfaceExternalModelsForPackUnPackOps
GREP_PATTERNS: registerTilingInterfaceExternalModelsForPackUnPackOps
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SCF loop unroll full function added
OLD_API: N/A
NEW_API: LogicalResult loopUnrollFull(scf::ForOp forOp)
GREP_PATTERNS: loopUnrollFull
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Arith sharding interface external models registration added
OLD_API: N/A
NEW_API: mlir/Dialect/Arith/Transforms/ShardingInterfaceImpl.h, registerShardingInterfaceExternalModels
GREP_PATTERNS: ShardingInterfaceImpl, registerShardingInterfaceExternalModels
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Bufferization mutual exclusion region check added
OLD_API: N/A
NEW_API: bool insideMutuallyExclusiveRegions(Operation *op0, Operation *op1)
GREP_PATTERNS: insideMutuallyExclusiveRegions
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Complex dialect enums tablegen generation added
OLD_API: N/A
NEW_API: mlir/Dialect/Complex/IR/ComplexEnums.h.inc, ComplexEnums.cpp.inc
GREP_PATTERNS: ComplexEnums, mlir_tablegen
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: EmitC dialect CMakeLists.txt documentation generation updated
OLD_API: add_mlir_doc(EmitC EmitC Dialects/ -gen-dialect-doc)
NEW_API: add_mlir_doc(EmitC EmitC Dialects/ -gen-dialect-doc -dialect emitc)
GREP_PATTERNS: add_mlir_doc, -dialect emitc
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPU compilation interface tokenization API added
OLD_API: N/A
NEW_API: tokenizeAndRemoveSuffixCmdOptions(llvm::StringRef startsWith)
GREP_PATTERNS: tokenizeAndRemoveSuffixCmdOptions
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM tcgen05 ops added with intrinsic ID support
OLD_API: N/A
NEW_API: Tcgen05CpOp::getIntrinsicID, hasCmdOptions
GREP_PATTERNS: Tcgen05CpOp, getIntrinsicID, hasCmdOptions, Tcgen05CpSrcFormatAttr
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ROCDL raw ptr buffer load LDS op added
OLD_API: N/A
NEW_API: getAccessedOperands in ROCDL ops
GREP_PATTERNS: getAccessedOperands, RawPtrBufferLoadOp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg relayout ops tablegen generation added
OLD_API: N/A
NEW_API: mlir/Dialect/Linalg/IR/LinalgRelayoutOps.h.inc, LinalgRelayoutOps.cpp.inc
GREP_PATTERNS: LinalgRelayoutOps, mlir_tablegen
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg enums extended with join and concat operations
OLD_API: N/A
NEW_API: JoinTwoI32EnumAttrCaseList, ConcatI32EnumAtrCaseList
GREP_PATTERNS: JoinTwoI32EnumAttrCaseList, ConcatI32EnumAtrCaseList
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg structured ops documentation updated with examples
OLD_API: Generic op documentation
NEW_API: Updated documentation with tensor/memref mixing examples
GREP_PATTERNS: linalg.generic, ins, outs
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Math float classification ops added
OLD_API: N/A
NEW_API: Math_FloatClassificationOp base class, isfinite, isinf, isnan, isnormal ops
GREP_PATTERNS: Math_FloatClassificationOp, isfinite, isinf, isnan, isnormal
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRef subview type inference return type corrected
OLD_API: static Type inferResultType(...), static Type inferRankReducedResultType(...)
NEW_API: static MemRefType inferResultType(...), static MemRefType inferRankReducedResultType(...)
GREP_PATTERNS: inferResultType, inferRankReducedResultType, MemRefType
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Mesh ops builder and accessor signatures updated
OLD_API: getMesh() const { return mesh.getValue(); }
NEW_API: getMesh() const { return mesh ? mesh.getValue() : ""; }
GREP_PATTERNS: getMesh, mesh.getValue
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Mesh sharding interface constructor fixed
OLD_API: : shardingArray(std::move(shardingArray)), mesh(mesh) {}
NEW_API: : shardingArray(std::move(shardingArray)), mesh(mesh) { ... }
GREP_PATTERNS: ShardingInterface, shardingArray, mesh
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenMP mapper ID and declare mapper info added
OLD_API: N/A
NEW_API: OptionalAttr<FlatSymbolRefAttr>:$mapper_id, getDeclareMapperInfo(), getSymVal()
GREP_PATTERNS: mapper_id, getDeclareMapperInfo, getSymVal
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV control flow ops deprecation note added
OLD_API: OpTerminate documentation
NEW_API: OpTerminate marked deprecated with OpTerminateInvocation/OpDemoteToHelperInvocation alternatives
GREP_PATTERNS: OpTerminate, OpTerminateInvocation, OpDemoteToHelperInvocation
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV mesh ops added
OLD_API: N/A
NEW_API: mlir/Dialect/SPIRV/IR/SPIRVMeshOps.td with mesh dispatch ops
GREP_PATTERNS: SPIRVMeshOps, TaskPayloadWorkgroupEXT
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tensor CMakeLists.txt interface generation removed
OLD_API: TensorInterfaces.h.inc, TensorInterfaces.cpp.inc generation
NEW_API: Interfaces moved to Tensor.h directly
GREP_PATTERNS: TensorInterfaces, mlir_tablegen
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tensor pack/unpack ops removed from tensor dialect
OLD_API: tensor::PackOp, tensor::UnPackOp in TensorOps.td
NEW_API: Moved to linalg dialect
GREP_PATTERNS: tensor::PackOp, tensor::UnPackOp, Tensor_RelayoutOp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tensor utilities refactored for pack/unpack
OLD_API: dynOutDim parameter, getPackInverseDestPerm, getUnPackInverseSrcPerm in tensor utils
NEW_API: dynOutDims parameter, functions moved to linalg utils
GREP_PATTERNS: dynOutDim, dynOutDims, getPackInverseDestPerm, getUnPackInverseSrcPerm
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tosa enums and availability infrastructure added
OLD_API: N/A
NEW_API: TosaEnums.h.inc, TosaAvailability.h.inc, TosaOpAvailabilityImpl.inc
GREP_PATTERNS: TosaEnums, TosaAvailability, TosaOpAvailabilityImpl
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tosa target environment and profile compliance added
OLD_API: N/A
NEW_API: mlir/Dialect/Tosa/IR/TargetEnv.h, mlir/Dialect/Tosa/IR/TosaProfileCompliance.h
GREP_PATTERNS: TargetEnv, TosaProfileCompliance, ProfileInfoDepot
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tosa op base tablegen refactored with availability classes
OLD_API: buildFCOpWithQuantInfo
NEW_API: Tosa_I32Enum, Tosa_I32EnumAttr, Availability, Profile, Extension classes
GREP_PATTERNS: Tosa_I32Enum, Availability, Profile, Extension, queryFnRetType
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tosa ops zero point tensor type renamed to scalar tensor
OLD_API: Tosa_ZeroPointTensor
NEW_API: Tosa_ScalarTensor, Tosa_Rank0Tensor
GREP_PATTERNS: Tosa_ZeroPointTensor, Tosa_ScalarTensor, Tosa_Rank0Tensor
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tosa type base constraints added for scalar tensors
OLD_API: N/A
NEW_API: TosaScalarTensorOf constraint, IntegerAttr storage
GREP_PATTERNS: TosaScalarTensorOf, TosaRank0Tensor
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tosa validation options and decomposition API changed
OLD_API: void populateTosaDecomposeConv2D(MLIRContext *ctx, RewritePatternSet &patterns), ValidationOptions struct
NEW_API: ValidationOptions removed from public API
GREP_PATTERNS: populateTosaDecomposeConv2D, ValidationOptions, strictOperationSpecAlignment
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tosa profile type enum removed from passes
OLD_API: def TosaProfileType : I32EnumAttr<"TosaProfileEnum", "Tosa profile", ...>
NEW_API: Moved to TosaOpBase.td as Profile class
GREP_PATTERNS: TosaProfileType, TosaProfileEnum
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tosa conversion utilities extended
OLD_API: N/A
NEW_API: convertFromIntAttr(const DenseElementsAttr &attr, const int rank)
GREP_PATTERNS: convertFromIntAttr
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector dialect reshape ops documentation updated
OLD_API: Vector reshape documentation
NEW_API: Updated with stretching dimension terminology
GREP_PATTERNS: reshape, stretching
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: X86Vector dialect BF16 conversion op added
OLD_API: N/A
NEW_API: Packed single-precision to BF16 conversion op
GREP_PATTERNS: BF16, conversion, X86Vector
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU attrs optional parameters refactored
OLD_API: OptionalParameter<"MemorySpaceAttr">: $memory_space, OptionalParameter<"IntegerAttr", "1">: $chunk_size
NEW_API: Parameters restructured
GREP_PATTERNS: XeGPU, memory_space, chunk_size
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpAsmAttrInterface added to IR
OLD_API: N/A
NEW_API: mlir/IR/OpAsmAttrInterface.h.inc, OpAsmAttrInterface.cpp.inc
GREP_PATTERNS: OpAsmAttrInterface, mlir_tablegen
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: SetOperations header extended with set_intersects utility
OLD_API: N/A
NEW_API: set_intersects_impl, set_intersects in llvm/ADT/SetOperations.h
GREP_PATTERNS: set_intersects, set_intersects_impl
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Constants getMul and related methods removed
OLD_API: static Constant *getMul(Constant *C1, Constant *C2, bool HasNUW = false, bool HasNSW = false), getNSWMul, getNUWMul
NEW_API: Methods removed
GREP_PATTERNS: getMul, getNSWMul, getNUWMul
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIBuilder insertDeclare and insertLabel signatures changed
OLD_API: DbgInstPtr insertDeclare(..., BasicBlock *InsertBB, Instruction *InsertBefore), DbgInstPtr insertLabel(..., BasicBlock *InsertBB, Instruction *InsertBefore)
NEW_API: Signatures changed, insertDbgVariableRecord added
GREP_PATTERNS: insertDeclare, insertLabel, insertDbgVariableRecord, DbgInstPtr
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIBuilder createArrayType signature changed
OLD_API: N/A
NEW_API: DICompositeType *createArrayType(DIScope *Scope, StringRef Name, DIFile *File, unsigned LineNumber, uint64_t Size, uint32_t AlignInBits, DIType *Ty, DINodeArray Subscripts, ...)
GREP_PATTERNS: createArrayType
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DroppedVariableStats infrastructure added
OLD_API: N/A
NEW_API: llvm/IR/DroppedVariableStats.h, llvm/IR/DroppedVariableStatsIR.h
GREP_PATTERNS: DroppedVariableStats, DroppedVariableStatsIR, visitEveryInstruction, visitEveryDebugRecord
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IRBuilder constructor overloads changed
OLD_API: IRBuilder(LLVMContext &C, FolderTy Folder, InserterTy Inserter = InserterTy(), ...)
NEW_API: IRBuilder(LLVMContext &C, FolderTy Folder, InserterTy Inserter, ...), IRBuilder(LLVMContext &C, FolderTy Folder, MDNode *FPMathTag = nullptr, ArrayRef<OperandBundleDef> OpBundles = {})
GREP_PATTERNS: IRBuilder constructor, FolderTy, InserterTy
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IRBuilder CreateDereferenceableAssumption method added
OLD_API: N/A
NEW_API: CallInst *CreateDereferenceableAssumption(Value *PtrValue, Value *SizeValue)
GREP_PATTERNS: CreateDereferenceableAssumption
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: InstrTypes addRetAttrs and addParamAttrs methods added
OLD_API: N/A
NEW_API: void addRetAttrs(const AttrBuilder &B), void addParamAttrs(unsigned ArgNo, const AttrBuilder &B)
GREP_PATTERNS: addRetAttrs, addParamAttrs
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IntrinsicsNVVM StrJoin template added
OLD_API: N/A
NEW_API: class StrJoin<string sep, list<string> str_list>
GREP_PATTERNS: StrJoin
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: RuntimeLibcalls sincospi and fpext/fpround libcall names changed
OLD_API: HANDLE_LIBCALL(FPEXT_F16_F32, "__gnu_h2f_ieee"), HANDLE_LIBCALL(FPROUND_F32_F16, "__gnu_f2h_ieee")
NEW_API: HANDLE_LIBCALL(FPEXT_F16_F32, "__extendhfsf2"), HANDLE_LIBCALL(FPROUND_F32_F16, "__truncsfhf2"), HANDLE_LIBCALL(SINCOSPI_F32, "sincospif"), etc.
GREP_PATTERNS: SINCOSPI, __extendhfsf2, __truncsfhf2, __gnu_h2f_ieee, __gnu_f2h_ieee
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DebugCounter auto reference added
OLD_API: N/A
NEW_API: auto &C = Counters[Result]
GREP_PATTERNS: DebugCounter, Counters
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Error.h AlignedCharArrayUnion removed
OLD_API: #include "llvm/Support/AlignOf.h", AlignedCharArrayUnion<error_type> ErrorStorage
NEW_API: error_type ErrorStorage
GREP_PATTERNS: AlignedCharArrayUnion, ErrorStorage
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ErrorOr.h AlignedCharArrayUnion removed
OLD_API: #include "llvm/Support/AlignOf.h", AlignedCharArrayUnion<std::error_code> ErrorStorage
NEW_API: std::error_code ErrorStorage
GREP_PATTERNS: AlignedCharArrayUnion, ErrorStorage
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ModRef.h memory effects API extended
OLD_API: N/A
NEW_API: static MemoryEffectsBase errnoMemOnly(ModRefInfo MR = ModRefInfo::ModRef), static MemoryEffectsBase otherMemOnly(ModRefInfo MR = ModRefInfo::ModRef), bool onlyAccessesErrnoMem() const
GREP_PATTERNS: errnoMemOnly, otherMemOnly, onlyAccessesErrnoMem
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ScopedPrinter DelimitedScope struct definition moved
OLD_API: struct DelimitedScope; (forward declaration)
NEW_API: struct DelimitedScope { ... } (full definition)
GREP_PATTERNS: DelimitedScope, ScopedPrinter
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: TrailingObjects.h AlignOf.h include removed
OLD_API: #include "llvm/Support/AlignOf.h"
NEW_API: Include removed
GREP_PATTERNS: TrailingObjects, AlignOf
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: TypeName.h completely refactored with constexpr support
OLD_API: getTypeNameImpl(), getTypeName() using __PRETTY_FUNCTION__/__FUNCSIG__
NEW_API: getTypeName() constexpr with std::string_view, LLVM_GET_TYPE_NAME_CONSTEXPR, LLVM_GET_TYPE_NAME_STATIC_ASSERT macros
GREP_PATTERNS: getTypeName, LLVM_GET_TYPE_NAME_CONSTEXPR, LLVM_GET_TYPE_NAME_STATIC_ASSERT, std::string_view
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DataFlow framework ProgramPoint renamed to LatticeAnchor
OLD_API: inline raw_ostream &operator<<(raw_ostream &os, ProgramPoint point), inline raw_ostream &operator<<(raw_ostream &os, LatticeAnchor anchor)
NEW_API: inline raw_ostream &operator<<(raw_ostream &os, const ProgramPoint &point), inline raw_ostream &operator<<(raw_ostream &os, const LatticeAnchor &anchor)
GREP_PATTERNS: ProgramPoint, LatticeAnchor, operator<<
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: FlatLinearValueConstraints dump methods added
OLD_API: N/A
NEW_API: void dumpPretty() const, void dumpRow(ArrayRef<int64_t> row, bool fixedColWidth = true) const
GREP_PATTERNS: dumpPretty, dumpRow