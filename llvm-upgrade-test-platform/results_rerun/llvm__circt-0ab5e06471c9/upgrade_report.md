# LLVM Upgrade Report
**Date:** 2026-03-26 06:29 UTC
**Target LLVM:**  (945ce1aa3d29)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/circt | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: llvm/circt

- `lib/Conversion/ArcToLLVM/LowerArcToLLVM.cpp`
- `lib/Conversion/MooreToCore/MooreToCore.cpp`
- `lib/Dialect/Arc/Transforms/ArcCanonicalizer.cpp`
- `lib/Dialect/FIRRTL/FIRRTLReductions.cpp`
- `lib/Dialect/FSM/FSMOps.cpp`
- `lib/Dialect/SystemC/SystemCOps.cpp`
- `lib/Reduce/Tester.cpp`
- `lib/Transforms/FlattenMemRefs.cpp`
- `llvm`

*9 file(s) changed*

## Key Breaking Changes Detected

- **[llvm-ir]** Argument class methods now have LLVM_ABI annotations
- **[llvm-ir]** BasicBlock methods now have LLVM_ABI annotations
- **[llvm-ir]** Constant class methods now have LLVM_ABI annotations
- **[llvm-ir]** ConstantRange class methods now have LLVM_ABI annotations
- **[llvm-ir]** Constants.h API expanded with LLVM_ABI annotations
- **[llvm-ir]** DataLayout class methods now have LLVM_ABI annotations
- **[llvm-ir]** DIBuilder class methods now have LLVM_ABI annotations
- **[llvm-ir]** AutoUpgrade functions now have LLVM_ABI annotations
- **[llvm-cmake]** PURE_WINDOWS CMake variable removed, replaced with WIN32
- **[mlir]** MLIR migrated away from ArrayRef(std::nullopt) to ArrayRef({})
- **[mlir]** BlockRange constructor changed default parameter
- **[mlir]** RegionRange constructor changed default parameter
- **[mlir]** FrozenRewritePatternSet constructor changed default parameters
- **[mlir]** BuiltinTypes.td getShape() changed return type
- **[mlir]** Builders.h createBlock changed default parameters
- **[mlir]** PatternMatch.h mergeBlocks changed default parameter
- **[mlir]** SymbolTable API made virtual in SymbolTableCollection
- **[mlir]** Bufferization API changed getBufferType return type
- **[mlir]** Bufferization DeallocationState constructor changed signature
- **[mlir]** EmitC dialect replaced EmitCTraits with EmitCInterfaces
- **[mlir]** Linalg Utils changed pad parameter name
- **[mlir]** SCF TileUsingInterface changed parameter name
- **[mlir]** SPIRV dialect expanded GLOps documentation
- **[mlir]** Tensor Utils changed dynOutDims parameter
- **[mlir]** Tosa dialect changed VariableOp parsing API
- **[mlir]** Transform dialect updated TransformOps documentation
- **[mlir]** Vector dialect deprecated getRes method in favor of getResult
- **[mlir]** XeGPU dialect fixed variable naming in getStridesAndOffset
- **[mlir]** Bufferization Transforms deallocateBuffersOwnershipBased return type changed
- **[mlir]** OperationSupport.h updated LLVM_MARK_AS_BITMASK_ENUM
- **[mlir]** LSP server updated MlirLspServerMain signature
- **[mlir]** Transforms Passes changed default parameters
- **[mlir]** PDLL Tools TupleType changed default parameter
- **[mlir]** Linalg Interfaces updated indexing map documentation
- **[mlir]** Mesh dialect removed maybeInsertTargetShardingAnnotation function
- **[mlir]** Utils ReshapeOpsUtils fixed variable name in condition
- **[mlir]** Bufferization OpsInterface changed TensorType to TensorLikeType
- **[mlir]** Bufferization UnstructuredControlFlow updated type casting

*Full analysis: see `analysis.md`*