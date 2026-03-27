# LLVM Changelog Analysis
**From:** 51a24f5c6c69
**To:** 8c7674b8b3d7

## Breaking Changes

- **[mlir]** TOSA dialect removes quantization attributes, replaces with individual zero-point attributes
  - Old: `Tosa_UnaryOpQuantizationAttr, Tosa_ConvOpQuantizationAttr, Tosa_MatMulOpQuantizationAttr, Tosa_PadOpQuantizationAttr`
  - New: `input_zp (I32Attr), output_zp (I32Attr), weight_zp (I32Attr), a_zp (I32Attr), b_zp (I32Attr), input1_zp (I32Attr)`
  - Grep patterns: quantization_info, Tosa_UnaryOpQuantizationAttr, Tosa_ConvOpQuantizationAttr, Tosa_MatMulOpQuantizationAttr, Tosa_PadOpQuantizationAttr
- **[mlir]** Affine dialect LoopNestStateCollector adds memref operation tracking, removes hasNonAffineRegionOp
  - Old: `LoopNestStateCollector::hasNonAffineRegionOp`
  - New: `LoopNestStateCollector::memrefLoads, memrefStores, memrefFrees`
  - Grep patterns: hasNonAffineRegionOp, LoopNestStateCollector, memrefLoads, memrefStores, memrefFrees
- **[mlir]** MemRefDependenceGraph::addToNode signature changed to use ArrayRef instead of SmallVectorImpl
  - Old: `void addToNode(unsigned id, const SmallVectorImpl<Operation *> &loads, const SmallVectorImpl<Operation *> &stores)`
  - New: `void addToNode(unsigned id, ArrayRef<Operation *> loads, ArrayRef<Operation *> stores, ArrayRef<Operation *> memrefLoads, ArrayRef<Operation *> memrefStores, ArrayRef<Operation *> memrefFrees)`
  - Grep patterns: addToNode, MemRefDependenceGraph
- **[mlir]** CMake Python extension linking changed from CMAKE_MODULE_LINKER_FLAGS to target_link_options
  - Old: `set(CMAKE_MODULE_LINKER_FLAGS "${CMAKE_MODULE_LINKER_FLAGS} -Wl,-U -Wl,_PyClassMethod_New")`
  - New: `target_link_options(${libname} PUBLIC "LINKER:-U,_PyClassMethod_New")`
  - Grep patterns: CMAKE_MODULE_LINKER_FLAGS, _PyClassMethod_New, target_link_options
- **[llvm]** DIBuilder createClassType and createForwardDecl add IsScoped and Annotations parameters
  - Old: `createClassType(..., StringRef UniqueIdentifier = "")`
  - New: `createClassType(..., StringRef UniqueIdentifier = "", bool IsScoped = false, DINodeArray Annotations = nullptr)`
  - Grep patterns: createClassType, createForwardDecl, IsScoped, Annotations
- **[llvm]** DICompositeType adds EnumKind field and removes NumExtraInhabitants parameter
  - Old: `DICompositeType constructor with NumExtraInhabitants parameter`
  - New: `DICompositeType constructor with std::optional<uint32_t> EnumKind parameter, getEnumKind() method`
  - Grep patterns: EnumKind, NumExtraInhabitants, DICompositeType, getEnumKind
- **[llvm]** Support/Error.h adds createFileError overloads with variadic format arguments
  - Old: `createFileError(const Twine &F, std::error_code EC)`
  - New: `createFileError(const Twine &F, std::error_code EC, Error E), createFileError with format string and variadic args`
  - Grep patterns: createFileError, Error.h
- **[llvm]** StableHashing.h refactors structured bindings to explicit StringRef assignments
  - Old: `auto [P0, S0] = Name.rsplit(".content."), auto [P1, S1] = Name.rsplit(".llvm."), auto [P2, S2] = P1.rsplit(".__uniq.")`
  - New: `StringRef S0 = Name.rsplit(".content.").second, StringRef P1 = Name.rsplit(".llvm.").first`
  - Grep patterns: StableHashing, rsplit, structured bindings
- **[llvm]** GenericCycleImpl.h uses try_emplace for BlockDFSInfo insertion
  - Old: `BlockDFSInfo[Block] = {++Counter, ...}`
  - New: `bool Added = BlockDFSInfo.try_emplace(Block, ++Counter).second`
  - Grep patterns: try_emplace, BlockDFSInfo, GenericCycleImpl
