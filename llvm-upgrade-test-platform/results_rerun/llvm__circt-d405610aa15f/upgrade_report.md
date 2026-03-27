# LLVM Upgrade Report
**Date:** 2026-03-25 16:56 UTC
**Target LLVM:**  (580860e8b734)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/circt | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: llvm/circt

- `include/circt/Tools/circt-verilog-lsp-server/CirctVerilogLspServerMain.h`
- `lib/Conversion/SCFToCalyx/SCFToCalyx.cpp`
- `lib/Tools/circt-verilog-lsp-server/CMakeLists.txt`
- `lib/Tools/circt-verilog-lsp-server/CirctVerilogLspServerMain.cpp`
- `lib/Tools/circt-verilog-lsp-server/LSPServer.cpp`
- `lib/Tools/circt-verilog-lsp-server/LSPServer.h`
- `lib/Tools/circt-verilog-lsp-server/Utils/CMakeLists.txt`
- `lib/Tools/circt-verilog-lsp-server/Utils/LSPUtils.cpp`
- `lib/Tools/circt-verilog-lsp-server/VerilogServerImpl/CMakeLists.txt`
- `lib/Tools/circt-verilog-lsp-server/VerilogServerImpl/VerilogServer.cpp`
- `lib/Tools/circt-verilog-lsp-server/VerilogServerImpl/VerilogServer.h`
- `llvm`
- `tools/circt-verilog-lsp-server/circt-verilog-lsp-server.cpp`

*13 file(s) changed*

## Key Breaking Changes Detected

- **[llvm-adt]** DenseMap iterator construction API refactored to use factory methods
- **[llvm-adt]** DenseMap::end() signature changed to return iterator with bucket range
- **[llvm-adt]** DenseMap::find() refactored to use find_as internally
- **[llvm-adt]** DenseMap constructor parameter renamed from InitialReserve to NumElementsToReserve
- **[llvm-adt]** SmallDenseMap constructor parameter renamed from NumInitBuckets to NumElementsToReserve
- **[llvm-adt]** EnumeratedArray refactored to use std::array internally
- **[llvm-adt]** BitVector::find_prev_unset made const
- **[llvm-adt]** StringMap iterator refactored to use single template class with IsConst parameter
- **[llvm-adt]** StringMap::begin() signature changed for consistency
- **[llvm-adt]** Twine numeric constructors changed to store values directly instead of pointers
- **[llvm-adt]** Twine::utohexstr parameter changed from const reference to value
- **[llvm-support]** MathExtras::CTLog2 renamed to ConstantLog2 with deprecation wrapper
- **[llvm-support]** PointerLikeTypeTraits now uses ConstantLog2 instead of local ConstantLog2 struct
- **[llvm-support]** ReverseIteration::shouldReverseIterate made constexpr
- **[llvm-support]** Debug.h isCurrentDebugType function signature changed
- **[llvm-support]** DebugLog.h macro system completely refactored
- **[llvm-support]** raw_ldbg_ostream constructor signature changed
- **[llvm-support]** raw_ldbg_ostream::computePrefix signature changed to use StringRef
- **[llvm-support]** LSP support moved from mlir/Tools to llvm/Support
- **[llvm-support]** LSP Protocol moved from mlir/Tools to llvm/Support
- **[llvm-support]** LSP Transport moved from mlir/Tools to llvm/Support
- **[llvm-ir]** DataLayout::getTypeAllocSize changed from inline to out-of-line
- **[llvm-ir]** GlobalObject::setSectionPrefix return type changed to bool
- **[llvm-ir]** ProfDataUtils API extended with setExplicitlyUnknownFunctionEntryCount
- **[llvm-ir]** ProfDataUtils function renamed isExplicitlyUnknownBranchWeightsMetadata
- **[llvm-support]** AMDHSAKernelDescriptor KERNEL_CODE_PROPERTY changed
- **[llvm-support]** CFGDiff reverse_if_helper changed to use std::bool_constant
- **[llvm-support]** CommandLine::ExpansionContext constructor signature extended
- **[llvm-support]** Endian.h deprecated endian::write function
- **[llvm-support]** FormatProviders use_char_formatter changed to std::bool_constant
- **[llvm-support]** FormatVariadicDetails trait detection refactored
- **[llvm-support]** HashBuilder IsHashableData changed to std::bool_constant
- **[llvm-support]** YAMLTraits trait detection refactored to use is_detected
- **[mlir-ir]** BuiltinTypes FunctionType methods refactored
- **[mlir-ir]** PatternMatch replaceAllUsesWith made virtual
- **[mlir-ir]** DialectImplementation FieldParser signature changed
- **[mlir-interfaces]** CopyOpInterface removed
- **[mlir-interfaces]** ParallelCombiningOpInterface renamed to InParallelOpInterface
- **[mlir-interfaces]** ValueBoundsOpInterface signature changed for slice operations
- **[mlir-interfaces]** ValueBoundsConstraintSet constructor signature changed
- **[mlir-interfaces]** ValueBoundsConstraintSet::insert signature changed
- **[mlir-conversion]** ArithToAMDGPU conversion extended with supportsScaledExtTrunc parameter
- **[mlir-conversion]** GPUToROCDL pass factory signature changed
- **[mlir-conversion]** XeVMToLLVM conversion signature changed
- **[mlir-dialect-affine]** AffineAnalysisUtils::init signature changed
- **[mlir-dialect-bufferization]** Bufferization.h no longer includes CopyOpInterface
- **[mlir-dialect-irdl]** IRDL CMakeLists.txt documentation generation changed
- **[mlir-dialect-llvmir]** BasicPtxBuilderInterface insertValue return type changed
- **[mlir-dialect-llvmir]** NVVMMemorySpace enum changed to class with comparison operators
- **[mlir-dialect-llvmir]** NVVM ops extended with getIntrinsicIDAndArgs
- **[mlir-dialect-llvmir]** NVVM Tcgen05GroupKind renamed to CTAGroupKind

*Full analysis: see `analysis.md`*