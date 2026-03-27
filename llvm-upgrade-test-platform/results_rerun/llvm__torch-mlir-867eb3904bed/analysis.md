# LLVM Changelog Analysis
**From:** 1506ba95d7c3
**To:** e56384ff540e

## Breaking Changes

- **[llvm-ir]** Remove const_cast from IntrinsicInst accessor methods
  - Old: `Value *getLHS() const { return const_cast<Value *>(getArgOperand(0)); }`
  - New: `Value *getLHS() const { return getArgOperand(0); }`
  - Grep patterns: getLHS, getRHS, getArgList, getDest, getSrc
- **[llvm-ir]** Update RuntimeLibcalls.def to use LIBCALL_NO_NAME instead of nullptr
  - Old: `HANDLE_LIBCALL(SDIVREM_I8, nullptr)`
  - New: `HANDLE_LIBCALL(SDIVREM_I8, LIBCALL_NO_NAME)`
  - Grep patterns: HANDLE_LIBCALL, LIBCALL_NO_NAME, RuntimeLibcalls.def
- **[llvm-ir]** RuntimeLibcallsInfo constructor signature changed to include FloatABI and EABI parameters
  - Old: `explicit RuntimeLibcallsInfo(const Triple &TT)`
  - New: `explicit RuntimeLibcallsInfo(FloatABI::ABIType FloatABI = FloatABI::Default, ...)`
  - Grep patterns: RuntimeLibcallsInfo, initLibcalls, FloatABI
- **[mlir-affine]** Add composeAffineMin parameter to affine min/max builder functions
  - Old: `AffineApplyOp makeComposedAffineApply(OpBuilder &b, Location loc, AffineMap map, ArrayRef<OpFoldResult> operands)`
  - New: `AffineApplyOp makeComposedAffineApply(OpBuilder &b, Location loc, AffineMap map, ArrayRef<OpFoldResult> operands, bool composeAffineMin = false)`
  - Grep patterns: makeComposedAffineApply, makeComposedAffineMin, makeComposedAffineMax, composeAffineMin
- **[mlir-bufferization]** Replace BaseMemRefType with BufferLikeType in getBufferType return type
  - Old: `FailureOr<BaseMemRefType> getBufferType(Value value, ...)`
  - New: `FailureOr<BufferLikeType> getBufferType(Value value, ...)`
  - Grep patterns: getBufferType, BufferLikeType, BaseMemRefType
- **[mlir-controlflow]** Add branch_weights attribute to cf.cond_br operation
  - Old: `cf.cond_br %cond, ^bb1, ^bb2`
  - New: `cf.cond_br %cond, ^bb1, ^bb2 {branch_weights = array<i32: ...>}`
  - Grep patterns: cond_br, branch_weights, DenseI32ArrayAttr
- **[mlir-emitc]** Replace EmitCTraits.h with EmitCInterfaces.h and interface-based side effect tracking
  - Old: `#include "mlir/Dialect/EmitC/IR/EmitCTraits.h", class CExpression trait`
  - New: `#include "mlir/Dialect/EmitC/IR/EmitCInterfaces.h", hasSideEffects() interface method`
  - Grep patterns: EmitCTraits.h, EmitCInterfaces.h, CExpression, hasSideEffects
- **[mlir-llvm]** Add SymbolTableCollection parameter to LLVM function call utility functions
  - Old: `FailureOr<LLVM::LLVMFuncOp> lookupOrCreatePrintI64Fn(OpBuilder &b, Operation *moduleOp)`
  - New: `FailureOr<LLVM::LLVMFuncOp> lookupOrCreatePrintI64Fn(OpBuilder &b, Operation *moduleOp, SymbolTableCollection *symbolTables = nullptr)`
  - Grep patterns: lookupOrCreatePrintI64Fn, lookupOrCreatePrintU64Fn, lookupOrCreatePrintF32Fn, lookupOrCreatePrintF64Fn, lookupOrCreateMallocFn, lookupOrCreateFreeFn, SymbolTableCollection
