# LLVM Changelog Analysis
**From:** bc773632355b
**To:** 064f02dac0c8

## Breaking Changes

- **[mlir]** IntegerRelation::addLocalFloorDiv now returns unsigned index instead of void
  - Old: `void addLocalFloorDiv(ArrayRef<DynamicAPInt> dividend, DynamicAPInt divisor)`
  - New: `unsigned addLocalFloorDiv(ArrayRef<DynamicAPInt> dividend, DynamicAPInt divisor)`
  - Grep patterns: addLocalFloorDiv
- **[mlir]** LLVMTypeConverter::packFunctionResults signature changed with new optional parameter
  - Old: `Type packFunctionResults(TypeRange types, bool useBarePointerCallConv = false) const`
  - New: `Type packFunctionResults(TypeRange types, bool useBarePointerCallConv = false, SmallVector<SmallVector<Type>> *groupedTypes = nullptr) const`
  - Grep patterns: packFunctionResults
- **[mlir]** LLVMTypeConverter::convertCallingConventionType now returns LogicalResult and takes output parameter
  - Old: `Type convertCallingConventionType(Type type, bool useBarePointerCallConv = false) const`
  - New: `LogicalResult convertCallingConventionType(Type type, SmallVectorImpl<Type> &result, bool useBarePointerCallConv = false) const`
  - Grep patterns: convertCallingConventionType
- **[mlir]** LLVMTypeConverter::promoteBarePtrsToDescriptors replaced with promoteOperands
  - Old: `void promoteBarePtrsToDescriptors(ConversionPatternRewriter &rewriter, Location loc, ArrayRef<Type> stdTypes, SmallVectorImpl<Value> &values) const`
  - New: `SmallVector<Value, 4> promoteOperands(Location loc, ValueRange opOperands, ArrayRef<ValueRange> adaptorOperands, bool useBarePtrCallConv = false) const`
  - Grep patterns: promoteBarePtrsToDescriptors, promoteOperands
- **[mlir]** XeGPU dialect load_nd/store_nd/prefetch_nd ops updated with layout and offset support
  - Old: `load_nd, store_nd, prefetch_nd (previous signatures)`
  - New: `load_nd, store_nd, prefetch_nd with LayoutTrait and getMixedOffsets methods`
  - Grep patterns: load_nd, store_nd, prefetch_nd, LayoutTrait, getMixedOffsets
- **[mlir]** DialectConversion adds attachDebugMaterializationKind flag
  - Old: `ConversionPatternRewriter (previous version)`
  - New: `ConversionPatternRewriter with attachDebugMaterializationKind = false option`
  - Grep patterns: attachDebugMaterializationKind
- **[llvm]** SmallPtrSet refactored with NumNonEmpty renamed to NumEntries and size() logic changed
  - Old: `unsigned NumNonEmpty; size_type size() const { return NumNonEmpty - NumTombstones; }`
  - New: `unsigned NumEntries; size_type size() const { return NumEntries; }`
  - Grep patterns: NumNonEmpty, NumEntries, SmallPtrSet
- **[llvm]** BasicBlock::Number initialization changed from -1u to ~0u
  - Old: `unsigned Number = -1u`
  - New: `unsigned Number = ~0u`
  - Grep patterns: BasicBlock, Number = -1u, Number = ~0u
- **[llvm]** Instruction::dropUBImplyingAttrsAndMetadata now accepts optional Keep parameter
  - Old: `void dropUBImplyingAttrsAndMetadata()`
  - New: `void dropUBImplyingAttrsAndMetadata(ArrayRef<unsigned> Keep = {})`
  - Grep patterns: dropUBImplyingAttrsAndMetadata
- **[llvm]** NVVM intrinsics refactored PTXReadNCSRegIntrinsic to use template parameter
  - Old: `class PTXReadNCSRegIntrinsic_r32, class PTXReadNCSRegIntrinsic_r64`
  - New: `class PTXReadNCSRegIntrinsic<LLVMType ty>`
  - Grep patterns: PTXReadNCSRegIntrinsic, PTXReadNCSRegIntrinsic_r32, PTXReadNCSRegIntrinsic_r64
