# LLVM Upgrade Report
**Date:** 2026-03-21 14:46 UTC
**Target LLVM:**  (72144d119a72)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/torch-mlir | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: llvm/torch-mlir

- `CMakeLists.txt`
- `externals/llvm-project`
- `lib/Conversion/TorchToTosa/TosaLegalizeCommon.cpp`
- `lib/Conversion/TorchToTosa/TosaLegalizeUtils.cpp`
- `lib/Dialect/Torch/IR/TorchOps.cpp`
- `test/CMakeLists.txt`
- `test/Conversion/TorchToTosa/basic.mlir`
- `test/Conversion/TorchToTosa/torch-backend-to-tosa-backend-pipeline.mlir`
- `test/Dialect/Torch/invalid.mlir`

*9 file(s) changed*

## Key Breaking Changes Detected

- **[llvm-adt]** AddressRangesBase operator== signature simplified
- **[llvm-adt]** AddressRangesBase uses ADL for upper_bound
- **[llvm-adt]** AddressRange conversion operator made explicit
- **[llvm-adt]** DenseSet adds from_range_t constructor and insert_range method
- **[llvm-adt]** EquivalenceClasses refactored to use DenseMap instead of std::set
- **[llvm-adt]** EquivalenceClasses iterator type changed from map iterator to SmallVector iterator
- **[llvm-adt]** EquivalenceClasses member_begin signature changed
- **[llvm-adt]** EquivalenceClasses insert returns const ECValue reference instead of iterator
- **[llvm-adt]** EquivalenceClasses findLeader signature changed
- **[llvm-adt]** EquivalenceClasses unionSets uses ECValue references
- **[llvm-adt]** STLExtras uses ADL for range iteration
- **[llvm-adt]** STLExtras concat_iterator uses ADL
- **[llvm-adt]** SetVector adds from_range_t constructor and insert_range method
- **[llvm-adt]** SmallPtrSet adds from_range_t constructor and insert_range method
- **[llvm-adt]** SmallSet replaces iterator_range constructor with from_range_t
- **[llvm-adt]** StringSet replaces template constructor with from_range_t
- **[llvm-adt]** ilist_node isSentinel made conditional on is_sentinel_tracking_explicit
- **[llvm-ir]** Constants changes element accessor index type from unsigned to uint64_t
- **[llvm-ir]** Constants getNumElements returns uint64_t instead of unsigned
- **[llvm-ir]** DiagnosticInfo uses decltype(auto) for remark accessors
- **[llvm-ir]** FMF FastMathFlags constructor initializes Flags member
- **[llvm-ir]** FMF uses AllFlagsMask constant instead of ~0U
- **[llvm-ir]** Instructions renames defaultDestUndefined to defaultDestUnreachable
- **[llvm-ir]** IntrinsicsAMDGPU refactors AMDGPURawPtrBufferLoadLDS
- **[llvm-ir]** IntrinsicsNVVM NVVM_LDMATRIX_SUPPORTED adds trans parameter
- **[llvm-ir]** ModuleSummaryIndex refactors CfiFunctionIndex to use DenseMap
- **[llvm-ir]** ModuleSummaryIndex CfiFunctionIndex uses hash_value for ValueInfo
- **[llvm-ir]** PatternMatch refactors m_ImmConstant matchers
- **[llvm-support]** Compiler.h refactors LLVM_DUMP_METHOD macro
- **[llvm-support]** LockFileManager refactored to inherit from AdvisoryLock
- **[llvm-support]** LockFileManager uses variant for lock state
- **[llvm-support]** LockFileManager readLockFile returns optional OwnedByAnother
- **[mlir-conversion]** LLVMCommon Pattern refactors SplitMatchAndRewrite
- **[mlir-affine]** Affine Utils normalizeMemRef takes AllocLikeOp by value
- **[mlir-bufferization]** BufferizableOpInterface removes enforceAliasingInvariants field
- **[mlir-bufferization]** OneShotAnalysis refactors EquivalenceClassRangeType
- **[mlir-llvmir]** LLVMIR LLVMOps adds dereferenceable attribute to load/store

*Full analysis: see `analysis.md`*