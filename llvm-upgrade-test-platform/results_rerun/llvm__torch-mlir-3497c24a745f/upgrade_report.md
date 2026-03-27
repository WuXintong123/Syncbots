# LLVM Upgrade Report
**Date:** 2026-03-25 19:10 UTC
**Target LLVM:**  (eda3e96b401a)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/torch-mlir | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: llvm/torch-mlir

- `CMakeLists.txt`
- `externals/llvm-project`
- `lib/Dialect/TMTensor/Transforms/Bufferize.cpp`
- `lib/Dialect/Torch/Transforms/InlineGlobalSlots.cpp`
- `lib/RefBackend/RefBackend.cpp`
- `test/CMakeLists.txt`
- `test/Dialect/TMTensor/bufferize.mlir`
- `test/RefBackend/mlprogram-bufferize.mlir`

*8 file(s) changed*

## Key Breaking Changes Detected

- **[llvm]** APFloat and IEEEFloat constructors and methods marked with LLVM_ABI
- **[llvm]** APInt arithmetic and manipulation methods marked with LLVM_ABI
- **[llvm]** APSInt Profile method marked with LLVM_ABI
- **[llvm]** StringRef string search and manipulation methods marked with LLVM_ABI
- **[llvm]** CommandLine parser classes and functions marked with LLVM_ABI
- **[llvm]** BinaryStream reader/writer classes marked with LLVM_ABI
- **[llvm]** FoldingSet base class methods marked with LLVM_ABI
- **[llvm]** Statistic registration and printing functions marked with LLVM_ABI
- **[llvm]** StringExtras utility functions marked with LLVM_ABI
- **[llvm]** StringMap implementation methods marked with LLVM_ABI
- **[llvm]** Twine string conversion methods marked with LLVM_ABI
- **[llvm]** Support module functions marked with LLVM_ABI for compression, CRC, and other utilities
- **[llvm]** DataLayout StructLayout changed from public to private TrailingObjects inheritance
- **[llvm]** Value.def reordered constant value definitions
- **[llvm]** IRBuilder memory intrinsic methods removed TBAATag parameter
- **[llvm]** Intrinsics.td objc intrinsic definitions reordered
- **[mlir]** MLIR dataflow analysis virtual methods changed from return void to return void (no-op)
- **[mlir]** SliceAnalysis getBackwardSlice changed return type from void to LogicalResult
- **[mlir]** LLVMCommon Pattern intrinsic rewrite and getStridedElementPtr signature changes
- **[mlir]** AMX dialect CMakeLists.txt changed from conversion generation to interface generation
- **[mlir]** Bufferization foldToMemrefToTensorPair renamed to foldToBufferToTensorPair
- **[mlir]** Polynomial dialect removed from CMakeLists.txt
- **[mlir]** Func dialect DuplicateFunctionEliminationPass macro name changed
- **[mlir]** NVVM dialect intrinsic generation refactored with IDArgPair and getIntrinsicIDAndArgs
- **[mlir]** LLVMIR LegalizeForExport pass macro name changed
- **[mlir]** LLVMIR OptimizeForNVVM pass moved to LLVM namespace and macro renamed
- **[mlir]** LLVMIR RequestCWrappers pass macro name changed
- **[mlir]** OpenACC dialect async operand formatting changed
- **[mlir]** OpenACC privatizations and firstprivatizations renamed to recipes
- **[mlir]** ROCDL vector type definitions refactored with ROCDL_ConcreteVector class
- **[mlir]** ROCDL stochastic rounding operation descriptions updated
- **[mlir]** SPIRV NonUniformOps documentation updated with result type requirements
- **[mlir]** Utils isZeroIndex renamed to isZeroInteger and isOneInteger added
- **[mlir]** IR Properties.td hash_value call changed to unqualified lookup
- **[mlir]** FunctionInterfaces eraseResult return type changed to ::llvm::LogicalResult
- **[mlir]** PDLL AST Nodes getArguments and getAttributes methods refactored

*Full analysis: see `analysis.md`*