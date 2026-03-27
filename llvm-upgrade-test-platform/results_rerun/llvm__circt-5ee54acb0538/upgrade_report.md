# LLVM Upgrade Report
**Date:** 2026-03-26 05:52 UTC
**Target LLVM:**  (d9190f814166)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/circt | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: llvm/circt

- `include/circt/Dialect/HW/HWOps.h`
- `include/circt/Dialect/SSP/Utilities.h`
- `include/circt/Dialect/SV/SVExpressions.td`
- `include/circt/Support/BuilderUtils.h`
- `lib/Conversion/AffineToLoopSchedule/AffineToLoopSchedule.cpp`
- `lib/Conversion/CalyxToHW/CalyxToHW.cpp`
- `lib/Conversion/DCToHW/DCToHW.cpp`
- `lib/Conversion/ExportVerilog/ExportVerilog.cpp`
- `lib/Conversion/ExportVerilog/HWLowerInstanceChoices.cpp`
- `lib/Conversion/ExportVerilog/LegalizeAnonEnums.cpp`
- `lib/Conversion/ExportVerilog/PrepareForEmission.cpp`
- `lib/Conversion/FIRRTLToHW/LowerToHW.cpp`
- `lib/Conversion/HandshakeToHW/HandshakeToHW.cpp`
- `lib/Conversion/SeqToSV/SeqToSV.cpp`
- `lib/Conversion/SimToSV/SimToSV.cpp`
- `lib/Dialect/Arc/Transforms/AllocateState.cpp`
- `lib/Dialect/Arc/Transforms/InferMemories.cpp`
- `lib/Dialect/Arc/Transforms/LowerState.cpp`
- `lib/Dialect/Arc/Transforms/LowerVectorizations.cpp`
- `lib/Dialect/Arc/Transforms/MakeTables.cpp`
- `lib/Dialect/Arc/Transforms/SplitLoops.cpp`
- `lib/Dialect/Arc/Transforms/StripSV.cpp`
- `lib/Dialect/Comb/CombOps.cpp`
- `lib/Dialect/ESI/ESIDialect.cpp`
- `lib/Dialect/ESI/ESIServices.cpp`
- `lib/Dialect/ESI/ESIStdServices.cpp`
- `lib/Dialect/FIRRTL/FIRRTLAnnotationHelper.cpp`
- `lib/Dialect/FIRRTL/FIRRTLReductions.cpp`
- `lib/Dialect/FIRRTL/FIRRTLUtils.cpp`
- `lib/Dialect/FIRRTL/Import/FIRParser.cpp`
- `lib/Dialect/FIRRTL/Import/FIRParserAsserts.cpp`
- `lib/Dialect/FIRRTL/Transforms/CreateSiFiveMetadata.cpp`
- `lib/Dialect/FIRRTL/Transforms/EliminateWires.cpp`
- `lib/Dialect/FIRRTL/Transforms/ExtractInstances.cpp`
- `lib/Dialect/FIRRTL/Transforms/InferResets.cpp`
- `lib/Dialect/FIRRTL/Transforms/LowerCHIRRTL.cpp`
- `lib/Dialect/FIRRTL/Transforms/LowerTypes.cpp`
- `lib/Dialect/FIRRTL/Transforms/LowerXMR.cpp`
- `lib/Dialect/FIRRTL/Transforms/PassiveWires.cpp`
- `lib/Dialect/FIRRTL/Transforms/RemoveUnusedPorts.cpp`
- `lib/Dialect/FIRRTL/Transforms/ResolveTraces.cpp`
- `lib/Dialect/FIRRTL/Transforms/SFCCompat.cpp`
- `lib/Dialect/FIRRTL/Transforms/SpecializeOption.cpp`
- `lib/Dialect/FIRRTL/Transforms/VBToBV.cpp`
- `lib/Dialect/Kanagawa/Transforms/KanagawaAddOperatorLibrary.cpp`
- `lib/Dialect/OM/OMOps.cpp`
- `lib/Dialect/SV/Transforms/PrettifyVerilog.cpp`
- `lib/Dialect/Seq/Transforms/ExternalizeClockGate.cpp`
- `lib/Dialect/Seq/Transforms/HWMemSimImpl.cpp`
- `lib/Transforms/FlattenMemRefs.cpp`
- `llvm`
- `unittests/Dialect/ESI/OpTest.cpp`
- `unittests/Dialect/HW/GraphFixture.cpp`
- `unittests/Dialect/HW/HWModuleTest.cpp`
- `unittests/Dialect/OM/Evaluator/EvaluatorTests.cpp`

*55 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** ImplicitLocOpBuilder moved from separate header to Builders.h
- **[mlir]** MemRefAccess constructor parameter renamed and default initialization added
- **[llvm]** memcpy calls now use std::memcpy in SmallVector
- **[llvm]** StringTable API adds getCString method and operator[] delegates to it
- **[llvm]** Instruction navigation methods getNextNonDebugInstruction and getPrevNonDebugInstruction signature changed
- **[llvm]** RuntimeLibcallImplNames refactored to use StringTable
- **[llvm]** LLVM version bumped to 22.0.0
- **[llvm]** GCC compiler version requirement increased for uninitialized warning suppression
- **[mlir]** OpenMP dialect adds AlignClause and AllocatorClause
- **[mlir]** SPIRV ImageOps documentation updated for result type constraints
- **[mlir]** ControlFlowInterfaces documentation clarified for successor weights interpretation

*Full analysis: see `analysis.md`*