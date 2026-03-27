# LLVM Changelog Analysis
**From:** 0ea4fb92648b
**To:** 71a977d0d611

## Breaking Changes

- **[llvm-adt]** Container range constructors now use from_range_t tag instead of iterator_range
  - Old: `SmallSet(const iterator_range<RangeT> &R)`
  - New: `SmallSet(llvm::from_range_t, Range &&R)`
  - Grep patterns: SmallSet\(, DenseSet\(, SetVector\(, SmallPtrSet\(, StringSet\(
- **[llvm-ir]** Constants element accessors changed from unsigned to uint64_t indices
  - Old: `uint64_t getElementAsInteger(unsigned i) const`
  - New: `uint64_t getElementAsInteger(uint64_t i) const`
  - Grep patterns: getElementAsInteger, getElementAsAPInt, getElementAsAPFloat, getElementAsFloat, getElementAsDouble, getElementAsConstant, getNumElements
- **[llvm-ir]** DebugInfoMetadata DICompositeType constructor signature changed
  - Old: `DICompositeType constructor with Rank, Annotations parameters`
  - New: `DICompositeType constructor with reordered parameters, BitStride added`
  - Grep patterns: DICompositeType, getCanonicalMDString
- **[llvm-support]** LLVM_DUMP_METHOD macro definition changed
  - Old: `#define LLVM_DUMP_METHOD LLVM_ATTRIBUTE_NOINLINE LLVM_ATTRIBUTE_USED`
  - New: `#define LLVM_DUMP_METHOD with LLVM_ATTRIBUTE_RETAIN`
  - Grep patterns: LLVM_DUMP_METHOD, LLVM_ATTRIBUTE_RETAIN
- **[mlir-scf]** SCF ensureTerminator removed from public API
  - Old: `static void ensureTerminator(Region & region, OpBuilder & builder, ...)`
  - New: `N/A (removed)`
  - Grep patterns: ensureTerminator
- **[mlir-scf]** tileAndFuseConsumerOfSlice signature changed to include loops parameter
  - Old: `tileAndFuseConsumerOfSlice(RewriterBase &rewriter, Operation *candidateSliceOp)`
  - New: `tileAndFuseConsumerOfSlice(RewriterBase &rewriter, Operation *candidateSliceOp, MutableArrayRef<LoopLikeOpInterface> loops)`
  - Grep patterns: tileAndFuseConsumerOfSlice, TileUsingInterface
- **[mlir-vector]** Vector gather lowering pattern function renamed
  - Old: `populateVectorGatherLoweringPatterns`
  - New: `populateVectorGatherToConditionalLoadPatterns`
  - Grep patterns: populateVectorGatherLoweringPatterns, populateVectorGatherToConditionalLoadPatterns
- **[mlir-transforms]** replaceOpWithMultiple API changed to use SmallVector instead of ArrayRef<ValueRange>
  - Old: `void replaceOpWithMultiple(Operation *op, ArrayRef<ValueRange> newValues)`
  - New: `void replaceOpWithMultiple(Operation *op, SmallVector<SmallVector<Value>> &&newValues)`
  - Grep patterns: replaceOpWithMultiple, DialectConversion
- **[mlir-context]** MLIRContext thread-local storage API removed
  - Old: `void disableThreadLocalStorage(bool disable = true), void enableThreadLocalStorage(bool enable = true)`
  - New: `N/A (removed)`
  - Grep patterns: disableThreadLocalStorage, enableThreadLocalStorage, MLIRContext
- **[mlir-gpu]** GPU module op trait order changed for DataLayoutOpInterface
  - Old: `DataLayoutOpInterface, HasDefaultDLTIDataLayout, IsolatedFromAbove, ...`
  - New: `IsolatedFromAbove, DataLayoutOpInterface, HasDefaultDLTIDataLayout, ...`
  - Grep patterns: GPU_GPUModuleOp, DataLayoutOpInterface, HasDefaultDLTIDataLayout
- **[cmake]** CMake MSVC compiler check syntax changed
  - Old: `if(${CMAKE_CXX_COMPILER_ID} STREQUAL MSVC)`
  - New: `if(CMAKE_CXX_COMPILER_ID STREQUAL "MSVC")`
  - Grep patterns: CMAKE_CXX_COMPILER_ID, STREQUAL

## Other Changes

- **[llvm-support]** New Mustache template library added to LLVM

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: Container range constructors now use from_range_t tag instead of iterator_range
OLD_API: SmallSet(const iterator_range<RangeT> &R)
NEW_API: SmallSet(llvm::from_range_t, Range &&R)
GREP_PATTERNS: SmallSet\(, DenseSet\(, SetVector\(, SmallPtrSet\(, StringSet\(
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Constants element accessors changed from unsigned to uint64_t indices
OLD_API: uint64_t getElementAsInteger(unsigned i) const
NEW_API: uint64_t getElementAsInteger(uint64_t i) const
GREP_PATTERNS: getElementAsInteger, getElementAsAPInt, getElementAsAPFloat, getElementAsFloat, getElementAsDouble, getElementAsConstant, getNumElements
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: DebugInfoMetadata DICompositeType constructor signature changed
OLD_API: DICompositeType constructor with Rank, Annotations parameters
NEW_API: DICompositeType constructor with reordered parameters, BitStride added
GREP_PATTERNS: DICompositeType, getCanonicalMDString
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: LLVM_DUMP_METHOD macro definition changed
OLD_API: #define LLVM_DUMP_METHOD LLVM_ATTRIBUTE_NOINLINE LLVM_ATTRIBUTE_USED
NEW_API: #define LLVM_DUMP_METHOD with LLVM_ATTRIBUTE_RETAIN
GREP_PATTERNS: LLVM_DUMP_METHOD, LLVM_ATTRIBUTE_RETAIN
---

CATEGORY: new
COMPONENT: llvm-support
SUMMARY: New Mustache template library added to LLVM
OLD_API: N/A
NEW_API: llvm::mustache::Template class with render, registerPartial, registerLambda methods
GREP_PATTERNS: llvm::mustache, Template, render, registerPartial, registerLambda
---

CATEGORY: breaking
COMPONENT: mlir-dataflow
SUMMARY: IntegerRangeAnalysis exposes maybeReplaceWithConstant utility
OLD_API: N/A
NEW_API: LogicalResult maybeReplaceWithConstant(DataFlowSolver &solver, RewriterBase &rewriter, Value value)
GREP_PATTERNS: maybeReplaceWithConstant, IntegerRangeAnalysis
---

CATEGORY: breaking
COMPONENT: mlir-quant
SUMMARY: New UniformQuantizedSubChannelType added for block-wise quantization
OLD_API: N/A
NEW_API: UniformQuantizedSubChannelType with blockSizes, quantizedDimensions parameters
GREP_PATTERNS: UniformQuantizedSubChannelType, getBlockSizes, getQuantizedDimensions, getBlockSizeInfo
---

CATEGORY: breaking
COMPONENT: mlir-spirv
SUMMARY: SPIRV dialect now has separate Interfaces subdirectory with image operation interfaces
OLD_API: N/A
NEW_API: mlir/Dialect/SPIRV/Interfaces/SPIRVImageInterfaces.h with ExplicitLodOpInterface
GREP_PATTERNS: SPIRVImageInterfaces, ExplicitLodOpInterface
---

CATEGORY: breaking
COMPONENT: mlir-scf
SUMMARY: SCF ensureTerminator removed from public API
OLD_API: static void ensureTerminator(Region & region, OpBuilder & builder, ...)
NEW_API: N/A (removed)
GREP_PATTERNS: ensureTerminator, scf::
---

CATEGORY: breaking
COMPONENT: mlir-scf
SUMMARY: tileAndFuseConsumerOfSlice signature changed to include loops parameter
OLD_API: tileAndFuseConsumerOfSlice(RewriterBase &rewriter, Operation *candidateSliceOp)
NEW_API: tileAndFuseConsumerOfSlice(RewriterBase &rewriter, Operation *candidateSliceOp, MutableArrayRef<LoopLikeOpInterface> loops)
GREP_PATTERNS: tileAndFuseConsumerOfSlice, TileUsingInterface
---

CATEGORY: breaking
COMPONENT: mlir-vector
SUMMARY: Vector gather lowering pattern function renamed
OLD_API: populateVectorGatherLoweringPatterns
NEW_API: populateVectorGatherToConditionalLoadPatterns
GREP_PATTERNS: populateVectorGatherLoweringPatterns, populateVectorGatherToConditionalLoadPatterns
---

CATEGORY: breaking
COMPONENT: mlir-transforms
SUMMARY: replaceOpWithMultiple API changed to use SmallVector instead of ArrayRef<ValueRange>
OLD_API: void replaceOpWithMultiple(Operation *op, ArrayRef<ValueRange> newValues)
NEW_API: void replaceOpWithMultiple(Operation *op, SmallVector<SmallVector<Value>> &&newValues)
GREP_PATTERNS: replaceOpWithMultiple, DialectConversion
---

CATEGORY: breaking
COMPONENT: mlir-enum
SUMMARY: Enum generation decoupled from attributes with new EnumInfo and EnumCase classes
OLD_API: EnumAttrCaseInfo, EnumAttrInfo, BitEnumAttrCaseBase
NEW_API: EnumCase, EnumInfo, BitEnumCaseBase, I32EnumCase, I64EnumCase, BitEnumCaseBit
GREP_PATTERNS: EnumCase, EnumInfo, I32EnumCase, I64EnumCase, BitEnumCaseBase, BitEnumCaseBit
---

CATEGORY: breaking
COMPONENT: mlir-interfaces
SUMMARY: ViewLikeInterface adds slice bounds verification utilities
OLD_API: N/A
NEW_API: verifyInBoundsSlice with SliceBoundsVerificationResult struct
GREP_PATTERNS: verifyInBoundsSlice, SliceBoundsVerificationResult, ViewLikeInterface
---

CATEGORY: breaking
COMPONENT: mlir-llvmir
SUMMARY: LLVM dialect adds DSOLocalEquivalentAttr for dso_local_equivalent operations
OLD_API: N/A
NEW_API: LLVM_DSOLocalEquivalentAttr with FlatSymbolRefAttr parameter
GREP_PATTERNS: DSOLocalEquivalentAttr, dso_local_equivalent, LLVM_DSOLocalEquivalentAttr
---

CATEGORY: breaking
COMPONENT: mlir-context
SUMMARY: MLIRContext thread-local storage API removed
OLD_API: void disableThreadLocalStorage(bool disable = true), void enableThreadLocalStorage(bool enable = true)
NEW_API: N/A (removed)
GREP_PATTERNS: disableThreadLocalStorage, enableThreadLocalStorage, MLIRContext
---

CATEGORY: breaking
COMPONENT: mlir-gpu
SUMMARY: GPU module op trait order changed for DataLayoutOpInterface
OLD_API: DataLayoutOpInterface, HasDefaultDLTIDataLayout, IsolatedFromAbove, ...
NEW_API: IsolatedFromAbove, DataLayoutOpInterface, HasDefaultDLTIDataLayout, ...
GREP_PATTERNS: GPU_GPUModuleOp, DataLayoutOpInterface, HasDefaultDLTIDataLayout
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: CMake MSVC compiler check syntax changed
OLD_API: if(${CMAKE_CXX_COMPILER_ID} STREQUAL MSVC)
NEW_API: if(CMAKE_CXX_COMPILER_ID STREQUAL "MSVC")
GREP_PATTERNS: CMAKE_CXX_COMPILER_ID, STREQUAL, MSVC
---