- **[mlir-vector]** Deprecate getRes() in favor of getResult() in vector ops
  - Old: `::mlir::Value getRes()`
  - New: `[[deprecated("Use getResult instead!")]] ::mlir::Value getRes()`
  - Grep patterns: getRes, getResult, vector ops
- **[mlir-core]** Replace std::nullopt with {} in ArrayRef/TypeRange/ValueRange/RegionRange default arguments
  - Old: `BlockRange(ArrayRef<Block *> blocks = std::nullopt)`
  - New: `BlockRange(ArrayRef<Block *> blocks = {})`
  - Grep patterns: std::nullopt, BlockRange, TypeRange, ValueRange, RegionRange, ArrayRef
- **[mlir-core]** Update PatternMatch.h mergeBlocks signature to include ValueRange parameter
  - Old: `void mergeBlocks(Block *source, Block *dest, ValueRange argValues)`
  - New: `void mergeBlocks(Block *source, Block *dest, ValueRange argValues = {})`
  - Grep patterns: mergeBlocks, ValueRange
- **[mlir-transforms]** Change replaceUsesOfBlockArgument to accept ValueRange instead of single Value
  - Old: `void replaceUsesOfBlockArgument(BlockArgument from, Value to)`
  - New: `void replaceUsesOfBlockArgument(BlockArgument from, ValueRange to)`
  - Grep patterns: replaceUsesOfBlockArgument, BlockArgument, ValueRange
- **[mlir-conversion]** Add SymbolTableCollection parameter to assert-to-LLVM conversion pattern
  - Old: `void populateAssertToLLVMConversionPattern(const LLVMTypeConverter &converter, bool abortOnFailure = true)`
  - New: `void populateAssertToLLVMConversionPattern(bool abortOnFailure = true, SymbolTableCollection *symbolTables = nullptr)`
  - Grep patterns: populateAssertToLLVMConversionPattern, SymbolTableCollection
- **[mlir-amdgpu]** Add PatternBenefit parameter to AMDGPU pattern population functions
  - Old: `void populateAmdgpuResolveStridedMetadataPatterns(RewritePatternSet &patterns)`
  - New: `void populateAmdgpuResolveStridedMetadataPatterns(RewritePatternSet &patterns, PatternBenefit benefit = 1)`
  - Grep patterns: populateAmdgpuResolveStridedMetadataPatterns, populateAmdgpuTransferReadToLoadPatterns, PatternBenefit
- **[mlir-valuebounds]** Add strongCompare and strongComparePos methods to ValueBoundsOpInterface
  - Old: `Variable(AffineMap map, ArrayRef<Value> mapOperands)`
  - New: `AffineMap getMap() const, static llvm::FailureOr<bool> strongCompare(...), llvm::FailureOr<bool> strongComparePos(...)`
  - Grep patterns: ValueBoundsOpInterface, strongCompare, strongComparePos, getMap
- **[cmake]** Add BINARY_DIR parameter to add_lit_testsuites CMake macro
  - Old: `add_lit_testsuites(project directory)`
  - New: `add_lit_testsuites(project directory BINARY_DIR ...)`
  - Grep patterns: add_lit_testsuites, BINARY_DIR

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Remove const_cast from IntrinsicInst accessor methods
OLD_API: Value *getLHS() const { return const_cast<Value *>(getArgOperand(0)); }
NEW_API: Value *getLHS() const { return getArgOperand(0); }
GREP_PATTERNS: getLHS, getRHS, getArgList, getDest, getSrc
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Update RuntimeLibcalls.def to use LIBCALL_NO_NAME instead of nullptr
OLD_API: HANDLE_LIBCALL(SDIVREM_I8, nullptr)
NEW_API: HANDLE_LIBCALL(SDIVREM_I8, LIBCALL_NO_NAME)
GREP_PATTERNS: HANDLE_LIBCALL, LIBCALL_NO_NAME, RuntimeLibcalls.def
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: RuntimeLibcallsInfo constructor signature changed to include FloatABI and EABI parameters
OLD_API: explicit RuntimeLibcallsInfo(const Triple &TT)
NEW_API: explicit RuntimeLibcallsInfo(FloatABI::ABIType FloatABI = FloatABI::Default, ...)
GREP_PATTERNS: RuntimeLibcallsInfo, initLibcalls, FloatABI, EABI
---

