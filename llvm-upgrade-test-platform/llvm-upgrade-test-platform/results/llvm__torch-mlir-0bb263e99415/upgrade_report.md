# LLVM Upgrade Report
**Date:** 2026-03-21 16:00 UTC
**Target LLVM:**  (65e44b4301eb)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/torch-mlir | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: llvm/torch-mlir

- `CMakeLists.txt`
- `externals/llvm-project`
- `lib/Conversion/TorchToLinalg/TensorConstructors.cpp`
- `lib/Conversion/TorchToLinalg/Utils.cpp`
- `lib/Conversion/TorchToTosa/TorchToTosa.cpp`
- `test/CMakeLists.txt`
- `test/Conversion/TorchToTosa/basic.mlir`

*7 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** Linalg pack/unpack ops moved from tensor dialect to linalg dialect
- **[mlir]** Pass macro names standardized with Pass suffix
- **[mlir]** Complex division conversion utilities extracted to separate header
- **[mlir]** Affine analysis graph API made const-correct
- **[mlir]** Affine loop unroll pass signature changed to use FunctionOpInterface
- **[mlir]** TOSA zero point tensor type renamed to scalar tensor
- **[mlir]** Mesh dialect sharding interface terminology changed
- **[mlir]** OpenACC ops builder signatures updated for pointer-like types
- **[mlir]** MemRef subview inferResultType return type changed from Type to MemRefType
- **[mlir]** Tensor interface utilities moved and refactored
- **[mlir]** DLTI dialect query API signature changed
- **[mlir]** Bufferization deallocateBuffers function removed
- **[mlir]** Math to libm conversion pass signature changed
- **[mlir]** SCF to GPU pass macros renamed with Pass suffix
- **[mlir]** PDL to PDL interp pass factory renamed
- **[mlir]** Linalg generic op indexing maps made optional with default
- **[mlir]** Linalg generic op region builder API changed
- **[mlir]** Linalg pack/unpack pattern utilities refactored
- **[mlir]** Linalg pack/unpack utility functions moved and extended
- **[mlir]** EmitC dialect CMakeLists.txt documentation generation updated
- **[mlir]** Linalg structured ops documentation updated with examples
- **[mlir]** MemRef subview type inference return type corrected
- **[mlir]** Mesh ops builder and accessor signatures updated
- **[mlir]** Mesh sharding interface constructor fixed
- **[mlir]** Tensor CMakeLists.txt interface generation removed
- **[mlir]** Tensor pack/unpack ops removed from tensor dialect
- **[mlir]** Tensor utilities refactored for pack/unpack
- **[mlir]** Tosa op base tablegen refactored with availability classes
- **[mlir]** Tosa ops zero point tensor type renamed to scalar tensor
- **[mlir]** Tosa validation options and decomposition API changed
- **[mlir]** Tosa profile type enum removed from passes
- **[mlir]** Vector dialect reshape ops documentation updated
- **[mlir]** XeGPU attrs optional parameters refactored
- **[llvm]** Constants getMul and related methods removed
- **[llvm]** DIBuilder insertDeclare and insertLabel signatures changed
- **[llvm]** IRBuilder constructor overloads changed
- **[llvm]** RuntimeLibcalls sincospi and fpext/fpround libcall names changed
- **[llvm]** Error.h AlignedCharArrayUnion removed
- **[llvm]** ErrorOr.h AlignedCharArrayUnion removed
- **[llvm]** ScopedPrinter DelimitedScope struct definition moved
- **[llvm]** TrailingObjects.h AlignOf.h include removed
- **[llvm]** TypeName.h completely refactored with constexpr support
- **[mlir]** DataFlow framework ProgramPoint renamed to LatticeAnchor

*Full analysis: see `analysis.md`*