- **[iree]** Update IREE to handle TOSA quantization attribute changes
  - Old: `Tosa_UnaryOpQuantizationAttr, Tosa_ConvOpQuantizationAttr, Tosa_MatMulOpQuantizationAttr, Tosa_PadOpQuantizationAttr`
  - New: `Individual I32Attr zero-point attributes (input_zp, output_zp, weight_zp, a_zp, b_zp, input1_zp)`
  - Grep patterns: quantization_info, Tosa_.*QuantizationAttr, tosa::.*Op
- **[iree]** Update IREE to handle Affine dialect LoopNestStateCollector changes
  - Old: `LoopNestStateCollector with hasNonAffineRegionOp field`
  - New: `LoopNestStateCollector with memrefLoads, memrefStores, memrefFrees fields`
  - Grep patterns: LoopNestStateCollector, hasNonAffineRegionOp, memrefLoads, memrefStores, memrefFrees
- **[iree]** Update IREE to handle MemRefDependenceGraph::addToNode signature change
  - Old: `addToNode(unsigned id, const SmallVectorImpl<Operation *> &loads, const SmallVectorImpl<Operation *> &stores)`
  - New: `addToNode(unsigned id, ArrayRef<Operation *> loads, ArrayRef<Operation *> stores, ArrayRef<Operation *> memrefLoads, ArrayRef<Operation *> memrefStores, ArrayRef<Operation *> memrefFrees)`
  - Grep patterns: addToNode, MemRefDependenceGraph
