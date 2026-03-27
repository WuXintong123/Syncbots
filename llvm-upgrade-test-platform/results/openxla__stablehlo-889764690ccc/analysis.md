# LLVM Changelog Analysis
**From:** 2d287f51eff2
**To:** 741fef3a4453

## Breaking Changes

- **[llvm]** APInt absolute difference functions now return by value instead of const reference
  - Old: `const APInt abds(const APInt &A, const APInt &B)`
  - New: `APInt abds(const APInt &A, const APInt &B)`
- **[llvm]** InstVisitor removes visitMemSetInlineInst and visitMemCpyInlineInst methods
  - Old: `RetTy visitMemSetInlineInst(MemSetInlineInst &I), RetTy visitMemCpyInlineInst(MemCpyInlineInst &I)`
  - New: `N/A (methods removed)`
  - Grep patterns: visitMemSetInlineInst, visitMemCpyInlineInst
- **[llvm]** IntrinsicInst class hierarchy refactored - AtomicMemIntrinsic, MemSetInlineInst, MemCpyInlineInst, MemSetPatternIntrinsic classes removed
  - Old: `class AtomicMemIntrinsic, class AtomicMemSetInst, class AtomicMemTransferInst, class AtomicMemCpyInst, class AtomicMemMoveInst, class MemSetInlineInst, class MemSetPatternIntrinsic, class MemCpyInlineInst`
  - New: `MemSetPatternInst (renamed from MemSetPatternIntrinsic), isForceInlined(), isAtomic() methods added to MemIntrinsic`
  - Grep patterns: AtomicMemIntrinsic, MemSetInlineInst, MemCpyInlineInst, MemSetPatternIntrinsic, AtomicMemSetInst, AtomicMemTransferInst, AtomicMemCpyInst, AtomicMemMoveInst