---
CATEGORY: breaking
COMPONENT: llvm-ir
SUMMARY: Add new enums to CodeGen.h for exception handling, float ABI, and Windows EH unwinding
OLD_API: (no prior enums)
NEW_API: enum class ExceptionHandling, namespace FloatABI, enum class EABI, enum class WinX64EHUnwindV2Mode
GREP_PATTERNS: ExceptionHandling, FloatABI, EABI, WinX64EHUnwindV2Mode
---

---
CATEGORY: breaking
COMPONENT: mlir-affine
SUMMARY: Add composeAffineMin parameter to affine min/max builder functions
OLD_API: AffineApplyOp makeComposedAffineApply(OpBuilder &b, Location loc, AffineMap map, ArrayRef<OpFoldResult> operands)
NEW_API: AffineApplyOp makeComposedAffineApply(OpBuilder &b, Location loc, AffineMap map, ArrayRef<OpFoldResult> operands, bool composeAffineMin = false)
GREP_PATTERNS: makeComposedAffineApply, makeComposedAffineMin, makeComposedAffineMax, composeAffineMin
---

---
CATEGORY: breaking
COMPONENT: mlir-affine
SUMMARY: Add new affine simplification and lowering functions to Transforms.h
OLD_API: (no prior functions)
NEW_API: bool simplifyAffineMinOp, bool simplifyAffineMaxOp, LogicalResult simplifyAffineMinMaxOps, LogicalResult lowerAffineDelinearizeIndexOp, LogicalResult lowerAffineLinearizeIndexOp
GREP_PATTERNS: simplifyAffineMinOp, simplifyAffineMaxOp, simplifyAffineMinMaxOps, lowerAffineDelinearizeIndexOp, lowerAffineLinearizeIndexOp
---

---
CATEGORY: breaking
COMPONENT: mlir-bufferization
SUMMARY: Replace BaseMemRefType with BufferLikeType in getBufferType return type
OLD_API: FailureOr<BaseMemRefType> getBufferType(Value value, ...)
NEW_API: FailureOr<BufferLikeType> getBufferType(Value value, ...)
GREP_PATTERNS: getBufferType, BufferLikeType, BaseMemRefType
---

---
CATEGORY: breaking
COMPONENT: mlir-bufferization
SUMMARY: Add new BufferizationTypeInterfaces.h header with BufferLikeType and related types
OLD_API: (no prior header)
NEW_API: mlir/Dialect/Bufferization/IR/BufferizationTypeInterfaces.h with BufferLikeType, BufferizationState, BufferizationOptions
GREP_PATTERNS: BufferizationTypeInterfaces.h, BufferLikeType
---

---
CATEGORY: breaking
COMPONENT: mlir-controlflow
SUMMARY: Add branch_weights attribute to cf.cond_br operation
OLD_API: cf.cond_br %cond, ^bb1, ^bb2
NEW_API: cf.cond_br %cond, ^bb1, ^bb2 {branch_weights = array<i32: ...>}
GREP_PATTERNS: cond_br, branch_weights, DenseI32ArrayAttr
---

---
CATEGORY: breaking
COMPONENT: mlir-emitc
SUMMARY: Replace EmitCTraits.h with EmitCInterfaces.h and interface-based side effect tracking
OLD_API: #include "mlir/Dialect/EmitC/IR/EmitCTraits.h", class CExpression trait
NEW_API: #include "mlir/Dialect/EmitC/IR/EmitCInterfaces.h", hasSideEffects() interface method
GREP_PATTERNS: EmitCTraits.h, EmitCInterfaces.h, CExpression, hasSideEffects
---

