# LLVM Changelog Analysis
**From:** 8404b29b4151
**To:** d78ff5f6a9c1

## Breaking Changes

- **[llvm-ir]** PatternMatch match() methods now const-qualified
  - Old: `template <typename OpTy> bool match(OpTy *V)`
  - New: `template <typename OpTy> bool match(OpTy *V) const`
  - Grep patterns: match\(.*\)\s*\{, PatternMatch\.h
- **[llvm-adt]** APInt abds/abdu return type changed from const APInt to APInt
  - Old: `inline const APInt abds(const APInt &A, const APInt &B)`
  - New: `inline APInt abds(const APInt &A, const APInt &B)`
  - Grep patterns: abds\(, abdu\(, APInt\.h
- **[llvm-ir]** IntrinsicInst class hierarchy refactored - AtomicMemIntrinsic classes removed
  - Old: `class AtomicMemIntrinsic, AtomicMemSetInst, AtomicMemTransferInst, AtomicMemCpyInst, AtomicMemMoveInst, MemSetPatternIntrinsic`
  - New: `MemSetPatternInst with isAtomic() method, MemIntrinsic extended with atomic support`
  - Grep patterns: AtomicMemIntrinsic, AtomicMemSetInst, AtomicMemTransferInst, AtomicMemCpyInst, AtomicMemMoveInst, MemSetPatternIntrinsic, IntrinsicInst\.h
- **[llvm-support]** fatal_error_handler_t signature changed to include reason parameter
  - Old: `typedef void (*fatal_error_handler_t)(void *user_data, bool gen_crash_diag)`
  - New: `typedef void (*fatal_error_handler_t)(void *user_data, const char *reason, bool gen_crash_diag)`
  - Grep patterns: fatal_error_handler_t, install_fatal_error_handler, ErrorHandling\.h
- **[llvm-support]** llvm_unreachable_internal signature changed and marked [[noreturn]]
  - Old: `void llvm_unreachable_internal(const char *msg, const char *file, unsigned line)`
  - New: `[[noreturn]] void llvm_unreachable_internal(const char *msg, unsigned line)`
  - Grep patterns: llvm_unreachable_internal, llvm_unreachable, ErrorHandling\.h
- **[llvm-support]** DiffFilesWithTolerance signature changed to include AbsTol and RelTol parameters
  - Old: `int DiffFilesWithTolerance(StringRef FileA, StringRef FileB, std::string *Error)`
  - New: `int DiffFilesWithTolerance(StringRef FileA, StringRef FileB, double AbsTol, double RelTol, std::string *Error)`
  - Grep patterns: DiffFilesWithTolerance, FileUtilities\.h
- **[llvm-support]** Program.h ExecuteNoWait removes BitVector AffinityMask parameter
  - Old: `ProcessInfo ExecuteNoWait(..., BitVector *AffinityMask, ...)`
  - New: `ProcessInfo ExecuteNoWait(..., bool DetachProcess)`
  - Grep patterns: ExecuteNoWait, AffinityMask, Program\.h
- **[llvm-support]** VersionTuple withMajorReplaced() changed from inline to declaration
  - Old: `VersionTuple withMajorReplaced(unsigned NewMajor) const { ... }`
  - New: `VersionTuple withMajorReplaced(unsigned NewMajor) const;`
  - Grep patterns: withMajorReplaced, VersionTuple\.h
- **[llvm-ir]** Use destructor removed
  - Old: `~Use() { ... }`
  - New: `destructor removed/defaulted`
  - Grep patterns: Use\.h
- **[mlir-nvvm]** NVVM CvtToF6x2Op renamed to CvtF32x2ToF6x2Op
  - Old: `NVVM::CvtToF6x2Op`
  - New: `NVVM::CvtF32x2ToF6x2Op`
  - Grep patterns: CvtToF6x2Op, CvtF32x2ToF6x2Op, NVVMOps\.td
- **[mlir-vector]** Vector ops standardize base naming - getDpsInitsMutable returns getBaseMutable
  - Old: `MutableOperandRange getDpsInitsMutable() { return getSourceMutable(); }`
  - New: `MutableOperandRange getDpsInitsMutable() { return getBaseMutable(); }`
  - Grep patterns: getDpsInitsMutable, getBaseMutable, VectorOps\.td
- **[mlir-xegpu]** XeGPU attrs change ArrayRef<int> to ArrayRef<int32_t>
  - Old: `AttrBuilder with ArrayRef<int> lane_layout, lane_data`
  - New: `AttrBuilder with ArrayRef<int32_t> lane_layout, lane_data, order`
  - Grep patterns: lane_layout, lane_data, ArrayRef<int32_t>, XeGPUAttrs\.td
- **[mlir-sparse]** SparseTensor bit_width() replaces countl_zero() for max calculation
  - Old: `unsigned max() const { return 64 - llvm::countl_zero(storage); }`
  - New: `unsigned max() const { return llvm::bit_width(storage); }`
  - Grep patterns: bit_width, countl_zero, SparseTensor\.h
- **[mlir-builders]** Builders.h removes PrimitiveType forward declaration
  - Old: `class PrimitiveType; forward decl in Builders.h`
  - New: `PrimitiveType forward decl removed`
  - Grep patterns: PrimitiveType, Builders\.h
- **[mlir-dialect-conversion]** DialectConversion MaterializationCallbackFn renamed to SourceMaterializationCallbackFn
  - Old: `using MaterializationCallbackFn, wrapMaterialization, sourceMaterializations`
  - New: `using SourceMaterializationCallbackFn, wrapSourceMaterialization, sourceMaterializations`
  - Grep patterns: MaterializationCallbackFn, SourceMaterializationCallbackFn, wrapMaterialization, wrapSourceMaterialization, DialectConversion\.h

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: PatternMatch match() methods now const-qualified
OLD_API: template <typename OpTy> bool match(OpTy *V)
NEW_API: template <typename OpTy> bool match(OpTy *V) const
GREP_PATTERNS: match\(.*\)\s*\{, PatternMatch\.h
---

CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: APInt abds/abdu return type changed from const APInt to APInt
OLD_API: inline const APInt abds(const APInt &A, const APInt &B)
NEW_API: inline APInt abds(const APInt &A, const APInt &B)
GREP_PATTERNS: abds\(, abdu\(, APInt\.h
---

CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: DenseMap gains new methods keys(), values(), lookup_or(), emplace_or_assign()
OLD_API: DenseMap without keys/values/lookup_or/emplace_or_assign
NEW_API: DenseMap with keys(), values(), lookup_or(), emplace_or_assign()
GREP_PATTERNS: DenseMap::keys, DenseMap::values, lookup_or, emplace_or_assign
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: IntrinsicInst class hierarchy refactored - AtomicMemIntrinsic classes removed
OLD_API: class AtomicMemIntrinsic, AtomicMemSetInst, AtomicMemTransferInst, AtomicMemCpyInst, AtomicMemMoveInst, MemSetPatternIntrinsic
NEW_API: MemSetPatternInst with isAtomic() method, MemIntrinsic extended with atomic support
GREP_PATTERNS: AtomicMemIntrinsic, AtomicMemSetInst, AtomicMemTransferInst, AtomicMemCpyInst, AtomicMemMoveInst, MemSetPatternIntrinsic, IntrinsicInst\.h
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: InlineAsm gains getAsmString() and getConstraintString() accessors
OLD_API: InlineAsm without public getAsmString/getConstraintString
NEW_API: StringRef getAsmString() const, StringRef getConstraintString() const
GREP_PATTERNS: getAsmString, getConstraintString, InlineAsm\.h
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: DebugLoc gains isSameSourceLocation() method
OLD_API: DebugLoc without isSameSourceLocation
NEW_API: bool isSameSourceLocation(const DebugLoc &Other) const
GREP_PATTERNS: isSameSourceLocation, DebugLoc\.h
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: LLVMContext gains DILocation atom group waterline tracking methods
OLD_API: LLVMContext without updateDILocationAtomGroupWaterline/incNextDILocationAtomGroup
NEW_API: void updateDILocationAtomGroupWaterline(uint64_t G), uint64_t incNextDILocationAtomGroup()
GREP_PATTERNS: updateDILocationAtomGroupWaterline, incNextDILocationAtomGroup, LLVMContext\.h
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Mangler adds HybridPatchableTargetSuffix constant
OLD_API: Mangler without HybridPatchableTargetSuffix
NEW_API: constexpr std::string_view HybridPatchableTargetSuffix = "$hp_target"
GREP_PATTERNS: HybridPatchableTargetSuffix, Mangler\.h
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: fatal_error_handler_t signature changed to include reason parameter
OLD_API: typedef void (*fatal_error_handler_t)(void *user_data, bool gen_crash_diag)
NEW_API: typedef void (*fatal_error_handler_t)(void *user_data, const char *reason, bool gen_crash_diag)
GREP_PATTERNS: fatal_error_handler_t, install_fatal_error_handler, ErrorHandling\.h
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: llvm_unreachable_internal signature changed and marked [[noreturn]]
OLD_API: void llvm_unreachable_internal(const char *msg, const char *file, unsigned line)
NEW_API: [[noreturn]] void llvm_unreachable_internal(const char *msg, unsigned line)
GREP_PATTERNS: llvm_unreachable_internal, llvm_unreachable, ErrorHandling\.h
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: DiffFilesWithTolerance signature changed to include AbsTol and RelTol parameters
OLD_API: int DiffFilesWithTolerance(StringRef FileA, StringRef FileB, std::string *Error)
NEW_API: int DiffFilesWithTolerance(StringRef FileA, StringRef FileB, double AbsTol, double RelTol, std::string *Error)
GREP_PATTERNS: DiffFilesWithTolerance, FileUtilities\.h
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: Program.h ExecuteNoWait removes BitVector AffinityMask parameter
OLD_API: ProcessInfo ExecuteNoWait(..., BitVector *AffinityMask, ...)
NEW_API: ProcessInfo ExecuteNoWait(..., bool DetachProcess)
GREP_PATTERNS: ExecuteNoWait, AffinityMask, Program\.h
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: TrailingObjects gains ArrayRef-based getTrailingObjects() methods
OLD_API: TrailingObjects without ArrayRef-based accessors
NEW_API: ArrayRef<T> getTrailingObjects(size_t N) const, MutableArrayRef<T> getTrailingObjects(size_t N)
GREP_PATTERNS: getTrailingObjects, TrailingObjects\.h
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: VersionTuple withMajorReplaced() changed from inline to declaration
OLD_API: VersionTuple withMajorReplaced(unsigned NewMajor) const { ... }
NEW_API: VersionTuple withMajorReplaced(unsigned NewMajor) const;
GREP_PATTERNS: withMajorReplaced, VersionTuple\.h
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Value class use list handling refactored
OLD_API: materialized_use_empty() with implementation, materialized_use_begin() with implementation, hasOneUse() without UseList check
NEW_API: materialized_use_empty() returns UseList == nullptr, hasOneUse() checks UseList && hasSingleElement(uses())
GREP_PATTERNS: materialized_use_empty, materialized_use_begin, hasOneUse, Value\.h
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Value gains hasUseList() method
OLD_API: Value without hasUseList
NEW_API: bool hasUseList() const { return !isa<ConstantData>(this); }
GREP_PATTERNS: hasUseList, Value\.h
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Use destructor removed
OLD_API: ~Use() { ... }
NEW_API: destructor removed/defaulted
GREP_PATTERNS: ~Use, Use\.h
---

CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: ValueMap gains DMAtomT type alias for metadata atom group tracking
OLD_API: ValueMap without DMAtomT
NEW_API: using DMAtomT = SmallDenseMap<std::pair<Metadata *, uint64_t>, uint64_t>
GREP_PATTERNS: DMAtomT, ValueMap\.h
---

CATEGORY: breaking
COMPONENT: mlir-affine
SUMMARY: Affine dialect gains new passes createAffineParallelizePass and createRaiseMemrefToAffine
OLD_API: Affine passes without parallelization and memref-to-affine conversion
NEW_API: std::unique_ptr<OperationPass<func::FuncOp>> createAffineParallelizePass(), createRaiseMemrefToAffine()
GREP_PATTERNS: createAffineParallelizePass, createRaiseMemrefToAffine, Affine/Passes\.h
---

CATEGORY: breaking
COMPONENT: mlir-affine
SUMMARY: Affine Passes.h adds forward declaration for MemRefDialect
OLD_API: Affine Passes.h without memref namespace forward decl
NEW_API: namespace memref { class MemRefDialect; }
GREP_PATTERNS: MemRefDialect, Affine/Passes\.h
---

CATEGORY: breaking
COMPONENT: mlir-linalg
SUMMARY: Linalg batch_reduce_matmul op gains transpose/broadcast semantics
OLD_API: batch_reduce_matmul without explicit transpose/broadcast attributes
NEW_API: batch_reduce_matmul with cast attribute and explicit transpose/broadcast support
GREP_PATTERNS: batch_reduce_matmul, transpose, broadcast, LinalgStructuredOps\.td
---

CATEGORY: breaking
COMPONENT: mlir-nvvm
SUMMARY: NVVM CvtToF6x2Op renamed to CvtF32x2ToF6x2Op
OLD_API: NVVM::CvtToF6x2Op
NEW_API: NVVM::CvtF32x2ToF6x2Op
GREP_PATTERNS: CvtToF6x2Op, CvtF32x2ToF6x2Op, NVVMOps\.td
---

CATEGORY: breaking
COMPONENT: mlir-nvvm
SUMMARY: NVVM adds CVTFP8Type enum and new conversion ops
OLD_API: NVVM without CVTFP8Type, CvtF32x2ToF8x2Op, CvtF16x2ToF8x2Op, CvtBF16x2ToF8x2Op
NEW_API: CVTFP8Type enum, CvtF32x2ToF8x2Op, CvtF16x2ToF8x2Op, CvtBF16x2ToF8x2Op ops
GREP_PATTERNS: CVTFP8Type, CvtF32x2ToF8x2Op, CvtF16x2ToF8x2Op, CvtBF16x2ToF8x2Op, NVVMOps\.td
---

CATEGORY: breaking
COMPONENT: mlir-nvvm
SUMMARY: NVVM adds DotAccumulate4WayType enum and dot.accumulate.4way op
OLD_API: NVVM without DotAccumulate4WayType
NEW_API: DotAccumulate4WayType enum with getIntrinsicID method
GREP_PATTERNS: DotAccumulate4WayType, NVVMOps\.td
---

CATEGORY: breaking
COMPONENT: mlir-vector
SUMMARY: Vector ops standardize base naming - getDpsInitsMutable returns getBaseMutable
OLD_API: MutableOperandRange getDpsInitsMutable() { return getSourceMutable(); }
NEW_API: MutableOperandRange getDpsInitsMutable() { return getBaseMutable(); }
GREP_PATTERNS: getDpsInitsMutable, getBaseMutable, VectorOps\.td
---

CATEGORY: breaking
COMPONENT: mlir-xegpu
SUMMARY: XeGPU attrs change ArrayRef<int> to ArrayRef<int32_t>
OLD_API: AttrBuilder with ArrayRef<int> lane_layout, lane_data
NEW_API: AttrBuilder with ArrayRef<int32_t> lane_layout, lane_data, order
GREP_PATTERNS: lane_layout, lane_data, ArrayRef<int32_t>, XeGPUAttrs\.td
---

CATEGORY: breaking
COMPONENT: mlir-xegpu
SUMMARY: XeGPU TensorDescType gains dropLayouts() method
OLD_API: TensorDescType without dropLayouts
NEW_API: TensorDescType dropLayouts()
GREP_PATTERNS: dropLayouts, XeGPUTypes\.td
---

CATEGORY: breaking
COMPONENT: mlir-xegpu
SUMMARY: XeGPU LayoutAttr gains dropSgLayoutAndData() and dropInstData() methods
OLD_API: LayoutAttr without dropSgLayoutAndData/dropInstData
NEW_API: LayoutAttr dropSgLayoutAndData(), LayoutAttr dropInstData()
GREP_PATTERNS: dropSgLayoutAndData, dropInstData, XeGPUAttrs\.td
---

CATEGORY: breaking
COMPONENT: mlir-openacc
SUMMARY: OpenACC loop op gains device type specific methods for collapse, tile, vector, worker, gang
OLD_API: OpenACC loop without device-type-specific setters
NEW_API: setCollapseForDeviceTypes, setTileForDeviceTypes, addVectorOperand, addWorkerNumOperand, addGangOperands, etc.
GREP_PATTERNS: setCollapseForDeviceTypes, setTileForDeviceTypes, addVectorOperand, OpenACCOps\.td
---

CATEGORY: breaking
COMPONENT: mlir-sparse
SUMMARY: SparseTensor bit_width() replaces countl_zero() for max calculation
OLD_API: unsigned max() const { return 64 - llvm::countl_zero(storage); }
NEW_API: unsigned max() const { return llvm::bit_width(storage); }
GREP_PATTERNS: bit_width, countl_zero, SparseTensor\.h
---

CATEGORY: breaking
COMPONENT: mlir-builders
SUMMARY: Builders.h removes PrimitiveType forward declaration
OLD_API: class PrimitiveType; forward decl in Builders.h
NEW_API: PrimitiveType forward decl removed
GREP_PATTERNS: PrimitiveType, Builders\.h
---

CATEGORY: breaking
COMPONENT: mlir-vector-interfaces
SUMMARY: VectorInterfaces gains getSource() method
OLD_API: VectorInterfaces without getSource
NEW_API: ::mlir::Value getSource()
GREP_PATTERNS: getSource, VectorInterfaces\.td
---

CATEGORY: breaking
COMPONENT: mlir-dialect-conversion
SUMMARY: DialectConversion MaterializationCallbackFn renamed to SourceMaterializationCallbackFn
OLD_API: using MaterializationCallbackFn, wrapMaterialization, sourceMaterializations
NEW_API: using SourceMaterializationCallbackFn, wrapSourceMaterialization, sourceMaterializations
GREP_PATTERNS: MaterializationCallbackFn, SourceMaterializationCallbackFn, wrapMaterialization, wrapSourceMaterialization, DialectConversion\.h
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: HandleLLVMOptions adds -Wno-unnecessary-virtual-specifier flag support
OLD_API: HandleLLVMOptions without unnecessary-virtual-specifier warning suppression
NEW_API: add_flag_if_supported("-Wno-unnecessary-virtual-specifier" CXX_SUPPORTS_UNNECESSARY_VIRTUAL_FLAG)
GREP_PATTERNS: unnecessary-virtual-specifier, HandleLLVMOptions\.cmake
---

CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: bit.h adds __managarm__ platform support
OLD_API: bit.h without __managarm__ check
NEW_API: defined(__managarm__) added to platform checks
GREP_PATTERNS: __managarm__, bit\.h
---

CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: STLExtras gains uninitialized_copy function
OLD_API: STLExtras without uninitialized_copy
NEW_API: auto uninitialized_copy(R &&Src, IterTy Dst)
GREP_PATTERNS: uninitialized_copy, STLExtras\.h
---

CATEGORY: breaking
COMPONENT: llvm-adt
SUMMARY: MapVector gains getArrayRef() const method
OLD_API: MapVector without getArrayRef
NEW_API: ArrayRef<value_type> getArrayRef() const { return Vector; }
GREP_PATTERNS: getArrayRef, MapVector\.h
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: JSON support adds fromJSON for unsigned int
OLD_API: JSON without unsigned int fromJSON
NEW_API: inline bool fromJSON(const Value &E, unsigned int &Out, Path P)
GREP_PATTERNS: fromJSON, unsigned int, JSON\.h
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: InstructionCost.h adds tuple include
OLD_API: InstructionCost.h without tuple include
NEW_API: #include <tuple>
GREP_PATTERNS: InstructionCost\.h, tuple
---

CATEGORY: breaking
COMPONENT: llvm-support
SUMMARY: TargetOpcodes.def adds G_FMINIMUMNUM and G_FMAXIMUMNUM opcodes
OLD_API: TargetOpcodes.def without G_FMINIMUMNUM/G_FMAXIMUMNUM
NEW_API: HANDLE_TARGET_OPCODE(G_FMINIMUMNUM), HANDLE_TARGET_OPCODE(G_FMAXIMUMNUM)
GREP_PATTERNS: G_FMINIMUMNUM, G_FMAXIMUMNUM, TargetOpcodes\.def
---