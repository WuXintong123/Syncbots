# LLVM Changelog Analysis
**From:** 3e223e3a202c
**To:** a57e58dbfaae

## Breaking Changes

- **[mlir]** AffineLoopUnroll pass changed from OperationPass<func::FuncOp> to InterfacePass<FunctionOpInterface>
  - Old: `std::unique_ptr<OperationPass<func::FuncOp>> createLoopUnrollPass(...)`
  - New: `std::unique_ptr<InterfacePass<FunctionOpInterface>> createLoopUnrollPass(...)`
  - Grep patterns: createLoopUnrollPass, OperationPass<func::FuncOp>, InterfacePass<FunctionOpInterface>, AffineLoopUnroll
- **[mlir]** Removed buffer-deallocation pass from bufferization transforms
  - Old: `LogicalResult deallocateBuffers(Operation *op)`
  - New: `(removed)`
  - Grep patterns: deallocateBuffers, buffer-deallocation
- **[mlir]** Complex dialect now uses generated enum declarations for ComplexRangeFlags
  - Old: `(inline enum definitions)`
  - New: `#include "mlir/Dialect/Complex/IR/ComplexEnums.h.inc"`
  - Grep patterns: ComplexEnums.h.inc, ComplexRangeFlags, complex::ComplexRangeFlags
- **[mlir]** ComplexToLLVM and ComplexToStandard conversion pattern functions signature changed
  - Old: `void populateComplexToLLVMConversionPatterns(const LLVMTypeConverter &converter, RewritePatternSet &patterns); void populateComplexToStandardConversionPatterns(RewritePatternSet &patterns)`
  - New: `void populateComplexToLLVMConversionPatterns(...); void populateComplexToStandardConversionPatterns(...)`
  - Grep patterns: populateComplexToLLVMConversionPatterns, populateComplexToStandardConversionPatterns, ComplexToLLVM, ComplexToStandard
- **[mlir]** TOSA FullyConnectedOp removed from dialect
  - Old: `tosa::FullyConnectedOp`
  - New: `(removed)`
  - Grep patterns: FullyConnectedOp, tosa::FullyConnectedOp
- **[mlir]** TOSA removed input_zp and weight_zp optional attributes from quantized ops
  - Old: `OptionalAttr<I32Attr>:$input_zp, OptionalAttr<I32Attr>:$weight_zp`
  - New: `(removed)`
  - Grep patterns: input_zp, weight_zp, OptionalAttr
- **[mlir]** TOSA removed populateTosaDecomposeConv2D function
  - Old: `void populateTosaDecomposeConv2D(MLIRContext *ctx, RewritePatternSet &patterns)`
  - New: `(removed)`
  - Grep patterns: populateTosaDecomposeConv2D, TosaDecompose
- **[llvm]** Changed sys/auxv.h header detection from hardcoded to symbol-based check
  - Old: `set(HAVE_SYS_AUXV_H 1); check_include_file(sys/auxv.h HAVE_SYS_AUXV_H)`
  - New: `check_symbol_exists(getauxval sys/auxv.h HAVE_GETAUXVAL)`
  - Grep patterns: HAVE_SYS_AUXV_H, HAVE_GETAUXVAL, getauxval, sys/auxv.h
- **[llvm]** DIBuilder insertDeclare, insertLabel, insertDbgValueIntrinsic signatures changed for BasicBlock insertion
  - Old: `DbgInstPtr insertDeclare(llvm::Value *Storage, DILocalVariable *VarInfo, BasicBlock *InsertBB, Instruction *InsertBefore); DbgInstPtr insertLabel(DILabel *LabelInfo, const DILocation *DL, BasicBlock *InsertBB, Instruction *InsertBefore); DbgInstPtr insertDbgValueIntrinsic(llvm::Value *Val, BasicBlock *InsertBB, ...)`
  - New: `(signature changes with BasicBlock insertion semantics)`
  - Grep patterns: insertDeclare, insertLabel, insertDbgValueIntrinsic, DIBuilder, InsertBB
