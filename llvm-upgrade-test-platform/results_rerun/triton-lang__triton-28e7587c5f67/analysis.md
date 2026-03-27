# LLVM Changelog Analysis
**From:** 49d5bb0ad0cb
**To:** ebf5d9ef7de2

## Breaking Changes

- **[llvm]** DenseMap and SmallDenseMap constructors refactored to use delegating constructors
  - Old: `DenseMap::init(unsigned InitNumEntries)`
  - New: `DenseMap delegating constructor pattern`
  - Grep patterns: DenseMap::init, SmallDenseMap::init, DenseMap(unsigned NumElementsToReserve)
- **[llvm]** DenseMap grow() method signature changed
  - Old: `void grow(unsigned AtLeast)`
  - New: `bool maybeMoveFast(DenseMap &&Other)`
  - Grep patterns: grow\(unsigned, maybeMoveFast
- **[llvm]** SmallDenseMap constructors refactored to use delegating constructors
  - Old: `SmallDenseMap::init(unsigned InitNumEntries)`
  - New: `SmallDenseMap delegating constructor pattern`
  - Grep patterns: SmallDenseMap::init, SmallDenseMap\(unsigned
- **[llvm]** AArch64 intrinsic template classes now accept optional Attrs parameter
  - Old: `class AdvSIMD_1VectorArg_Intrinsic`
  - New: `class AdvSIMD_1VectorArg_Intrinsic<list<IntrinsicProperty> Attrs = []>`
  - Grep patterns: AdvSIMD_1VectorArg_Intrinsic, AdvSIMD_2VectorArg_Intrinsic, AdvSIMD_3VectorArg_Intrinsic
- **[llvm]** AMDGPU intrinsic template WaveReduce changed default type parameter
  - Old: `class AMDGPUWaveReduce<LLVMType data_ty = llvm_anyint_ty>`
  - New: `class AMDGPUWaveReduce<LLVMType data_ty = llvm_any_ty>`
  - Grep patterns: AMDGPUWaveReduce, llvm_anyint_ty, llvm_any_ty
- **[llvm]** NVVMIntrinsicUtils header now includes APInt and Constants
  - Old: `(minimal includes)`
  - New: `#include "llvm/ADT/APInt.h", #include "llvm/IR/Constants.h", printTcgen05MMAKind, printTcgen05CollectorUsageOp`
  - Grep patterns: NVVMIntrinsicUtils.h, printTcgen05MMAKind, printTcgen05CollectorUsageOp
- **[llvm]** SystemZ zOS support headers reorganized
  - Old: `llvm/Support/SystemZ/zOSSupport.h with inline implementations`
  - New: `llvm/Support/SystemZ/zos_wrappers/string.h with asm declarations`
  - Grep patterns: zOSSupport.h, zos_wrappers/string.h, strsignal, strnlen
- **[mlir]** ArithCommon converter changed from getOverflowFlags to getPropAttr
  - Old: `LLVM::IntegerOverflowFlags getOverflowFlags() const`
  - New: `Attribute getPropAttr() const`
  - Grep patterns: getOverflowFlags, getPropAttr, IntegerOverflowFlagsAttr
- **[mlir]** LLVMCommon Pattern converter removed setNativeProperties and changed oneToOneRewrite signature
  - Old: `void setNativeProperties(Operation *op, IntegerOverflowFlags overflowFlags), LogicalResult oneToOneRewrite(Operation *op, StringRef targetOp, ValueRange operands, ArrayRef<NamedAttribute> targetAttrs, ...)`
  - New: `LogicalResult oneToOneRewrite(Operation *op, StringRef targetOp, ArrayRef<NamedAttribute> targetAttrs, ...)`
  - Grep patterns: setNativeProperties, oneToOneRewrite, adaptor.getOperands
- **[mlir]** LLVMCommon VectorPattern converter changed vectorOneToOneRewrite signature
  - Old: `LogicalResult vectorOneToOneRewrite(Operation *op, StringRef targetOp, ValueRange operands, ArrayRef<NamedAttribute> targetAttrs, ...)`
  - New: `LogicalResult vectorOneToOneRewrite(Operation *op, StringRef targetOp, ArrayRef<NamedAttribute> targetAttrs, ...)`
  - Grep patterns: vectorOneToOneRewrite
- **[mlir]** AMDGPU dialect documentation updated for ScaledExtPacked816Op
  - Old: `firstScaleByte range [0, 2], two bytes from scales`
  - New: `firstScaleByte range [0, 3], bytes depend on source type`
  - Grep patterns: ScaledExtPacked816Op, firstScaleByte, IntMaxValue
- **[mlir]** NVVM dialect documentation generation changed from -gen-dialect-doc to -gen-op-doc
  - Old: `add_mlir_doc(NVVMOps NVVMDialect Dialects/ -gen-dialect-doc -dialect=nvvm)`
  - New: `add_mlir_doc(NVVMOps NVVMOps Dialects/ -gen-op-doc)`
  - Grep patterns: NVVMOps, -gen-dialect-doc, -gen-op-doc
- **[mlir]** Tensor ExtractSliceOp and InsertSliceOp simplified to remove offset and stride parameters
  - Old: `ArrayRef<int64_t> staticOffsets, ArrayRef<int64_t> staticSizes, ArrayRef<int64_t> staticStrides`
  - New: `ArrayRef<int64_t> staticSizes (offsets and strides removed)`
  - Grep patterns: staticOffsets, staticStrides, ExtractSliceOp, InsertSliceOp
- **[mlir]** XeGPU dialect changed layout attribute type from XeGPU_LayoutAttr to DistributeLayoutAttr
  - Old: `OptionalAttr<XeGPU_LayoutAttr>:$layout`
  - New: `OptionalAttr<DistributeLayoutAttr>:$layout`
  - Grep patterns: XeGPU_LayoutAttr, DistributeLayoutAttr
- **[mlir]** PDLPatternMatch replaced OwningArrayRef with std::vector for type and value storage
  - Old: `llvm::OwningArrayRef<Type> storage, llvm::OwningArrayRef<Value> storage`
  - New: `std::vector<Type>, std::vector<Value>`
  - Grep patterns: OwningArrayRef, allocatedTypeRanges, allocatedValueRanges
- **[mlir]** Properties.td template updated to use fully qualified Attribute type
  - Old: `Attribute propAttr, SmallVector<Attribute> elems`
  - New: `::mlir::Attribute propAttr, SmallVector<::mlir::Attribute> elems`
  - Grep patterns: Properties.td, ::mlir::Attribute
- **[cmake]** HandleLLVMOptions.cmake updated for AIX semantic interposition and ThinLTO cache
  - Old: `-fno-semantic-interposition applied unconditionally on non-SystemZ GCC, ThinLTO cache only for Apple`
  - New: `-fno-semantic-interposition excluded on AIX, ThinLTO cache support added for AIX with -bplugin_opt`
  - Grep patterns: CMAKE_SYSTEM_NAME, -fno-semantic-interposition, -bplugin_opt:-legacy-thinlto-cache-dir

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DenseMap and SmallDenseMap constructors refactored to use delegating constructors
OLD_API: DenseMap::init(unsigned InitNumEntries)
NEW_API: DenseMap delegating constructor pattern
GREP_PATTERNS: DenseMap::init, SmallDenseMap::init, DenseMap(unsigned NumElementsToReserve)
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DenseMap grow() method signature changed
OLD_API: void grow(unsigned AtLeast)
NEW_API: bool maybeMoveFast(DenseMap &&Other)
GREP_PATTERNS: grow\(unsigned, maybeMoveFast
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: SmallDenseMap constructors refactored to use delegating constructors
OLD_API: SmallDenseMap::init(unsigned InitNumEntries)
NEW_API: SmallDenseMap delegating constructor pattern
GREP_PATTERNS: SmallDenseMap::init, SmallDenseMap\(unsigned
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Added LLVM_ABI export markers to IR API functions
OLD_API: bool isMaxSignedValue() const
NEW_API: LLVM_ABI bool isMaxSignedValue() const
GREP_PATTERNS: isMaxSignedValue, insertDeclareValue, findDVRDeclareValues
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: New intrinsic property classes for memory location and argument metadata
OLD_API: (no prior IntrRead/IntrWrite/ArgProperty classes)
NEW_API: IntrRead, IntrWrite, ArgProperty, ArgName, ImmArgPrinter, ArgInfo
GREP_PATTERNS: IntrRead, IntrWrite, ArgProperty, ImmArgPrinter
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: AArch64 intrinsic template classes now accept optional Attrs parameter
OLD_API: class AdvSIMD_1VectorArg_Intrinsic
NEW_API: class AdvSIMD_1VectorArg_Intrinsic<list<IntrinsicProperty> Attrs = []>
GREP_PATTERNS: AdvSIMD_1VectorArg_Intrinsic, AdvSIMD_2VectorArg_Intrinsic, AdvSIMD_3VectorArg_Intrinsic
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: AMDGPU intrinsic template WaveReduce changed default type parameter
OLD_API: class AMDGPUWaveReduce<LLVMType data_ty = llvm_anyint_ty>
NEW_API: class AMDGPUWaveReduce<LLVMType data_ty = llvm_any_ty>
GREP_PATTERNS: AMDGPUWaveReduce, llvm_anyint_ty, llvm_any_ty
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: NVVM intrinsics added block scale MMA support with new template classes
OLD_API: (no MMA_BLOCK_SCALE_NAME classes)
NEW_API: MMA_BLOCK_SCALE_NAME, MMA_SP_BLOCK_SCALE_NAME, NVVM_MMA_BLOCK_SCALE, NVVM_MMA_SP_BLOCK_SCALE
GREP_PATTERNS: MMA_BLOCK_SCALE, MMA_SP_BLOCK_SCALE, Tcgen05MMA
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: NVVMIntrinsicUtils header now includes APInt and Constants
OLD_API: (minimal includes)
NEW_API: #include "llvm/ADT/APInt.h", #include "llvm/IR/Constants.h", printTcgen05MMAKind, printTcgen05CollectorUsageOp
GREP_PATTERNS: NVVMIntrinsicUtils.h, printTcgen05MMAKind, printTcgen05CollectorUsageOp
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: BranchProbability added getBranchProbability static method and toDouble method
OLD_API: (no getBranchProbability or toDouble)
NEW_API: static BranchProbability getBranchProbability(double Prob), double toDouble() const
GREP_PATTERNS: getBranchProbability, toDouble
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: JSON Array erase method added
OLD_API: (no erase method on Array)
NEW_API: iterator erase(const_iterator P)
GREP_PATTERNS: Array::erase
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: SystemZ zOS support headers reorganized
OLD_API: llvm/Support/SystemZ/zOSSupport.h with inline implementations
NEW_API: llvm/Support/SystemZ/zos_wrappers/string.h with asm declarations
GREP_PATTERNS: zOSSupport.h, zos_wrappers/string.h, strsignal, strnlen
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Target opcodes added for unsigned and signed average operations
OLD_API: (no G_UAVGFLOOR, G_UAVGCEIL, G_SAVGFLOOR, G_SAVGCEIL)
NEW_API: G_UAVGFLOOR, G_UAVGCEIL, G_SAVGFLOOR, G_SAVGCEIL
GREP_PATTERNS: G_UAVGFLOOR, G_UAVGCEIL, G_SAVGFLOOR, G_SAVGCEIL
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ArithCommon converter changed from getOverflowFlags to getPropAttr
OLD_API: LLVM::IntegerOverflowFlags getOverflowFlags() const
NEW_API: Attribute getPropAttr() const
GREP_PATTERNS: getOverflowFlags, getPropAttr, IntegerOverflowFlagsAttr
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMCommon Pattern converter removed setNativeProperties and changed oneToOneRewrite signature
OLD_API: void setNativeProperties(Operation *op, IntegerOverflowFlags overflowFlags), LogicalResult oneToOneRewrite(Operation *op, StringRef targetOp, ValueRange operands, ArrayRef<NamedAttribute> targetAttrs, ...)
NEW_API: LogicalResult oneToOneRewrite(Operation *op, StringRef targetOp, ArrayRef<NamedAttribute> targetAttrs, ...)
GREP_PATTERNS: setNativeProperties, oneToOneRewrite, adaptor.getOperands
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMCommon VectorPattern converter changed vectorOneToOneRewrite signature
OLD_API: LogicalResult vectorOneToOneRewrite(Operation *op, StringRef targetOp, ValueRange operands, ArrayRef<NamedAttribute> targetAttrs, ...)
NEW_API: LogicalResult vectorOneToOneRewrite(Operation *op, StringRef targetOp, ArrayRef<NamedAttribute> targetAttrs, ...)
GREP_PATTERNS: vectorOneToOneRewrite
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU dialect documentation updated for ScaledExtPacked816Op
OLD_API: firstScaleByte range [0, 2], two bytes from scales
NEW_API: firstScaleByte range [0, 3], bytes depend on source type
GREP_PATTERNS: ScaledExtPacked816Op, firstScaleByte, IntMaxValue
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Arith dialect added Arith_IntBinaryOpWithExactFlag class
OLD_API: (no Arith_IntBinaryOpWithExactFlag)
NEW_API: class Arith_IntBinaryOpWithExactFlag<string mnemonic, list<Trait> traits = []>
GREP_PATTERNS: Arith_IntBinaryOpWithExactFlag
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPU pipeline added AllowPatternRollback option
OLD_API: (no AllowPatternRollback option)
NEW_API: llvm::cl::desc("Allow pattern rollback during dialect conversion")
GREP_PATTERNS: AllowPatternRollback
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM dialect documentation generation changed from -gen-dialect-doc to -gen-op-doc
OLD_API: add_mlir_doc(NVVMOps NVVMDialect Dialects/ -gen-dialect-doc -dialect=nvvm)
NEW_API: add_mlir_doc(NVVMOps NVVMOps Dialects/ -gen-op-doc)
GREP_PATTERNS: NVVMOps, -gen-dialect-doc, -gen-op-doc
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM ops added getIntrinsicIDAndArgs static methods for mbarrier operations
OLD_API: (no getIntrinsicIDAndArgs)
NEW_API: static mlir::NVVM::IDArgPair getIntrinsicIDAndArgs(Operation &op, LLVM::ModuleTranslation &mt, ...)
GREP_PATTERNS: getIntrinsicIDAndArgs, MBarrierExpectTxOp, MBarrierCompleteTxOp, MBarrierArriveDropOp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM ops added Tcgen05MMA and Tcgen05MMASparse operations with block scale variants
OLD_API: (no Tcgen05MMA operations)
NEW_API: Tcgen05MMAOp, Tcgen05MMASparseOp, Tcgen05MMABlockScaleOp, Tcgen05MMASparseBlockScaleOp, Tcgen05MMAWsOp, Tcgen05MMAWsSparseOp
GREP_PATTERNS: Tcgen05MMA, Tcgen05MMASparse, Tcgen05MMABlockScale, Tcgen05MMAWs
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC dialect added recipe attribute to data entry operations
OLD_API: OptionalAttr<SymbolRefArrayAttr>:$reductionRecipes, OptionalAttr<SymbolRefArrayAttr>:$privatizationRecipes, OptionalAttr<SymbolRefArrayAttr>:$firstprivatizationRecipes
NEW_API: OptionalAttr<SymbolRefAttr>:$recipe per operation
GREP_PATTERNS: reductionRecipes, privatizationRecipes, firstprivatizationRecipes, recipe
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC dialect added getRecipe and getFromDefaultClauseAttrName to interface
OLD_API: (no getRecipe or getFromDefaultClauseAttrName)
NEW_API: mlir::SymbolRefAttr getRecipe(mlir::Operation *accOp), static constexpr StringLiteral getFromDefaultClauseAttrName()
GREP_PATTERNS: getRecipe, getFromDefaultClauseAttrName
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC Transforms passes added device type options
OLD_API: (no device type enum options)
NEW_API: clEnumValN(mlir::acc::DeviceType::None, "none", "none"), clEnumValN(mlir::acc::DeviceType::Host, "host", "host"), etc.
GREP_PATTERNS: DeviceType::None, DeviceType::Host, DeviceType::Multicore, DeviceType::Nvidia, DeviceType::Radeon
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SCF dialect added getTiedBlockArgument method
OLD_API: (no getTiedBlockArgument)
NEW_API: BlockArgument getTiedBlockArgument(OpResult opResult)
GREP_PATTERNS: getTiedBlockArgument
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SCF TileUsingInterface added tileAndFuseConsumer function
OLD_API: (no tileAndFuseConsumer)
NEW_API: FailureOr<scf::SCFFuseConsumerOfSliceResult> tileAndFuseConsumer(RewriterBase &rewriter, Operation *consumer, MutableArrayRef<LoopLikeOpInterface> loops)
GREP_PATTERNS: tileAndFuseConsumer, SCFFuseConsumerOfSliceResult
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV control flow ops added optional literals and target operands
OLD_API: (no literals or targetOperands parameters)
NEW_API: OptionalAttr<AnyIntElementsAttr>:$literals, CArg<"ArrayRef<APInt>", "{}">:$literals, CArg<"ArrayRef<ValueRange>", "{}">:$targetOperands, getTargetOperands, getTargetOperandsMutable
GREP_PATTERNS: literals, targetOperands, getTargetOperands, getTargetOperandsMutable
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SparseTensor dialect added LoopOrderingStrategy::kDenseOuter option
OLD_API: (no kDenseOuter option)
NEW_API: clEnumValN(mlir::sparse_tensor::LoopOrderingStrategy::kDenseOuter, "dense-outer", ...)
GREP_PATTERNS: kDenseOuter, LoopOrderingStrategy
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tensor ExtractSliceOp and InsertSliceOp simplified to remove offset and stride parameters
OLD_API: ArrayRef<int64_t> staticOffsets, ArrayRef<int64_t> staticSizes, ArrayRef<int64_t> staticStrides
NEW_API: ArrayRef<int64_t> staticSizes (offsets and strides removed)
GREP_PATTERNS: staticOffsets, staticStrides, ExtractSliceOp, InsertSliceOp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tosa dialect added TosaNarrowI64ToI32Pass
OLD_API: (no TosaNarrowI64ToI32Pass)
NEW_API: def TosaNarrowI64ToI32Pass : Pass<"tosa-narrow-i64-to-i32", "func::FuncOp">
GREP_PATTERNS: TosaNarrowI64ToI32Pass, tosa-narrow-i64-to-i32
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tosa QuantUtils added getStorageElementTypeFromQuantized function
OLD_API: (no getStorageElementTypeFromQuantized)
NEW_API: Type getStorageElementTypeFromQuantized(quant::QuantizedType quantizedType)
GREP_PATTERNS: getStorageElementTypeFromQuantized
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: X86Vector dialect added TransformOps subdirectory and registration
OLD_API: (no TransformOps subdirectory)
NEW_API: mlir/Dialect/X86Vector/TransformOps/, X86VectorTransformOps.h, X86VectorTransformOps.td, registerTransformDialectExtension
GREP_PATTERNS: X86VectorTransformOps, TransformOps, registerTransformDialectExtension
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: X86Vector Transforms added populateVectorContractToFMAPatterns and populateVectorContractToPackedTypeDotProductPatterns
OLD_API: (no populateVectorContractToFMAPatterns or populateVectorContractToPackedTypeDotProductPatterns)
NEW_API: void populateVectorContractToFMAPatterns(RewritePatternSet &patterns), void populateVectorContractToPackedTypeDotProductPatterns(...)
GREP_PATTERNS: populateVectorContractToFMAPatterns, populateVectorContractToPackedTypeDotProductPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU dialect changed layout attribute type from XeGPU_LayoutAttr to DistributeLayoutAttr
OLD_API: OptionalAttr<XeGPU_LayoutAttr>:$layout
NEW_API: OptionalAttr<DistributeLayoutAttr>:$layout
GREP_PATTERNS: XeGPU_LayoutAttr, DistributeLayoutAttr
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU types added StaticShared2DMemRefOf class
OLD_API: (no StaticShared2DMemRefOf)
NEW_API: class StaticShared2DMemRefOf<list<Type> allowedTypes>
GREP_PATTERNS: StaticShared2DMemRefOf, StaticShared1DMemRefOf
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU TransformOps added slice_dims parameter
OLD_API: DefaultValuedOptionalAttr<DenseI64ArrayAttr, "{}">:$static_inst_data
NEW_API: DefaultValuedOptionalAttr<DenseI64ArrayAttr, "{}">:$static_inst_data, DefaultValuedOptionalAttr<DenseI64ArrayAttr, "{}">:$slice_dims
GREP_PATTERNS: slice_dims, sliceDims, static_inst_data
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: PDLPatternMatch replaced OwningArrayRef with std::vector for type and value storage
OLD_API: llvm::OwningArrayRef<Type> storage, llvm::OwningArrayRef<Value> storage
NEW_API: std::vector<Type>, std::vector<Value>
GREP_PATTERNS: OwningArrayRef, allocatedTypeRanges, allocatedValueRanges
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Properties.td template updated to use fully qualified Attribute type
OLD_API: Attribute propAttr, SmallVector<Attribute> elems
NEW_API: ::mlir::Attribute propAttr, SmallVector<::mlir::Attribute> elems
GREP_PATTERNS: Properties.td, ::mlir::Attribute
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Pass base class added canScheduleOn virtual method
OLD_API: (no canScheduleOn method)
NEW_API: virtual bool canScheduleOn(Operation *op) const, bool canScheduleOn(Operation *op) const final
GREP_PATTERNS: canScheduleOn
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Transforms passes header reorganized with new pass declarations
OLD_API: #define GEN_PASS_DECL_CSE, #define GEN_PASS_DECL_INLINER, #define GEN_PASS_DECL_SCCP, #define GEN_PASS_DECL_COMPOSITEFIXEDPOINTPASS, #define GEN_PASS_DECL_BUBBLEDOWNMEMORYSPACECASTS, #define GEN_PASS_DECL_GENERATERUNTIMEVERIFICATION
NEW_API: #define GEN_PASS_DECL_BUBBLEDOWNMEMORYSPACECASTS, #define GEN_PASS_DECL_CSE, #define GEN_PASS_DECL_COMPOSITEFIXEDPOINTPASS, #define GEN_PASS_DECL_GENERATERUNTIMEVERIFICATION, #define GEN_PASS_DECL_INLINER, #define GEN_PASS_DECL_SCCP
GREP_PATTERNS: GEN_PASS_DECL_BUBBLEDOWNMEMORYSPACECASTS, GEN_PASS_DECL_GENERATERUNTIMEVERIFICATION
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: HandleLLVMOptions.cmake updated for AIX semantic interposition and ThinLTO cache
OLD_API: -fno-semantic-interposition applied unconditionally on non-SystemZ GCC, ThinLTO cache only for Apple
NEW_API: -fno-semantic-interposition excluded on AIX, ThinLTO cache support added for AIX with -bplugin_opt
GREP_PATTERNS: CMAKE_SYSTEM_NAME, AIX, -fno-semantic-interposition, -bplugin_opt:-legacy-thinlto-cache-dir
---