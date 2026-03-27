# LLVM Upgrade Report
**Date:** 2026-03-26 04:54 UTC
**Target LLVM:**  (72144d119a72)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/torch-mlir | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: llvm/torch-mlir

- `CMakeLists.txt`
- `externals/llvm-project`
- `lib/Conversion/TorchOnnxToTorch/DefaultDomainAtoF.cpp`
- `lib/Conversion/TorchToStablehlo/Basic.cpp`
- `lib/Conversion/TorchToTosa/TorchToTosa.cpp`
- `lib/Conversion/Utils/Utils.cpp`
- `lib/Dialect/Torch/IR/TorchOps.cpp`
- `lib/Dialect/TorchConversion/Transforms/UnpackQuantTensor.cpp`
- `test/CMakeLists.txt`

*9 file(s) changed*

## Key Breaking Changes Detected

- **[llvm-adt]** AddressRangesBase operator== signature simplified
- **[llvm-adt]** AddressRangesBase uses ADL for upper_bound
- **[llvm-adt]** AddressRange conversion operator made explicit
- **[llvm-adt]** DenseSet adds from_range_t constructor and insert_range method
- **[llvm-adt]** EquivalenceClasses refactored to use DenseMap instead of std::set
- **[llvm-adt]** EquivalenceClasses iterator type changed from map iterator to SmallVector iterator
- **[llvm-adt]** EquivalenceClasses member_begin signature changed
- **[llvm-adt]** EquivalenceClasses insert() return type changed
- **[llvm-adt]** EquivalenceClasses findLeader() signature changed
- **[llvm-adt]** STLExtras uses ADL for range iteration
- **[llvm-adt]** SetVector adds from_range_t constructor and insert_range method
- **[llvm-adt]** SmallPtrSet adds from_range_t constructor and insert_range method
- **[llvm-adt]** SmallSet replaces iterator_range constructor with from_range_t
- **[llvm-adt]** StringSet replaces generic constructor with from_range_t
- **[llvm-adt]** ilist_node isSentinel() method now conditionally enabled
- **[llvm-ir]** Constants element accessor methods change parameter type from unsigned to uint64_t
- **[llvm-ir]** Constants getNumElements() return type changed to uint64_t
- **[llvm-ir]** DiagnosticInfo remark methods return decltype(auto)
- **[llvm-ir]** FMF FastMathFlags constructor initializes Flags member
- **[llvm-ir]** FMF all() and set() methods use AllFlagsMask
- **[llvm-ir]** Instructions defaultDestUndefined() renamed to defaultDestUnreachable()
- **[llvm-ir]** IntrinsicsAMDGPU refactors AMDGPURawPtrBufferLoadLDS
- **[llvm-ir]** IntrinsicsNVVM NVVM_LDMATRIX_SUPPORTED adds trans parameter
- **[llvm-ir]** ModuleSummaryIndex CfiFunctionIndex refactored
- **[llvm-ir]** ModuleSummaryIndex CfiFunctionIndex getHashValue uses hash_value
- **[llvm-ir]** PatternMatch refactors m_ImmConstant matchers
- **[llvm-support]** Compiler.h LLVM_DUMP_METHOD macro reformatted
- **[llvm-support]** LockFileManager refactored to inherit from AdvisoryLock
- **[llvm-support]** LockFileManager readLockFile() return type changed
- **[llvm-support]** LockFileManager removes getState() and operator LockFileState()
- **[llvm-support]** LockFileManager removes waitForUnlock() method
- **[mlir-conversion]** LLVMCommon Pattern removes SplitMatchAndRewrite typedef
- **[mlir-affine]** AffineUtils normalizeMemRef() parameter changed from pointer to value
- **[mlir-bufferization]** BufferizableOpInterface removes enforceAliasingInvariants field
- **[mlir-bufferization]** OneShotAnalysis removes ValueComparator struct
- **[mlir-bufferization]** OneShotAnalysis EquivalenceClassRangeType simplified

*Full analysis: see `analysis.md`*