- **[llvm]** DIBuilder insertDbgVariableRecord signature changed
  - Old: `void insertDbgVariableRecord(DbgVariableRecord *DVR, BasicBlock *InsertBB, bool InsertAtHead = false)`
  - New: `void insertDbgVariableRecord(DbgVariableRecord *DVR, BasicBlock *InsertBB, ...)`
  - Grep patterns: insertDbgVariableRecord, DbgVariableRecord, DIBuilder

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AffineLoopUnroll pass changed from OperationPass<func::FuncOp> to InterfacePass<FunctionOpInterface>
OLD_API: std::unique_ptr<OperationPass<func::FuncOp>> createLoopUnrollPass(...)
NEW_API: std::unique_ptr<InterfacePass<FunctionOpInterface>> createLoopUnrollPass(...)
GREP_PATTERNS: createLoopUnrollPass, OperationPass<func::FuncOp>, InterfacePass<FunctionOpInterface>, AffineLoopUnroll
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: BufferizableOpInterface added cache for mutually exclusive region checks
OLD_API: (no prior API)
NEW_API: bool insideMutuallyExclusiveRegions(Operation *op0, Operation *op1); DenseMap<std::pair<Operation *, Operation *>, bool> mutuallyExclusiveRegionsCache
GREP_PATTERNS: insideMutuallyExclusiveRegions, mutuallyExclusiveRegionsCache, BufferizableOpInterface
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Removed buffer-deallocation pass from bufferization transforms
OLD_API: LogicalResult deallocateBuffers(Operation *op)
NEW_API: (removed)
GREP_PATTERNS: deallocateBuffers, buffer-deallocation
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Complex dialect now uses generated enum declarations for ComplexRangeFlags
OLD_API: (inline enum definitions)
NEW_API: #include "mlir/Dialect/Complex/IR/ComplexEnums.h.inc"
GREP_PATTERNS: ComplexEnums.h.inc, ComplexRangeFlags, complex::ComplexRangeFlags
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ComplexToLLVM and ComplexToStandard conversion pattern functions signature changed
OLD_API: void populateComplexToLLVMConversionPatterns(const LLVMTypeConverter &converter, RewritePatternSet &patterns); void populateComplexToStandardConversionPatterns(RewritePatternSet &patterns)
NEW_API: void populateComplexToLLVMConversionPatterns(...); void populateComplexToStandardConversionPatterns(...)
GREP_PATTERNS: populateComplexToLLVMConversionPatterns, populateComplexToStandardConversionPatterns, ComplexToLLVM, ComplexToStandard
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: New ComplexCommon DivisionConverter header with complex division conversion utilities
OLD_API: (no prior API)
NEW_API: mlir/Conversion/ComplexCommon/DivisionConverter.h with convertDivToLLVMUsingAlgebraic, convertDivToStandardUsingAlgebraic, convertDivToLLVMUsingRangeReduction, convertDivToStandardUsingRangeReduction
GREP_PATTERNS: DivisionConverter.h, convertDivToLLVM, convertDivToStandard, convertDivToRangeReduction
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA FullyConnectedOp removed from dialect
OLD_API: tosa::FullyConnectedOp
NEW_API: (removed)
GREP_PATTERNS: FullyConnectedOp, tosa::FullyConnectedOp, TOSA
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA removed input_zp and weight_zp optional attributes from quantized ops
OLD_API: OptionalAttr<I32Attr>:$input_zp, OptionalAttr<I32Attr>:$weight_zp
NEW_API: (removed)
GREP_PATTERNS: input_zp, weight_zp, OptionalAttr, TOSA
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA removed populateTosaDecomposeConv2D function
OLD_API: void populateTosaDecomposeConv2D(MLIRContext *ctx, RewritePatternSet &patterns)
NEW_API: (removed)
GREP_PATTERNS: populateTosaDecomposeConv2D, TosaDecompose
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Changed sys/auxv.h header detection from hardcoded to symbol-based check
OLD_API: set(HAVE_SYS_AUXV_H 1); check_include_file(sys/auxv.h HAVE_SYS_AUXV_H)
NEW_API: check_symbol_exists(getauxval sys/auxv.h HAVE_GETAUXVAL)
GREP_PATTERNS: HAVE_SYS_AUXV_H, HAVE_GETAUXVAL, getauxval, sys/auxv.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIBuilder insertDeclare, insertLabel, insertDbgValueIntrinsic signatures changed for BasicBlock insertion
OLD_API: DbgInstPtr insertDeclare(llvm::Value *Storage, DILocalVariable *VarInfo, BasicBlock *InsertBB, Instruction *InsertBefore); DbgInstPtr insertLabel(DILabel *LabelInfo, const DILocation *DL, BasicBlock *InsertBB, Instruction *InsertBefore); DbgInstPtr insertDbgValueIntrinsic(llvm::Value *Val, BasicBlock *InsertBB, ...)
NEW_API: (signature changes with BasicBlock insertion semantics)
GREP_PATTERNS: insertDeclare, insertLabel, insertDbgValueIntrinsic, DIBuilder, InsertBB
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIBuilder insertDbgVariableRecord signature changed
OLD_API: void insertDbgVariableRecord(DbgVariableRecord *DVR, BasicBlock *InsertBB, bool InsertAtHead = false)
NEW_API: void insertDbgVariableRecord(DbgVariableRecord *DVR, BasicBlock *InsertBB, ...)
GREP_PATTERNS: insertDbgVariableRecord, DbgVariableRecord, DIBuilder
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Added errno memory location support to ModRef analysis
OLD_API: (no errno support)
NEW_API: static MemoryEffectsBase errnoMemOnly(ModRefInfo MR = ModRefInfo::ModRef); static MemoryEffectsBase otherMemOnly(ModRefInfo MR = ModRefInfo::ModRef); bool onlyAccessesErrnoMem() const
GREP_PATTERNS: errnoMemOnly, otherMemOnly, onlyAccessesErrnoMem, MemoryEffectsBase, ModRef.h
---