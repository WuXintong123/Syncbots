# LLVM Upgrade Report
**Date:** 2026-03-22 03:45 UTC
**Target LLVM:**  (7a3356951053)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| openxla/stablehlo | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: openxla/stablehlo

- `build_tools/llvm_version.txt`
- `stablehlo/dialect/StablehloOps.cpp`
- `stablehlo/dialect/TypeInference.cpp`

*3 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** std::nullopt replaced with {} in ArrayRef/TypeRange/ValueRange/RegionRange default arguments
- **[mlir]** LLVM IR intrinsic accessor methods remove const_cast
- **[mlir]** Affine min/max operations add composeAffineMin parameter
- **[mlir]** AMDGPU pattern population functions add PatternBenefit parameter
- **[mlir]** Bufferization API changes BaseMemRefType to BufferLikeType
- **[mlir]** Control flow branch operations add branch_weights attribute
- **[mlir]** EmitC dialect replaces traits with interfaces
- **[mlir]** LLVM function call utilities add SymbolTableCollection parameter
- **[mlir]** Linalg padding adds PadTilingInterfaceOptions and padding configuration
- **[mlir]** Mesh dialect adds TraversalOrder enum for simplification passes
- **[mlir]** Mesh dialect adds getMixedAsValues utility function
- **[mlir]** Ptr dialect adds PtrLikeTypeInterface and metadata support
- **[mlir]** Vector dialect deprecates getRes() in favor of getResult()
- **[mlir]** XeGPU dialect renames layout propagation analysis
- **[mlir]** Affine dialect adds simplifyAffineMinOp and simplifyAffineMaxOp functions
- **[mlir]** Arith dialect adds populateExpandF4E2M1Patterns
- **[mlir]** ControlFlow to LLVM conversion changes populateAssertToLLVMConversionPattern signature
- **[mlir]** Print call helper adds SymbolTableCollection parameter
- **[mlir]** MemRef to LLVM conversion adds SymbolTableCollection forward declaration
- **[mlir]** Func to LLVM conversion adds SymbolTableCollection forward declaration
- **[mlir]** PDL operations change default argument from std::nullopt to {}
- **[mlir]** ControlFlow interface adds branch weight verification
- **[mlir]** ValueBoundsOpInterface adds strongCompare and strongComparePos methods
- **[mlir]** FrozenRewritePatternSet constructor changes default arguments
- **[mlir]** Dialect conversion replaceUsesOfBlockArgument changes to accept ValueRange
- **[mlir]** Transform passes change default arguments from std::nullopt to {}
- **[mlir]** PDLL TupleType get method changes default argument
- **[mlir]** IR builders change default arguments from std::nullopt to {}
- **[mlir]** BuiltinAttributes change default argument from std::nullopt to {}
- **[mlir]** BuiltinTypes add PtrLikeTypeInterface to BaseMemRefType
- **[mlir]** BuiltinTypes change getShape() return from std::nullopt to {}
- **[mlir]** BuiltinTypes add getNumContiguousTrailingDims and make getStridesAndOffset const
- **[mlir]** DialectResourceBlobManager adds getBlobMap method
- **[mlir]** ODSSupport adds int8_t and uint8_t conversion functions
- **[mlir]** OpBase adds ShapedTypeMatchesElementCountAndTypes constraint
- **[mlir]** OpImplementation adds printInteger method
- **[mlir]** PatternMatch mergeBlocks changes default argument
- **[mlir]** PatternMatch adds m_c_NSWAdd matcher
- **[llvm]** RuntimeLibcalls API changes to include FloatABI and EABI parameters
- **[llvm]** CodeGen header adds ExceptionHandling, FloatABI, and EABI enums
- **[mlir]** DataFlow analysis adds Utils.h with loadBaselineAnalyses helper
- **[mlir]** Linalg transform ops add padding configuration to pad_tiling_interface
- **[mlir]** Linalg transforms add LinalgPaddingOptions and PadTilingInterfaceOptions
- **[mlir]** Linalg transforms add computePaddedShape and rewriteAsPaddedOp functions
- **[mlir]** Linalg Utils changes pad parameter name to padding
- **[mlir]** MPI dialect adds SideEffectInterfaces include
- **[mlir]** Mesh dialect adds createProcessLinearIndex function
- **[mlir]** Mesh simplifications add cast operations for type safety
- **[mlir]** LLVM ops add no_inline attribute to call operations
- **[mlir]** LLVM interfaces remove auto op cast statements
- **[mlir]** Linalg interfaces reorder indexing maps access
- **[mlir]** Bufferization ops change TensorType to TensorLikeType
- **[mlir]** Bufferization type interfaces add BufferLikeType and verification
- **[mlir]** Bufferization unstructured control flow uses BufferLikeType
- **[mlir]** ControlFlow ops add branch_weights builder and attribute
- **[mlir]** EmitC CMakeLists adds interface generation
- **[mlir]** EmitC.td adds hasSideEffects interface methods
- **[mlir]** Ptr dialect adds PtrLikeTypeInterface methods and metadata support
- **[mlir]** Ptr ops add metadata support to ptr type
- **[cmake]** ASAN linker flags updated for Windows dynamic runtime
- **[cmake]** Python extension nanobind target detection simplified

*Full analysis: see `analysis.md`*