- **[iree]** Update IREE for LLVM DIBuilder API changes with IsScoped and Annotations parameters
  - Old: `createClassType(..., StringRef UniqueIdentifier = "")`
  - New: `createClassType(..., StringRef UniqueIdentifier = "", bool IsScoped = false, DINodeArray Annotations = nullptr)`
  - Grep patterns: createClassType, createForwardDecl, DIBuilder

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tensor dialect introduces TensorRelayoutOpInterface requiring new include
OLD_API: (no explicit interface header)
NEW_API: mlir/Dialect/Tensor/IR/TensorInterfaces.h.inc
GREP_PATTERNS: TensorRelayoutOpInterface, tensor.pack, tensor.unpack
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA dialect removes quantization attributes, replaces with individual zero-point attributes
OLD_API: Tosa_UnaryOpQuantizationAttr, Tosa_ConvOpQuantizationAttr, Tosa_MatMulOpQuantizationAttr, Tosa_PadOpQuantizationAttr
NEW_API: input_zp (I32Attr), output_zp (I32Attr), weight_zp (I32Attr), a_zp (I32Attr), b_zp (I32Attr), input1_zp (I32Attr)
GREP_PATTERNS: quantization_info, Tosa_UnaryOpQuantizationAttr, Tosa_ConvOpQuantizationAttr, Tosa_MatMulOpQuantizationAttr, Tosa_PadOpQuantizationAttr
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine dialect LoopNestStateCollector adds memref operation tracking, removes hasNonAffineRegionOp
OLD_API: LoopNestStateCollector::hasNonAffineRegionOp
NEW_API: LoopNestStateCollector::memrefLoads, memrefStores, memrefFrees
GREP_PATTERNS: hasNonAffineRegionOp, LoopNestStateCollector, memrefLoads, memrefStores, memrefFrees
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRefDependenceGraph::addToNode signature changed to use ArrayRef instead of SmallVectorImpl
OLD_API: void addToNode(unsigned id, const SmallVectorImpl<Operation *> &loads, const SmallVectorImpl<Operation *> &stores)
NEW_API: void addToNode(unsigned id, ArrayRef<Operation *> loads, ArrayRef<Operation *> stores, ArrayRef<Operation *> memrefLoads, ArrayRef<Operation *> memrefStores, ArrayRef<Operation *> memrefFrees)
GREP_PATTERNS: addToNode, MemRefDependenceGraph
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM dialect adds global alias support with new llvm.alias operation
OLD_API: (no alias operation)
NEW_API: llvm.alias operation with AliasOp class and getAlias method
GREP_PATTERNS: llvm.alias, AliasOp, getAlias
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM dialect globalOp adds initializer region support
OLD_API: llvm.global without initializer region
NEW_API: llvm.global with optional initializer region, getInitializerRegion, getInitializerBlock methods
GREP_PATTERNS: llvm.global, getInitializerRegion, getInitializerBlock
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM dialect adds Tcgen05AllocOp and Tcgen05DeallocOp with getIntrinsicIDAndArgs methods
OLD_API: (no Tcgen05 ops)
NEW_API: NVVM::Tcgen05AllocOp::getIntrinsicIDAndArgs, NVVM::Tcgen05DeallocOp::getIntrinsicIDAndArgs
GREP_PATTERNS: Tcgen05AllocOp, Tcgen05DeallocOp, getIntrinsicIDAndArgs
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ROCDL dialect adds new fp8/bf8 conversion operations with stochastic rounding
OLD_API: (no fp8/bf8 stochastic rounding ops)
NEW_API: rocdl.cvt_f32_to_fp8_stochastic, rocdl.cvt_f32_to_bf8_stochastic
GREP_PATTERNS: cvt_f32_to_fp8_stochastic, cvt_f32_to_bf8_stochastic, stochastic rounding
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVGPU dialect adds GPU dimension constraints as constexpr constants
OLD_API: (no dimension constants)
NEW_API: kMaxTotalBlockdim, kMaxBlockdimx, kMaxBlockdimy, kMaxBlockdimz, kMaxTotalGriddim, kMaxGriddimx, kMaxGriddimy, kMaxGriddimz
GREP_PATTERNS: kMaxTotalBlockdim, kMaxBlockdim, kMaxGriddim, NVGPU
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector-to-LLVM conversion registers interface via new namespace function
OLD_API: (implicit registration)
NEW_API: vector::registerConvertVectorToLLVMInterface(DialectRegistry &registry)
GREP_PATTERNS: registerConvertVectorToLLVMInterface, ConvertVectorToLLVM
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: CMake Python extension linking changed from CMAKE_MODULE_LINKER_FLAGS to target_link_options
OLD_API: set(CMAKE_MODULE_LINKER_FLAGS "${CMAKE_MODULE_LINKER_FLAGS} -Wl,-U -Wl,_PyClassMethod_New")
NEW_API: target_link_options(${libname} PUBLIC "LINKER:-U,_PyClassMethod_New")
GREP_PATTERNS: CMAKE_MODULE_LINKER_FLAGS, _PyClassMethod_New, target_link_options
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIBuilder createClassType and createForwardDecl add IsScoped and Annotations parameters
OLD_API: createClassType(..., StringRef UniqueIdentifier = "")
NEW_API: createClassType(..., StringRef UniqueIdentifier = "", bool IsScoped = false, DINodeArray Annotations = nullptr)
GREP_PATTERNS: createClassType, createForwardDecl, IsScoped, Annotations
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DICompositeType adds EnumKind field and removes NumExtraInhabitants parameter
OLD_API: DICompositeType constructor with NumExtraInhabitants parameter
NEW_API: DICompositeType constructor with std::optional<uint32_t> EnumKind parameter, getEnumKind() method
GREP_PATTERNS: EnumKind, NumExtraInhabitants, DICompositeType, getEnumKind
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: VectorType adds getOneNthElementsVectorType static method for vector scaling
OLD_API: (no vector scaling utility)
NEW_API: VectorType::getOneNthElementsVectorType(VectorType *VTy, unsigned Denominator)
GREP_PATTERNS: getOneNthElementsVectorType, VectorType
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IntrinsicInst adds ConvergenceControlInst with CreateAnchor, CreateEntry, CreateLoop methods
OLD_API: (no convergence control intrinsics)
NEW_API: ConvergenceControlInst::CreateAnchor, CreateEntry, CreateLoop
GREP_PATTERNS: ConvergenceControlInst, CreateAnchor, CreateEntry, CreateLoop
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Intrinsics.td adds LLVMOneThirdElementsVectorType, LLVMOneFifthElementsVectorType, LLVMOneSeventhElementsVectorType
OLD_API: (no fractional vector element types)
NEW_API: LLVMOneThirdElementsVectorType, LLVMOneFifthElementsVectorType, LLVMOneSeventhElementsVectorType
GREP_PATTERNS: OneThirdElementsVectorType, OneFifthElementsVectorType, OneSeventhElementsVectorType
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Support/Error.h adds createFileError overloads with variadic format arguments
OLD_API: createFileError(const Twine &F, std::error_code EC)
NEW_API: createFileError(const Twine &F, std::error_code EC, Error E), createFileError with format string and variadic args
GREP_PATTERNS: createFileError, Error.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: NVPTXAddrSpace.h adds DWARF_AddressSpace enum
OLD_API: (no DWARF address space enum)
NEW_API: enum DWARF_AddressSpace : unsigned
GREP_PATTERNS: DWARF_AddressSpace, NVPTXAddrSpace
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: StableHashing.h refactors structured bindings to explicit StringRef assignments
OLD_API: auto [P0, S0] = Name.rsplit(".content."), auto [P1, S1] = Name.rsplit(".llvm."), auto [P2, S2] = P1.rsplit(".__uniq.")
NEW_API: StringRef S0 = Name.rsplit(".content.").second, StringRef P1 = Name.rsplit(".llvm.").first
GREP_PATTERNS: StableHashing, rsplit, structured bindings
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: GenericCycleImpl.h uses try_emplace for BlockDFSInfo insertion
OLD_API: BlockDFSInfo[Block] = {++Counter, ...}
NEW_API: bool Added = BlockDFSInfo.try_emplace(Block, ++Counter).second
GREP_PATTERNS: try_emplace, BlockDFSInfo, GenericCycleImpl
---

