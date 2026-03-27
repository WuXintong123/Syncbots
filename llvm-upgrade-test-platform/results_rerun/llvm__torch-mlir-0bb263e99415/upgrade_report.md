# LLVM Upgrade Report
**Date:** 2026-03-26 04:43 UTC
**Target LLVM:**  (65e44b4301eb)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/torch-mlir | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: llvm/torch-mlir

- `CMakeLists.txt`
- `externals/llvm-project`
- `lib/Conversion/TorchToTosa/TorchToTosa.cpp`
- `test/CMakeLists.txt`
- `test/Conversion/TorchToTosa/basic.mlir`

*5 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** Linalg pack/unpack ops moved from tensor dialect to linalg dialect
- **[mlir]** Pass macro names standardized with Pass suffix
- **[mlir]** Conversion pass factory function renamed
- **[mlir]** TOSA dialect enums and attributes now generated from tablegen
- **[mlir]** Linalg relayout ops (pack/unpack) moved to separate tablegen file
- **[mlir]** Complex division conversion helpers extracted to separate header
- **[mlir]** Affine analysis graph API made const-correct
- **[mlir]** MemRef subview type inference methods return MemRefType instead of Type
- **[mlir]** Affine loop unroll pass now uses InterfacePass instead of OperationPass
- **[mlir]** Tensor interface headers removed, functionality moved to Tensor.h
- **[mlir]** TOSA zero point tensor type renamed to scalar tensor
- **[mlir]** TOSA profile and extension validation moved to separate header
- **[mlir]** Mesh dialect getMesh() now handles optional mesh attribute
- **[mlir]** OpenACC ops now use acc::PointerLikeType for type checking
- **[mlir]** EmitC dialect now uses variant-based replacement items
- **[mlir]** DLTI dialect query method now takes optional emitError parameter
- **[mlir]** Math dialect adds erfc polynomial approximation pattern
- **[mlir]** SCF utils adds loopUnrollFull function
- **[mlir]** Linalg transforms now include pack/unpack folding patterns
- **[mlir]** Linalg utils adds pack/unpack inverse permutation helpers
- **[mlir]** Affine value map now has equality operators
- **[mlir]** Arith dialect adds sharding interface external models
- **[mlir]** Bufferization interface adds mutual exclusion check
- **[mlir]** Bufferization deallocateBuffers function removed
- **[mlir]** Complex dialect now generates enum declarations
- **[mlir]** GPU compilation interface adds command option tokenization
- **[mlir]** NVVM ops add intrinsic ID and command option support
- **[mlir]** ROCDL ops add getAccessedOperands method
- **[mlir]** Linalg generic op now has dynamic indexing maps support
- **[mlir]** Linalg generic op adds cast attribute
- **[mlir]** Linalg tiling interface adds pack/unpack support
- **[mlir]** Tensor utils dynOutDim parameter renamed to dynOutDims
- **[mlir]** Tensor pack/unpack utility functions removed
- **[mlir]** Tensor pack/unpack pattern functions removed
- **[mlir]** SPIRV dialect adds mesh operations
- **[mlir]** SPIRV control flow ops documentation updated
- **[mlir]** Vector ops documentation clarifies dimension stretching
- **[mlir]** X86Vector ops add BF16 conversion
- **[mlir]** XeGPU attrs parameter structure changed
- **[mlir]** IR adds OpAsmAttrInterface
- **[mlir]** TypeID adds fallback type ID support
- **[mlir]** TypeID adds is_fully_resolved compile-time check
- **[mlir]** TypeID registerImplicitTypeID now marked LLVM_ALWAYS_EXPORT
- **[mlir]** DataFlow framework operators now const-correct
- **[mlir]** FlatLinearValueConstraints adds pretty printing methods
- **[mlir]** IntegerRangeAnalysis adds staticallyNonNegative helpers
- **[mlir]** Presburger IntegerRelation findConstraintWithNonZeroAt made const
- **[llvm]** SetOperations adds set_intersects template functions
- **[llvm]** Constants getMul and related methods removed
- **[llvm]** DIBuilder insertDeclare and insertLabel signatures changed
- **[llvm]** DIBuilder insertDbgVariableRecord signature changed
- **[llvm]** DIBuilder insertDbgValueIntrinsic signatures changed
- **[llvm]** DIBuilder createArrayType signature changed
- **[llvm]** IRBuilder constructor overloads changed
- **[llvm]** IRBuilder adds CreateDereferenceableAssumption method
- **[llvm]** InstrTypes adds addRetAttrs and addParamAttrs methods
- **[llvm]** IntrinsicsNVVM adds StrJoin template class
- **[llvm]** RuntimeLibcalls adds sincospi functions and changes float conversion names
- **[llvm]** DebugCounter auto reference changed
- **[llvm]** Error.h removes AlignOf.h dependency
- **[llvm]** ErrorOr.h removes AlignOf.h dependency
- **[llvm]** ModRef.h adds errno and other memory effect methods
- **[llvm]** ScopedPrinter DelimitedScope now has virtual methods
- **[llvm]** TrailingObjects.h removes AlignOf.h dependency
- **[llvm]** TypeName.h completely rewritten with constexpr support
- **[cmake]** CMake adds getauxval symbol check
- **[cmake]** CMake adds PDB file installation for tools
- **[cmake]** MLIRConfig.cmake removes MLIR_INCLUDE_DIR and MLIR_MAIN_SRC_DIR
- **[cmake]** MLIRDetectPythonEnv adds virtual environment consistency check

*Full analysis: see `analysis.md`*