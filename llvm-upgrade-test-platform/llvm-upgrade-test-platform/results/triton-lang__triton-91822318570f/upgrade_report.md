# LLVM Upgrade Report
**Date:** 2026-03-22 09:16 UTC
**Target LLVM:**  (570885128351)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| triton-lang/triton | build_fail | FAIL | N/A | 0 |

**Overall: 0/1 repos upgraded successfully.**

## Modified Files: triton-lang/triton

- `cmake/llvm-hash.txt`
- `lib/Dialect/Triton/IR/Ops.cpp`
- `lib/Dialect/Triton/Transforms/LoopAwareCSE.cpp`
- `lib/Tools/GenericSwizzling.cpp`

*4 file(s) changed*

## Key Breaking Changes Detected

- **[llvm-ir]** Removed ScopedDbgInfoFormatSetter template class from DebugProgramInstruction.h
- **[llvm-ir]** Changed Instruction::applyMergedLocation signature from DILocation* to DebugLoc
- **[llvm-ir]** Removed const_cast from IntrinsicInst getLHS/getRHS/getArgList/getDest/getSrc accessors
- **[llvm-ir]** Changed RuntimeLibcalls.def null entries to LIBCALL_NO_NAME constant
- **[llvm-ir]** Refactored RuntimeLibcallsInfo constructor and initLibcalls signature
- **[llvm-ir]** Removed VectorBuilder class from IR/VectorBuilder.h
- **[llvm-support]** Renamed z/OS auto-conversion functions in AutoConvert.h
- **[llvm-cmake]** Removed PURE_WINDOWS CMake variable, replaced with WIN32 check
- **[mlir-core]** Migrated ArrayRef default parameters from std::nullopt to empty braces
- **[mlir-bufferization]** Renamed getBufferType return type from BaseMemRefType to BufferLikeType
- **[mlir-emitc]** Replaced EmitCTraits.h with EmitCInterfaces.h and interface-based side effects
- **[mlir-linalg]** Renamed tileSize parameter to tileSizes in TileUsingInterface
- **[mlir-vector]** Deprecated getRes() method in vector operations, use getResult() instead
- **[mlir-builtin]** Changed BaseMemRefType to implement PtrLikeTypeInterface
- **[mlir-pdl]** Changed PDL OpBuilder default parameter from std::nullopt to empty braces
- **[mlir-tensor]** Removed dynOutDims parameter from tensor utility function
- **[mlir-scf]** Renamed tileSize to tileSizes in SCF TileUsingInterface
- **[mlir-utils]** Fixed variable name in ReshapeOpsUtils from srcSubShape to resultSubShape
- **[mlir-linalg]** Changed pad parameter name to padding in linalg utility function
- **[mlir-llvm]** Removed branch_weights from LLVM call operation, added no_inline attribute
- **[mlir-linalg]** Fixed indexing map order in LinalgInterfaces
- **[mlir-transform]** Updated Transform dialect pass options documentation
- **[mlir-amdgpu]** Updated AMDGPU transform pass signatures to include RewritePatternSet parameter
- **[mlir-llvm]** Updated FunctionCallUtils signatures to include SymbolTableCollection parameter
- **[mlir-printcallhelper]** Updated PrintCallHelper signature to include SymbolTableCollection parameter
- **[mlir-frozenrewritepatternset]** Changed FrozenRewritePatternSet default parameters from std::nullopt to empty braces
- **[mlir-transforms]** Changed createGreedyRewriteDriver default parameters from std::nullopt to empty braces
- **[mlir-pdll]** Changed TupleType::get default parameter from std::nullopt to empty braces
- **[mlir-patternmatch]** Changed mergeBlocks default parameter from std::nullopt to empty braces
- **[mlir-builders]** Changed createBlock default parameters from std::nullopt to empty braces
- **[mlir-builtinattributes]** Changed NamedAttribute builder default parameter from std::nullopt to empty braces
- **[mlir-builtintypes]** Changed UnrankedMemRefType and UnrankedTensorType getShape default from std::nullopt to empty braces
- **[mlir-symboltable]** Changed SymbolTable default return from std::nullopt to empty ArrayRef
- **[mlir-typerange]** Changed TypeRange default parameter from std::nullopt to empty braces
- **[mlir-valuerange]** Changed ValueRange default parameters from std::nullopt to empty braces
- **[mlir-regionrange]** Changed RegionRange default parameter from std::nullopt to empty braces
- **[mlir-blocksupport]** Changed BlockRange default parameter from std::nullopt to empty braces

*Full analysis: see `analysis.md`*