---
CATEGORY: breaking
COMPONENT: mlir-llvm
SUMMARY: Add SymbolTableCollection parameter to LLVM function call utility functions
OLD_API: FailureOr<LLVM::LLVMFuncOp> lookupOrCreatePrintI64Fn(OpBuilder &b, Operation *moduleOp)
NEW_API: FailureOr<LLVM::LLVMFuncOp> lookupOrCreatePrintI64Fn(OpBuilder &b, Operation *moduleOp, SymbolTableCollection *symbolTables = nullptr)
GREP_PATTERNS: lookupOrCreatePrintI64Fn, lookupOrCreatePrintU64Fn, lookupOrCreatePrintF32Fn, lookupOrCreatePrintF64Fn, lookupOrCreateMallocFn, lookupOrCreateFreeFn, SymbolTableCollection
---

---
CATEGORY: breaking
COMPONENT: mlir-linalg
SUMMARY: Add PadTilingInterfaceOptions and padding-related utilities to Linalg transforms
OLD_API: (no prior padding options)
NEW_API: struct PadTilingInterfaceOptions, computePaddedShape, computeIndexingMapOpInterfacePaddedShape, rewriteAsPaddedOp
GREP_PATTERNS: PadTilingInterfaceOptions, computePaddedShape, rewriteAsPaddedOp, paddingValues, paddingSizes
---

---
CATEGORY: breaking
COMPONENT: mlir-mesh
SUMMARY: Add TraversalOrder enum to mesh transforms
OLD_API: (no prior enum)
NEW_API: enum class TraversalOrder { Forward, Backward, ForwardBackward, BackwardForward }
GREP_PATTERNS: TraversalOrder, Forward, Backward, ForwardBackward, BackwardForward
---

---
CATEGORY: breaking
COMPONENT: mlir-ptr
SUMMARY: Add PtrLikeTypeInterface and metadata support to Ptr dialect
OLD_API: (no prior interface)
NEW_API: PtrLikeTypeInterface with clonePtrWith, hasPtrMetadata methods, ptr_metadata type
GREP_PATTERNS: PtrLikeTypeInterface, clonePtrWith, hasPtrMetadata, ptr_metadata
---

---
CATEGORY: breaking
COMPONENT: mlir-vector
SUMMARY: Deprecate getRes() in favor of getResult() in vector ops
OLD_API: ::mlir::Value getRes()
NEW_API: [[deprecated("Use getResult instead!")]] ::mlir::Value getRes()
GREP_PATTERNS: getRes, getResult, vector ops
---

---
CATEGORY: breaking
COMPONENT: mlir-core
SUMMARY: Replace std::nullopt with {} in ArrayRef/TypeRange/ValueRange/RegionRange default arguments
OLD_API: BlockRange(ArrayRef<Block *> blocks = std::nullopt)
NEW_API: BlockRange(ArrayRef<Block *> blocks = {})
GREP_PATTERNS: std::nullopt, BlockRange, TypeRange, ValueRange, RegionRange, ArrayRef
---

---
CATEGORY: breaking
COMPONENT: mlir-core
SUMMARY: Update PatternMatch.h mergeBlocks signature to include ValueRange parameter
OLD_API: void mergeBlocks(Block *source, Block *dest, ValueRange argValues)
NEW_API: void mergeBlocks(Block *source, Block *dest, ValueRange argValues = {})
GREP_PATTERNS: mergeBlocks, ValueRange
---