CATEGORY: breaking
COMPONENT: iree
SUMMARY: Update IREE to handle TOSA quantization attribute changes
OLD_API: Tosa_UnaryOpQuantizationAttr, Tosa_ConvOpQuantizationAttr, Tosa_MatMulOpQuantizationAttr, Tosa_PadOpQuantizationAttr
NEW_API: Individual I32Attr zero-point attributes (input_zp, output_zp, weight_zp, a_zp, b_zp, input1_zp)
GREP_PATTERNS: quantization_info, Tosa_.*QuantizationAttr, tosa::.*Op
---

CATEGORY: breaking
COMPONENT: iree
SUMMARY: Update IREE to handle Affine dialect LoopNestStateCollector changes
OLD_API: LoopNestStateCollector with hasNonAffineRegionOp field
NEW_API: LoopNestStateCollector with memrefLoads, memrefStores, memrefFrees fields
GREP_PATTERNS: LoopNestStateCollector, hasNonAffineRegionOp, memrefLoads, memrefStores, memrefFrees
---

CATEGORY: breaking
COMPONENT: iree
SUMMARY: Update IREE to handle MemRefDependenceGraph::addToNode signature change
OLD_API: addToNode(unsigned id, const SmallVectorImpl<Operation *> &loads, const SmallVectorImpl<Operation *> &stores)
NEW_API: addToNode(unsigned id, ArrayRef<Operation *> loads, ArrayRef<Operation *> stores, ArrayRef<Operation *> memrefLoads, ArrayRef<Operation *> memrefStores, ArrayRef<Operation *> memrefFrees)
GREP_PATTERNS: addToNode, MemRefDependenceGraph
---

CATEGORY: breaking
COMPONENT: iree
SUMMARY: Update IREE to include new Tensor dialect TensorInterfaces header
OLD_API: (no explicit TensorInterfaces include)
NEW_API: #include "mlir/Dialect/Tensor/IR/TensorInterfaces.h.inc"
GREP_PATTERNS: TensorRelayoutOpInterface, TensorInterfaces
---

CATEGORY: breaking
COMPONENT: iree
SUMMARY: Update IREE for LLVM DIBuilder API changes with IsScoped and Annotations parameters
OLD_API: createClassType(..., StringRef UniqueIdentifier = "")
NEW_API: createClassType(..., StringRef UniqueIdentifier = "", bool IsScoped = false, DINodeArray Annotations = nullptr)
GREP_PATTERNS: createClassType, createForwardDecl, DIBuilder
---

CATEGORY: breaking
COMPONENT: iree
SUMMARY: Update IREE for LLVM DICompositeType EnumKind field addition
OLD_API: DICompositeType without EnumKind
NEW_API: DICompositeType with std::optional<uint32_t> EnumKind parameter and getEnumKind() method
GREP_PATTERNS: EnumKind, DICompositeType, getEnumKind
---