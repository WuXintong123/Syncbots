# LLVM Upgrade Report
**Date:** 2026-03-21 19:08 UTC
**Target LLVM:**  (ace1c838ca91)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/circt | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: llvm/circt

- `lib/Conversion/SCFToCalyx/SCFToCalyx.cpp`
- `llvm`

*2 file(s) changed*

## Key Breaking Changes Detected

- **[llvm]** LLVM_ABI_FRIEND macro removed, replaced with LLVM_ABI
- **[llvm]** ArrayRef constructors refactored with SFINAE constraints
- **[llvm]** BitVector init_words implementation changed
- **[llvm]** APFloat friend function declarations changed from LLVM_ABI_FRIEND to LLVM_ABI
- **[llvm]** SlowDynamicAPInt friend functions changed from LLVM_ABI_FRIEND to LLVM_ABI
- **[llvm]** TinyPtrVector operator ArrayRef removed
- **[llvm]** RuntimeLibcalls.def moved to RuntimeLibcalls.td and RuntimeLibcalls.inc
- **[llvm]** RTLIB namespace refactored with LibcallImpl enum
- **[llvm]** TargetLowering libcall API refactored
- **[llvm]** DIBuilder createMemberType signature changed
- **[llvm]** DIBuilder createStructType signature changed
- **[llvm]** DIBuilder createSubprogram signature changed
- **[llvm]** DIBuilder createMethod signature changed
- **[llvm]** DIBasicType storage changed from SizeInBits to metadata
- **[llvm]** DIFixedPointType storage changed from SizeInBits to metadata
- **[llvm]** DIStringType storage changed from SizeInBits to metadata
- **[llvm]** DIDerivedType storage changed from SizeInBits to metadata
- **[llvm]** DICompositeType storage changed from SizeInBits to metadata
- **[llvm]** DILabel signature changed
- **[llvm]** DILocAndCoverageTracking inherits from DbgLocOrigin
- **[llvm]** Instruction::setDebugLoc calls getCopied()
- **[llvm]** Function friend declaration changed from LLVM_ABI_FRIEND to LLVM_ABI
- **[llvm]** IRBuilder CreateVScale removed LLVM_ABI annotation
- **[llvm]** OptBisect shouldRunPass signature changed
- **[llvm]** OptBisect Disabled changed from int to constexpr
- **[llvm]** OptBisect LastBisectNum changed to mutable
- **[llvm]** ConvertUTF functions marked with LLVM_ABI
- **[llvm]** Error friend declaration changed from LLVM_ABI_FRIEND to LLVM_ABI
- **[llvm]** FileSystem friend declaration changed from LLVM_ABI_FRIEND to LLVM_ABI
- **[llvm]** JSON friend declarations changed from LLVM_ABI_FRIEND to LLVM_ABI
- **[llvm]** KnownFPClass methods marked with LLVM_ABI
- **[llvm]** MathExtras functions changed to constexpr
- **[llvm]** MathExtras maxUIntN, minIntN, maxIntN changed to constexpr
- **[llvm]** MathExtras isUIntN, isIntN changed to constexpr
- **[llvm]** Path friend declarations changed from LLVM_ABI_FRIEND to LLVM_ABI
- **[llvm]** ProgramStack functions marked with LLVM_ABI
- **[llvm]** ScopedPrinter FlagEntry IsEnum comparison changed
- **[llvm]** Signals header refactored with stack trace support
- **[llvm]** TextEncoding functions marked with LLVM_ABI
- **[llvm]** Timer friend declaration changed from LLVM_ABI_FRIEND to LLVM_ABI
- **[llvm]** Compiler.h LLVM_ABI macros refactored
- **[mlir]** ControlFlowToLLVM populateAssertToLLVMConversionPattern signature changed
- **[mlir]** Conversion Passes include XeVMToLLVM
- **[mlir]** AMDGPU Passes AmdgpuTransferReadToLoadPass renamed to AmdgpuMaskedloadToLoadPass
- **[mlir]** Affine Utils replaceAllMemRefUsesWith userFilterFn parameter changed
- **[mlir]** Arith ConstantOp build signature changed
- **[mlir]** ArmNeon populateLowerContractionToSMMLAPatternPatterns renamed
- **[mlir]** Bufferization getBufferType return type changed

*Full analysis: see `analysis.md`*