- **[llvm]** DXILABI header reorganized and getResourceClasses removed from public API
  - Old: `#include "llvm/Support/ScopedPrinter.h"; ArrayRef<EnumEntry<ResourceClass>> getResourceClasses()`
  - New: `Header reorganized; function may be internal only`
  - Grep patterns: getResourceClasses, DXILABI
- **[cmake]** LLVM_ENABLE_LIBCXX removed from LLVMConfig.cmake
  - Old: `set(LLVM_ENABLE_LIBCXX @LLVM_ENABLE_LIBCXX@)`
  - New: `Variable removed from exported config`
  - Grep patterns: LLVM_ENABLE_LIBCXX
- **[cmake]** HandleLLVMStdlib.cmake simplified by removing chrono header check
  - Old: `check_include_files("chrono" CXX_COMPILER_SUPPORTS_STDLIB_CHRONO LANGUAGE CXX)`
  - New: `Check removed; only compiler and linker flag checks remain`
  - Grep patterns: CXX_COMPILER_SUPPORTS_STDLIB_CHRONO, check_include_files
- **[cmake]** MLIR Python extension linking updated with additional undefined symbols
  - Old: `target_link_options(${libname} PUBLIC "LINKER:-U,_PyClassMethod_New")`
  - New: `target_link_options(${libname} PUBLIC "LINKER:-U,_PyClassMethod_New" "LINKER:-U,_PyCode_Addr2Location" "LINKER:-U,_PyFrame_GetLasti")`
  - Grep patterns: PyClassMethod_New, PyCode_Addr2Location, PyFrame_GetLasti

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IntegerRelation::addLocalFloorDiv now returns unsigned index instead of void
OLD_API: void addLocalFloorDiv(ArrayRef<DynamicAPInt> dividend, DynamicAPInt divisor)
NEW_API: unsigned addLocalFloorDiv(ArrayRef<DynamicAPInt> dividend, DynamicAPInt divisor)
GREP_PATTERNS: addLocalFloorDiv
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMTypeConverter::packFunctionResults signature changed with new optional parameter
OLD_API: Type packFunctionResults(TypeRange types, bool useBarePointerCallConv = false) const
NEW_API: Type packFunctionResults(TypeRange types, bool useBarePointerCallConv = false, SmallVector<SmallVector<Type>> *groupedTypes = nullptr) const
GREP_PATTERNS: packFunctionResults
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMTypeConverter::convertCallingConventionType now returns LogicalResult and takes output parameter
OLD_API: Type convertCallingConventionType(Type type, bool useBarePointerCallConv = false) const
NEW_API: LogicalResult convertCallingConventionType(Type type, SmallVectorImpl<Type> &result, bool useBarePointerCallConv = false) const
GREP_PATTERNS: convertCallingConventionType
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVMTypeConverter::promoteBarePtrsToDescriptors replaced with promoteOperands
OLD_API: void promoteBarePtrsToDescriptors(ConversionPatternRewriter &rewriter, Location loc, ArrayRef<Type> stdTypes, SmallVectorImpl<Value> &values) const
NEW_API: SmallVector<Value, 4> promoteOperands(Location loc, ValueRange opOperands, ArrayRef<ValueRange> adaptorOperands, bool useBarePtrCallConv = false) const
GREP_PATTERNS: promoteBarePtrsToDescriptors, promoteOperands
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: New OpenMP dialect operations omp.target_allocmem and omp.target_freemem added
OLD_API: N/A
NEW_API: TargetAllocMemOp, TargetFreeMemOp
GREP_PATTERNS: target_allocmem, target_freemem, TargetAllocMemOp, TargetFreeMemOp
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector dialect adds populateVectorFromElementsLoweringPatterns function
OLD_API: N/A
NEW_API: void populateVectorFromElementsLoweringPatterns(RewritePatternSet &patterns)
GREP_PATTERNS: populateVectorFromElementsLoweringPatterns
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector dialect adds unrollVectorOp utility function
OLD_API: N/A
NEW_API: LogicalResult unrollVectorOp(Operation *op, PatternRewriter &rewriter, UnrollVectorOpFn unrollFunc)
GREP_PATTERNS: unrollVectorOp, UnrollVectorOpFn
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU dialect MemDescType adds new methods and parameters
OLD_API: MemDescType (previous version)
NEW_API: MemDescType with shape, mem_layout parameters and new methods getStrides, cloneWith
GREP_PATTERNS: MemDescType, getMemLayout, getStrides, cloneWith
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU dialect load_nd/store_nd/prefetch_nd ops updated with layout and offset support
OLD_API: load_nd, store_nd, prefetch_nd (previous signatures)
NEW_API: load_nd, store_nd, prefetch_nd with LayoutTrait and getMixedOffsets methods
GREP_PATTERNS: load_nd, store_nd, prefetch_nd, LayoutTrait, getMixedOffsets
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DialectConversion adds attachDebugMaterializationKind flag
OLD_API: ConversionPatternRewriter (previous version)
NEW_API: ConversionPatternRewriter with attachDebugMaterializationKind = false option
GREP_PATTERNS: attachDebugMaterializationKind
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: SmallPtrSet refactored with NumNonEmpty renamed to NumEntries and size() logic changed
OLD_API: unsigned NumNonEmpty; size_type size() const { return NumNonEmpty - NumTombstones; }
NEW_API: unsigned NumEntries; size_type size() const { return NumEntries; }
GREP_PATTERNS: NumNonEmpty, NumEntries, SmallPtrSet
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: BasicBlock::Number initialization changed from -1u to ~0u
OLD_API: unsigned Number = -1u
NEW_API: unsigned Number = ~0u
GREP_PATTERNS: BasicBlock, Number = -1u, Number = ~0u
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Instruction::dropUBImplyingAttrsAndMetadata now accepts optional Keep parameter
OLD_API: void dropUBImplyingAttrsAndMetadata()
NEW_API: void dropUBImplyingAttrsAndMetadata(ArrayRef<unsigned> Keep = {})
GREP_PATTERNS: dropUBImplyingAttrsAndMetadata
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: NVVM intrinsics refactored PTXReadNCSRegIntrinsic to use template parameter
OLD_API: class PTXReadNCSRegIntrinsic_r32, class PTXReadNCSRegIntrinsic_r64
NEW_API: class PTXReadNCSRegIntrinsic<LLVMType ty>
GREP_PATTERNS: PTXReadNCSRegIntrinsic, PTXReadNCSRegIntrinsic_r32, PTXReadNCSRegIntrinsic_r64
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DXILABI header reorganized and getResourceClasses removed from public API
OLD_API: #include "llvm/Support/ScopedPrinter.h"; ArrayRef<EnumEntry<ResourceClass>> getResourceClasses()
NEW_API: Header reorganized; function may be internal only
GREP_PATTERNS: getResourceClasses, DXILABI
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: LLVM_ENABLE_LIBCXX removed from LLVMConfig.cmake
OLD_API: set(LLVM_ENABLE_LIBCXX @LLVM_ENABLE_LIBCXX@)
NEW_API: Variable removed from exported config
GREP_PATTERNS: LLVM_ENABLE_LIBCXX
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: HandleLLVMStdlib.cmake simplified by removing chrono header check
OLD_API: check_include_files("chrono" CXX_COMPILER_SUPPORTS_STDLIB_CHRONO LANGUAGE CXX)
NEW_API: Check removed; only compiler and linker flag checks remain
GREP_PATTERNS: CXX_COMPILER_SUPPORTS_STDLIB_CHRONO, check_include_files
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: MLIR Python extension linking updated with additional undefined symbols
OLD_API: target_link_options(${libname} PUBLIC "LINKER:-U,_PyClassMethod_New")
NEW_API: target_link_options(${libname} PUBLIC "LINKER:-U,_PyClassMethod_New" "LINKER:-U,_PyCode_Addr2Location" "LINKER:-U,_PyFrame_GetLasti")
GREP_PATTERNS: PyClassMethod_New, PyCode_Addr2Location, PyFrame_GetLasti
---