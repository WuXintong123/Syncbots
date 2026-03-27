# LLVM Upgrade Report
**Date:** 2026-03-25 19:38 UTC
**Target LLVM:**  (3a6b818132e3)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| openxla/stablehlo | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: openxla/stablehlo

- `build_tools/llvm_version.txt`
- `stablehlo/tests/interpret/probe.mlir`

*2 file(s) changed*

## Key Breaking Changes Detected

- **[llvm/adt]** BitVector iterator changed from forward to bidirectional
- **[llvm/adt]** BitVector reference type changed from int& to unsigned
- **[llvm/adt]** DenseMap allocateBuckets return type changed
- **[llvm/adt]** PackedVector removed base class inheritance
- **[llvm/adt]** SmallPtrSet iterator now inherits from DebugEpochBase::HandleBase
- **[llvm/adt]** ValueMap iterator refactored to single template class
- **[llvm/ir]** DIBuilder createCompileUnit signature changed to use DISourceLanguageName
- **[llvm/ir]** DICompileUnit SourceLanguage field type changed to DISourceLanguageName
- **[llvm/ir]** DataLayout renamed IsNonIntegral to HasUnstableRepresentation
- **[llvm/ir]** CastInst::isBitOrNoopPointerCastable signature changed
- **[llvm/ir]** IRBuilder CreateLogicalAnd/Or now take MDNode parameter
- **[llvm/ir]** Verifier TBAA methods now take const Instruction* instead of Instruction&
- **[llvm/support]** Align constructor changed to use FromShiftValue tag
- **[llvm/support]** Endian byte_swap and read methods deprecated
- **[llvm/support]** FileSystem make_absolute moved from FileSystem.h to Path.h
- **[llvm/support]** SpecialCaseList Matcher API refactored with RegexMatcher and GlobMatcher
- **[llvm/support]** Mustache template engine refactored to use intrusive list
- **[llvm/support]** Registry static members now use inline initialization
- **[llvm/support]** SMLoc comparison operators changed parameter type
- **[llvm/support]** YAMLTraits methods changed from const char* to StringRef
- **[llvm/support]** InstructionCost changed getMaxValue/getMinValue to static constexpr
- **[llvm/cmake]** LLVM_BUILD_INSTRUMENTED now supports CSIR and CSSPGO modes
- **[mlir/dialect]** TOSA TargetEnv refactored with Level enum
- **[mlir/dialect]** TOSA removed TosaLevelEnum in favor of Level enum
- **[mlir/dialect]** TOSA variable op renamed sym_name parameter
- **[mlir/dialect]** AMDGPU FatRawBufferCastOp validBytes changed from I32 to I64
- **[mlir/dialect]** NVVM ConvertFP6Type and ConvertFP8Type ops refactored
- **[mlir/dialect]** OpenMP refactored transform op base classes
- **[mlir/dialect]** SparseTensor populateSparseReinterpretMap signature changed
- **[mlir/dialect]** XeGPU tile shape callback signature changed
- **[mlir/interface]** RuntimeVerifiableOpInterface changed error message callback signature
- **[mlir/conversion]** Vector contract lowering changed Matmul to LLVMIntr
- **[mlir/conversion]** Vector transpose lowering changed Flat to LLVMIntr
- **[mlir/bufferization]** Bufferization AllocationFn signature changed
- **[mlir/tosa]** TOSA Transforms removed PassesEnums generation
- **[mlir/tosa]** TOSA Transforms removed PassesEnums.h.inc include

*Full analysis: see `analysis.md`*