# LLVM Upgrade Report
**Date:** 2026-03-26 04:55 UTC
**Target LLVM:**  (813f7c3820d0)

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

- **[llvm]** APInt constructor default parameter changed from true to false for implicitTrunc
- **[llvm]** ArrayRef constructors now use LLVM_LIFETIME_BOUND attribute
- **[llvm]** StringRef methods now use data() and size() instead of direct member access
- **[llvm]** DIBuilder createClassType signature changed with new parameters
- **[llvm]** DataLayout getNonIntegralAddressSpaces return type changed
- **[llvm]** DIBasicType and DICompositeType signatures changed with NumExtraInhabitants
- **[llvm]** StructuralHash return type changed from IRHash to stable_hash
- **[llvm]** Type::isScalableTy signature changed to require SmallPtrSet parameter
- **[llvm]** StructType setBody changed to setBodyOrError with error handling
- **[llvm]** Intrinsics.td LLVMAnyPointerType changed from iPTRAny to pAny
- **[llvm]** ModuleSummaryIndexYAML FunctionSummaryYaml renamed to GlobalValueSummaryYaml
- **[llvm]** ExtensibleRTTI RTTIExtends now supports multiple parent classes
- **[mlir]** AMX operations changed from getVectorType to getTileType
- **[mlir]** populateAMXLegalizeForLLVMExportPatterns signature changed
- **[mlir]** AffineOps delinearize_index and linearize_index builders changed
- **[mlir]** AffineLoopUtils permuteLoops parameter changed from MutableArrayRef to ArrayRef
- **[mlir]** ArithTransforms populateArithIntNarrowingPatterns renamed
- **[mlir]** BufferizableOpInterface AliasList template parameter removed
- **[mlir]** DLTI DataLayoutEntryInterface parameter type changed
- **[mlir]** DecomposeCallGraphTypes ValueDecomposer class removed
- **[mlir]** GeneralizePadOpPattern constructor signature changed
- **[mlir]** MeshOps sharded_dims_sizes renamed to sharded_dims_offsets
- **[mlir]** OpenACCOps firstprivateOperands parameter name corrected
- **[mlir]** SCFUtils loopUnrollByFactor return type changed
- **[mlir]** SparseIterationTypeConverter now extends TypeConverter directly
- **[mlir]** Dominance properlyDominates and postDominates signatures changed
- **[mlir]** PatternMatch ForwardingListener constructor changed
- **[mlir]** DataLayoutInterfaces DeviceIDTargetDeviceSpecPair renamed
- **[mlir]** IndentedOstream string slicing changed from slice to substr
- **[mlir]** DialectConversion materializeTargetConversion return type changed
- **[mlir]** OneToNTypeConversion class removed and merged into TypeConverter
- **[mlir]** Passes CSE pass macro renamed
- **[cmake]** HandleOutOfTreeLLVM.cmake file removed
- **[cmake]** CMAKE_MODULE_LINKER_FLAGS Apple dynamic_lookup changed
- **[mlir]** AMDGPU raw_buffer_atomic_fadd now supports BF16

*Full analysis: see `analysis.md`*