- **[llvm]** PatternMatch.h - all match() methods now const qualified
  - Old: `template <typename OpTy> bool match(OpTy *V)`
  - New: `template <typename OpTy> bool match(OpTy *V) const`
  - Grep patterns: PatternMatch.h, match(OpTy, match(ITy, isValue(, isOpType(
- **[llvm]** Use destructor removed (inline definition deleted)
  - Old: `~Use() { ... }`
  - New: `N/A (destructor removed)`
  - Grep patterns: Use::~Use
- **[llvm]** Value class - hasUseList(), materialized_use_empty(), materialized_use_begin(), user_empty(), materialized_user_begin(), hasOneUse(), addUse() methods refactored
  - Old: `bool materialized_use_empty() const, use_iterator materialized_use_begin(), bool user_empty() const, user_iterator materialized_user_begin(), bool hasOneUse() const, void addUse(Use &U)`
  - New: `bool materialized_use_empty() const { return UseList == nullptr; }, use_iterator materialized_use_begin() { return use_iterator(UseList); }, bool user_empty() const { return use_empty(); }, user_iterator materialized_user_begin() { return user_iterator(UseList); }, bool hasOneUse() const { return UseList && hasSingleElement(uses()); }, void addUse(Use &U) { U.addToList(&UseList); }`
  - Grep patterns: hasUseList, materialized_use_empty, materialized_use_begin, user_empty, materialized_user_begin, hasOneUse, addUse
- **[llvm]** ErrorHandling.h - fatal_error_handler_t signature changed to include reason parameter
  - Old: `typedef void (*fatal_error_handler_t)(void *user_data, bool gen_crash_diag)`
  - New: `typedef void (*fatal_error_handler_t)(void *user_data, const char *reason, bool gen_crash_diag)`
  - Grep patterns: fatal_error_handler_t, install_fatal_error_handler, remove_fatal_error_handler, ScopedFatalErrorHandler
- **[llvm]** ErrorHandling.h - llvm_unreachable_internal now marked [[noreturn]] and file parameter removed
  - Old: `void llvm_unreachable_internal(const char *msg = nullptr, const char *file = nullptr, unsigned line = 0)`
  - New: `[[noreturn]] void llvm_unreachable_internal(const char *msg = nullptr, unsigned line = 0)`
  - Grep patterns: llvm_unreachable_internal, llvm_unreachable
- **[llvm]** FileUtilities.h - DiffFilesWithTolerance signature changed to include AbsTol and RelTol parameters
  - Old: `int DiffFilesWithTolerance(StringRef FileA, StringRef FileB, std::string *Error = nullptr)`
  - New: `int DiffFilesWithTolerance(StringRef FileA, StringRef FileB, double AbsTol, double RelTol, std::string *Error = nullptr)`
  - Grep patterns: DiffFilesWithTolerance
- **[llvm]** FileUtilities.h - FileRemover and FilePermissionsApplier classes formatting/whitespace changes
  - Old: `class FileRemover, class FilePermissionsApplier`
  - New: `class FileRemover, class FilePermissionsApplier (same functionality, formatting updated)`
  - Grep patterns: FileRemover, FilePermissionsApplier
- **[llvm]** GenericLoopInfoImpl.h - PreOrderWorklist member removed from loop analysis
  - Old: `SmallVector<LoopT *, 4> PreOrderLoops, PreOrderWorklist`
  - New: `SmallVector<LoopT *, 4> PreOrderLoops`
  - Grep patterns: PreOrderWorklist
- **[llvm]** Program.h - ExecuteNoWait signature changed - BitVector AffinityMask parameter removed
  - Old: `ProcessInfo ExecuteNoWait(..., BitVector *AffinityMask = nullptr, bool DetachProcess = false)`
  - New: `ProcessInfo ExecuteNoWait(..., bool DetachProcess = false)`
  - Grep patterns: ExecuteNoWait, AffinityMask
- **[llvm]** Signals.h - formatting/whitespace changes in function declarations
  - Old: `bool RemoveFileOnSignal(StringRef Filename, std::string* ErrMsg = nullptr)`
  - New: `bool RemoveFileOnSignal(StringRef Filename, std::string *ErrMsg = nullptr)`
  - Grep patterns: RemoveFileOnSignal, DontRemoveFileOnSignal, PrintStackTraceOnErrorSignal
- **[mlir]** NVVM dialect NVVMOps.td - CvtToF6x2Op renamed to CvtF32x2ToF6x2Op
  - Old: `NVVM::CvtToF6x2Op`
  - New: `NVVM::CvtF32x2ToF6x2Op`
  - Grep patterns: CvtToF6x2Op, CvtF32x2ToF6x2Op
- **[mlir]** SparseTensor dialect - max() method now uses llvm::bit_width instead of countl_zero
  - Old: `unsigned max() const { return 64 - llvm::countl_zero(storage); }`
  - New: `unsigned max() const { return llvm::bit_width(storage); }`
  - Grep patterns: bit_width, countl_zero
- **[mlir]** X86Vector dialect X86Vector.td - documentation updates for BF16/F16 conversion ops
  - Old: `Convert packed BF16 (16-bit) floating-point even-indexed elements`
  - New: `Convert scalar BF16 or F16 (16-bit) floating-point element stored at memory locations broadcast it to packed single-precision (32-bit) floating-point elements`
  - Grep patterns: X86Vector, broadcast
- **[mlir]** IR Builders.h removes unused PrimitiveType forward declaration
  - Old: `class PrimitiveType;`
  - New: `N/A (forward declaration removed)`
  - Grep patterns: PrimitiveType
- **[mlir]** Transforms DialectConversion.h - MaterializationCallbackFn renamed to SourceMaterializationCallbackFn
  - Old: `using MaterializationCallbackFn = ..., MaterializationCallbackFn wrapMaterialization(...), SmallVector<MaterializationCallbackFn, 2> sourceMaterializations`
  - New: `using SourceMaterializationCallbackFn = ..., SourceMaterializationCallbackFn wrapSourceMaterialization(...), SmallVector<SourceMaterializationCallbackFn, 2> sourceMaterializations`
  - Grep patterns: MaterializationCallbackFn, SourceMaterializationCallbackFn, wrapMaterialization, wrapSourceMaterialization

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APInt absolute difference functions now return by value instead of const reference
OLD_API: const APInt abds(const APInt &A, const APInt &B)
NEW_API: APInt abds(const APInt &A, const APInt &B)
GREP_PATTERNS: abds, abdu
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DenseMap gains new utility methods for keys(), values(), lookup_or(), and emplace_or_assign()
OLD_API: N/A
NEW_API: keys(), values(), lookup_or(), emplace_or_assign()
GREP_PATTERNS: DenseMap::keys, DenseMap::values, lookup_or, emplace_or_assign
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: MapVector adds getArrayRef() const method
OLD_API: N/A
NEW_API: ArrayRef<value_type> getArrayRef() const
GREP_PATTERNS: MapVector::getArrayRef
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DebugLoc adds isSameSourceLocation() method
OLD_API: N/A
NEW_API: bool isSameSourceLocation(const DebugLoc &Other) const
GREP_PATTERNS: isSameSourceLocation
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: InstVisitor removes visitMemSetInlineInst and visitMemCpyInlineInst methods
OLD_API: RetTy visitMemSetInlineInst(MemSetInlineInst &I), RetTy visitMemCpyInlineInst(MemCpyInlineInst &I)
NEW_API: N/A (methods removed)
GREP_PATTERNS: visitMemSetInlineInst, visitMemCpyInlineInst
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IntrinsicInst class hierarchy refactored - AtomicMemIntrinsic, MemSetInlineInst, MemCpyInlineInst, MemSetPatternIntrinsic classes removed
OLD_API: class AtomicMemIntrinsic, class AtomicMemSetInst, class AtomicMemTransferInst, class AtomicMemCpyInst, class AtomicMemMoveInst, class MemSetInlineInst, class MemSetPatternIntrinsic, class MemCpyInlineInst
NEW_API: MemSetPatternInst (renamed from MemSetPatternIntrinsic), isForceInlined(), isAtomic() methods added to MemIntrinsic
GREP_PATTERNS: AtomicMemIntrinsic, MemSetInlineInst, MemCpyInlineInst, MemSetPatternIntrinsic, AtomicMemSetInst, AtomicMemTransferInst, AtomicMemCpyInst, AtomicMemMoveInst
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: PatternMatch.h - all match() methods now const qualified
OLD_API: template <typename OpTy> bool match(OpTy *V)
NEW_API: template <typename OpTy> bool match(OpTy *V) const
GREP_PATTERNS: PatternMatch.h, match(OpTy, match(ITy, isValue(, isOpType(
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Use destructor removed (inline definition deleted)
OLD_API: ~Use() { ... }
NEW_API: N/A (destructor removed)
GREP_PATTERNS: Use::~Use
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Value class - hasUseList(), materialized_use_empty(), materialized_use_begin(), user_empty(), materialized_user_begin(), hasOneUse(), addUse() methods refactored
OLD_API: bool materialized_use_empty() const, use_iterator materialized_use_begin(), bool user_empty() const, user_iterator materialized_user_begin(), bool hasOneUse() const, void addUse(Use &U)
NEW_API: bool materialized_use_empty() const { return UseList == nullptr; }, use_iterator materialized_use_begin() { return use_iterator(UseList); }, bool user_empty() const { return use_empty(); }, user_iterator materialized_user_begin() { return user_iterator(UseList); }, bool hasOneUse() const { return UseList && hasSingleElement(uses()); }, void addUse(Use &U) { U.addToList(&UseList); }
GREP_PATTERNS: hasUseList, materialized_use_empty, materialized_use_begin, user_empty, materialized_user_begin, hasOneUse, addUse
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ValueMap adds DMAtomT type alias for metadata-based dense map
OLD_API: N/A
NEW_API: using DMAtomT = SmallDenseMap<std::pair<Metadata *, uint64_t>, uint64_t>
GREP_PATTERNS: ValueMap::DMAtomT
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Error.h adds reportFatalInternalError() and reportFatalUsageError() functions
OLD_API: N/A
NEW_API: [[noreturn]] void reportFatalInternalError(Error Err), [[noreturn]] void reportFatalUsageError(Error Err)
GREP_PATTERNS: reportFatalInternalError, reportFatalUsageError
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ErrorHandling.h - fatal_error_handler_t signature changed to include reason parameter
OLD_API: typedef void (*fatal_error_handler_t)(void *user_data, bool gen_crash_diag)
NEW_API: typedef void (*fatal_error_handler_t)(void *user_data, const char *reason, bool gen_crash_diag)
GREP_PATTERNS: fatal_error_handler_t, install_fatal_error_handler, remove_fatal_error_handler, ScopedFatalErrorHandler
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ErrorHandling.h adds reportFatalInternalError() and reportFatalUsageError() overloads
OLD_API: N/A
NEW_API: [[noreturn]] void reportFatalInternalError(const char *reason), [[noreturn]] void reportFatalInternalError(StringRef reason), [[noreturn]] void reportFatalInternalError(const Twine &reason), [[noreturn]] void reportFatalUsageError(const char *reason), [[noreturn]] void reportFatalUsageError(StringRef reason), [[noreturn]] void reportFatalUsageError(const Twine &reason)
GREP_PATTERNS: reportFatalInternalError, reportFatalUsageError
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ErrorHandling.h - llvm_unreachable_internal now marked [[noreturn]] and file parameter removed
OLD_API: void llvm_unreachable_internal(const char *msg = nullptr, const char *file = nullptr, unsigned line = 0)
NEW_API: [[noreturn]] void llvm_unreachable_internal(const char *msg = nullptr, unsigned line = 0)
GREP_PATTERNS: llvm_unreachable_internal, llvm_unreachable
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: FileUtilities.h - DiffFilesWithTolerance signature changed to include AbsTol and RelTol parameters
OLD_API: int DiffFilesWithTolerance(StringRef FileA, StringRef FileB, std::string *Error = nullptr)
NEW_API: int DiffFilesWithTolerance(StringRef FileA, StringRef FileB, double AbsTol, double RelTol, std::string *Error = nullptr)
GREP_PATTERNS: DiffFilesWithTolerance
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: FileUtilities.h - FileRemover and FilePermissionsApplier classes formatting/whitespace changes
OLD_API: class FileRemover, class FilePermissionsApplier
NEW_API: class FileRemover, class FilePermissionsApplier (same functionality, formatting updated)
GREP_PATTERNS: FileRemover, FilePermissionsApplier
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: GenericLoopInfoImpl.h - PreOrderWorklist member removed from loop analysis
OLD_API: SmallVector<LoopT *, 4> PreOrderLoops, PreOrderWorklist
NEW_API: SmallVector<LoopT *, 4> PreOrderLoops
GREP_PATTERNS: PreOrderWorklist
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Program.h - ExecuteNoWait signature changed - BitVector AffinityMask parameter removed
OLD_API: ProcessInfo ExecuteNoWait(..., BitVector *AffinityMask = nullptr, bool DetachProcess = false)
NEW_API: ProcessInfo ExecuteNoWait(..., bool DetachProcess = false)
GREP_PATTERNS: ExecuteNoWait, AffinityMask
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Signals.h - formatting/whitespace changes in function declarations
OLD_API: bool RemoveFileOnSignal(StringRef Filename, std::string* ErrMsg = nullptr)
NEW_API: bool RemoveFileOnSignal(StringRef Filename, std::string *ErrMsg = nullptr)
GREP_PATTERNS: RemoveFileOnSignal, DontRemoveFileOnSignal, PrintStackTraceOnErrorSignal
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: TargetOpcodes.def adds G_FMINIMUMNUM and G_FMAXIMUMNUM target opcodes
OLD_API: N/A
NEW_API: HANDLE_TARGET_OPCODE(G_FMINIMUMNUM), HANDLE_TARGET_OPCODE(G_FMAXIMUMNUM)
GREP_PATTERNS: G_FMINIMUMNUM, G_FMAXIMUMNUM
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine dialect Passes.h adds forward declarations for MemRefDialect
OLD_API: N/A
NEW_API: namespace memref { class MemRefDialect; }
GREP_PATTERNS: MemRefDialect
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine dialect adds createAffineParallelizePass() and createRaiseMemrefToAffine() pass factories
OLD_API: N/A
NEW_API: std::unique_ptr<OperationPass<func::FuncOp>> createAffineParallelizePass(), std::unique_ptr<OperationPass<func::FuncOp>> createRaiseMemrefToAffine()
GREP_PATTERNS: createAffineParallelizePass, createRaiseMemrefToAffine
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine Passes.td adds RaiseMemrefDialect pass definition
OLD_API: N/A
NEW_API: def RaiseMemrefDialect : Pass<"affine-raise-from-memref", "func::FuncOp">
GREP_PATTERNS: RaiseMemrefDialect, affine-raise-from-memref
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM dialect LLVMAttrDefs.td - ModuleFlagProfileSummaryAttr adds is_partial_profile, partial_profile_ratio, and detailed_summary parameters
OLD_API: N/A
NEW_API: OptionalParameter<"std::optional<uint64_t>">:$is_partial_profile, OptionalParameter<"FloatAttr">:$partial_profile_ratio, ArrayRefParameter<"ModuleFlagProfileSummaryDetailedAttr">:$detailed_summary
GREP_PATTERNS: ModuleFlagProfileSummaryAttr, is_partial_profile, partial_profile_ratio, detailed_summary
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM dialect LLVMDialect.td adds getModuleFlagKeyProfileSummaryName() static method
OLD_API: N/A
NEW_API: static StringRef getModuleFlagKeyProfileSummaryName()
GREP_PATTERNS: getModuleFlagKeyProfileSummaryName
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM dialect NVVMOps.td - CvtToF6x2Op renamed to CvtF32x2ToF6x2Op
OLD_API: NVVM::CvtToF6x2Op
NEW_API: NVVM::CvtF32x2ToF6x2Op
GREP_PATTERNS: CvtToF6x2Op, CvtF32x2ToF6x2Op
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM dialect NVVMOps.td adds CVTFP8Type enum and new conversion ops
OLD_API: N/A
NEW_API: def CVTFP8Type : I32EnumAttr, CvtF32x2ToF8x2Op, CvtF16x2ToF8x2Op, CvtBF16x2ToF8x2Op with getIntrinsicID methods
GREP_PATTERNS: CVTFP8Type, CvtF32x2ToF8x2Op, CvtF16x2ToF8x2Op, CvtBF16x2ToF8x2Op
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC dialect OpenACCOps.td adds device-type-specific methods for collapse, tile, vector, and worker operations
OLD_API: N/A
NEW_API: setCollapseForDeviceTypes, setTileForDeviceTypes, addVectorOperand, addEmptyVector, addWorkerNumOperand, addEmptyWorker
GREP_PATTERNS: setCollapseForDeviceTypes, setTileForDeviceTypes, addVectorOperand, addEmptyVector, addWorkerNumOperand, addEmptyWorker
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SparseTensor dialect - max() method now uses llvm::bit_width instead of countl_zero
OLD_API: unsigned max() const { return 64 - llvm::countl_zero(storage); }
NEW_API: unsigned max() const { return llvm::bit_width(storage); }
GREP_PATTERNS: bit_width, countl_zero
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: X86Vector dialect X86Vector.td - documentation updates for BF16/F16 conversion ops
OLD_API: Convert packed BF16 (16-bit) floating-point even-indexed elements
NEW_API: Convert scalar BF16 or F16 (16-bit) floating-point element stored at memory locations broadcast it to packed single-precision (32-bit) floating-point elements
GREP_PATTERNS: X86Vector, BF16, F16, broadcast
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU dialect XeGPUTypes.td - TensorDescType adds dropLayouts() method
OLD_API: N/A
NEW_API: TensorDescType dropLayouts()
GREP_PATTERNS: dropLayouts
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR Builders.h removes unused PrimitiveType forward declaration
OLD_API: class PrimitiveType;
NEW_API: N/A (forward declaration removed)
GREP_PATTERNS: PrimitiveType
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR BuiltinAttributeInterfaces.h adds getAffineMapStridesAndOffset method
OLD_API: N/A
NEW_API: LogicalResult getAffineMapStridesAndOffset(AffineMap map, ArrayRef<int64_t> shape, SmallVectorImpl<int64_t> &strides, int64_t &offset)
GREP_PATTERNS: getAffineMapStridesAndOffset, getStridesAndOffset
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR BuiltinAttributeInterfaces.td adds getStridesAndOffset interface method
OLD_API: N/A
NEW_API: "getStridesAndOffset" method with shape and strides parameters
GREP_PATTERNS: getStridesAndOffset, getAffineMapStridesAndOffset
---

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Transforms DialectConversion.h - MaterializationCallbackFn renamed to SourceMaterializationCallbackFn
OLD_API: using MaterializationCallbackFn = ..., MaterializationCallbackFn wrapMaterialization(...), SmallVector<MaterializationCallbackFn, 2> sourceMaterializations
NEW_API: using SourceMaterializationCallbackFn = ..., SourceMaterializationCallbackFn wrapSourceMaterialization(...), SmallVector<SourceMaterializationCallbackFn, 2> sourceMaterializations
GREP_PATTERNS: MaterializationCallbackFn, SourceMaterializationCallbackFn, wrapMaterialization, wrapSourceMaterialization
---

---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: CMake HandleLLVMOptions.cmake adds -Wno-unnecessary-virtual-specifier flag support
OLD_API: N/A
NEW_API: add_flag_if_supported("-Wno-unnecessary-virtual-specifier" CXX_SUPPORTS_UNNECESSARY_VIRTUAL_FLAG)
GREP_PATTERNS: Wno-unnecessary-virtual-specifier, CXX_SUPPORTS_UNNECESSARY_VIRTUAL_FLAG
---