---
CATEGORY: breaking
COMPONENT: mlir-transforms
SUMMARY: Change replaceUsesOfBlockArgument to accept ValueRange instead of single Value
OLD_API: void replaceUsesOfBlockArgument(BlockArgument from, Value to)
NEW_API: void replaceUsesOfBlockArgument(BlockArgument from, ValueRange to)
GREP_PATTERNS: replaceUsesOfBlockArgument, BlockArgument, ValueRange
---

---
CATEGORY: breaking
COMPONENT: mlir-conversion
SUMMARY: Add SymbolTableCollection parameter to assert-to-LLVM conversion pattern
OLD_API: void populateAssertToLLVMConversionPattern(const LLVMTypeConverter &converter, bool abortOnFailure = true)
NEW_API: void populateAssertToLLVMConversionPattern(bool abortOnFailure = true, SymbolTableCollection *symbolTables = nullptr)
GREP_PATTERNS: populateAssertToLLVMConversionPattern, SymbolTableCollection
---

---
CATEGORY: breaking
COMPONENT: mlir-amdgpu
SUMMARY: Add PatternBenefit parameter to AMDGPU pattern population functions
OLD_API: void populateAmdgpuResolveStridedMetadataPatterns(RewritePatternSet &patterns)
NEW_API: void populateAmdgpuResolveStridedMetadataPatterns(RewritePatternSet &patterns, PatternBenefit benefit = 1)
GREP_PATTERNS: populateAmdgpuResolveStridedMetadataPatterns, populateAmdgpuTransferReadToLoadPatterns, PatternBenefit
---

---
CATEGORY: breaking
COMPONENT: mlir-arith
SUMMARY: Add new pattern population function for F4E2M1 expansion
OLD_API: (no prior function)
NEW_API: void populateExpandF4E2M1Patterns(RewritePatternSet &patterns)
GREP_PATTERNS: populateExpandF4E2M1Patterns, F4E2M1
---

---
CATEGORY: breaking
COMPONENT: mlir-dataflow
SUMMARY: Add new DataFlow/Utils.h header with loadBaselineAnalyses utility
OLD_API: (no prior header)
NEW_API: mlir/Analysis/DataFlow/Utils.h with loadBaselineAnalyses function
GREP_PATTERNS: DataFlow/Utils.h, loadBaselineAnalyses
---

---
CATEGORY: breaking
COMPONENT: mlir-interfaces
SUMMARY: Add branch weight verification to ControlFlowInterfaces
OLD_API: (no prior verification)
NEW_API: LogicalResult verifyBranchWeights(Operation *op), LogicalResult verifyRegionBranchWeights(Operation *op)
GREP_PATTERNS: verifyBranchWeights, verifyRegionBranchWeights, ControlFlowInterfaces
---

---
CATEGORY: breaking
COMPONENT: mlir-valuebounds
SUMMARY: Add strongCompare and strongComparePos methods to ValueBoundsOpInterface
OLD_API: Variable(AffineMap map, ArrayRef<Value> mapOperands)
NEW_API: AffineMap getMap() const, static llvm::FailureOr<bool> strongCompare(...), llvm::FailureOr<bool> strongComparePos(...)
GREP_PATTERNS: ValueBoundsOpInterface, strongCompare, strongComparePos, getMap
---

---
CATEGORY: breaking
COMPONENT: cmake
SUMMARY: Add BINARY_DIR parameter to add_lit_testsuites CMake macro
OLD_API: add_lit_testsuites(project directory)
NEW_API: add_lit_testsuites(project directory BINARY_DIR ...)
GREP_PATTERNS: add_lit_testsuites, BINARY_DIR
---

---
CATEGORY: breaking
COMPONENT: cmake
SUMMARY: Add HAVE_SYS_IOCTL_H configuration check to config-ix.cmake
OLD_API: (no prior check)
NEW_API: set(HAVE_SYS_IOCTL_H 1) or check_include_file(sys/ioctl.h HAVE_SYS_IOCTL_H)
GREP_PATTERNS: HAVE_SYS_IOCTL_H, sys/ioctl.h
---