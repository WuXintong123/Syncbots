# LLVM Upgrade Report
**Date:** 2026-03-21 17:19 UTC
**Target LLVM:**  (e2402615a5a7)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/torch-mlir | build_fail | FAIL | N/A | 0 |

**Overall: 0/1 repos upgraded successfully.**

## Modified Files: llvm/torch-mlir

- `CMakeLists.txt`
- `externals/llvm-project`
- `include/torch-mlir/Conversion/TorchToTosa/TosaLegalizeUtils.h`
- `lib/Conversion/TorchToLinalg/Uncategorized.cpp`
- `lib/Conversion/TorchToTosa/TorchToTosa.cpp`
- `lib/Conversion/TorchToTosa/TosaLegalizeCommon.cpp`
- `lib/Conversion/TorchToTosa/TosaLegalizeUtils.cpp`
- `lib/Dialect/TMTensor/Transforms/Bufferize.cpp`
- `lib/Dialect/Torch/Utils/Utils.cpp`
- `test/CMakeLists.txt`

*10 file(s) changed*

## Key Breaking Changes Detected

- **[llvm]** APFloat PPC double-double conversion methods renamed with Legacy suffix
- **[llvm]** APFloat PPC double-double initialization methods renamed with Legacy suffix
- **[llvm]** SmallPtrSet internal storage refactored from SmallArray to IsSmall flag
- **[llvm]** SmallPtrSet swap/copy/move methods now require SmallStorage parameters
- **[llvm]** IRBuilder FMFSource parameter type changed from Instruction* to FMFSource class
- **[llvm]** IRBuilder masked load/store operations now require MaybeAlign parameter
- **[llvm]** IRBuilder FP cast methods now support FMFSource parameter
- **[llvm]** IRBuilder CreateFCmpFMF now requires FMFSource parameter
- **[llvm]** CmpInst predicate methods moved to CmpPredicate class
- **[llvm]** PatternMatch m_Cmp/m_ICmp/m_FCmp now use CmpPredicate instead of raw predicates
- **[llvm]** PatternMatch m_SpecificMask now uses Val instead of MaskRef
- **[llvm]** PatternMatch signum pattern refactored to use m_Deferred and m_c_Or
- **[llvm]** DIBuilder createObjectPointerType now requires Implicit parameter
- **[llvm]** ConstantRangeList getBitWidth now returns actual range bitwidth instead of hardcoded 64
- **[llvm]** LLVMContext emitError with LocCookie parameter removed
- **[llvm]** Intrinsics lookupLLVMIntrinsicByName function removed
- **[llvm]** Value stripAndAccumulateConstantOffsets now accepts ExternalAnalysis callback
- **[llvm]** ICmpInst isCommutative now static method taking Predicate parameter
- **[llvm]** FCmpInst isCommutative now static method taking Predicate parameter
- **[llvm]** DebugLoc methods isAnchor, isEntry, isLoop now const
- **[llvm]** ModuleSummaryIndex BitcodeSummaryVersion incremented to 12
- **[llvm]** DepthFirstIterator iterator_category now uses type_traits
- **[llvm]** IntervalMap Capacity changed from enum to static constexpr
- **[llvm]** PointerUnion is/get methods now template-less
- **[llvm]** PostOrderIterator iterator_category now uses type_traits
- **[llvm]** function_ref now marked with LLVM_GSL_POINTER attribute
- **[llvm]** RuntimeLibcalls corrects F128 minimum/maximum function names
- **[llvm]** Debug.h DEBUG_WITH_TYPE and LLVM_DEBUG now use variadic macros
- **[llvm]** Error.h ErrorAsOutParameter constructor now initializes Err member
- **[llvm]** FileSystem.h removes sys/stat.h include
- **[llvm]** MathExtras.h corrects Euler's number constant precision
- **[llvm]** Path.h functions now marked with LLVM_LIFETIME_BOUND
- **[llvm]** TimeProfiler TimeTraceScope constructors now use member initializers
- **[llvm]** Timer.h refactors TimerGroup API with acquireTimerGlobals
- **[llvm]** TypeName.h refactors getTypeName with detail namespace
- **[mlir]** DataFlow SparseAnalysis getAnchor now uses cast instead of get
- **[mlir]** DataFlowFramework refactors analysisStates storage structure
- **[mlir]** GPUCommonPass now includes GPU utils header and typeCheckKernelArgs parameter
- **[mlir]** LLVMCommon Pattern refactored for OneToN conversion support
- **[mlir]** LLVMCommon TypeConverter getMemRefDescriptorFields now public
- **[mlir]** SCFToEmitC populateSCFToEmitCConversionPatterns now requires additional parameter
- **[mlir]** AffineVectorLoadOp and AffineVectorStoreOp now use AnyVectorOfNonZeroRank
- **[mlir]** Affine Utils delinearizeIndex now requires hasOuterBound parameter
- **[mlir]** Arith CmpIPredicate and CmpFPredicate getPredicateByName removed

*Full analysis: see `analysis.md`*