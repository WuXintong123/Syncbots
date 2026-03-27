# LLVM Upgrade: e76780b9da76 → 76bebb5be9da

## Summary
Minor upgrade to LLVM with several breaking changes in MLIR components, primarily affecting bufferization APIs and vector/OpenMP dialect operations.

## Breaking Changes

### 1. OneShotModuleBufferize API Generalization
The `OneShotModuleBufferize` pass has been generalized to operate on any `SymbolTable` operation instead of just `ModuleOp`. This requires updating function signatures:

- `analyzeModuleOp(ModuleOp moduleOp, ...)` → `analyzeModuleOp(Operation *moduleOp, ...)`
- `bufferizeModuleOp(ModuleOp moduleOp, const OneShotBufferizationOptions &options, ...)` → `bufferizeModuleOp(Operation *moduleOp, const OneShotBufferizationOptions &options, ...)`
- `removeBufferizationAttributesInModule(ModuleOp moduleOp)` → `removeBufferizationAttributesInModule(Operation *moduleOp)`

**Action Required:** Update all call sites to pass `Operation*` pointers instead of `ModuleOp` instances.

### 2. Vector Dialect Operations Removed
The `vector.extractelement` and `vector.insertelement` operations have been removed from the Vector dialect.

**Action Required:** Replace with `vector.extract` and `vector.insert` operations respectively.

### 3. MemRefToEmitC Pass Updates
New function name constants have been added for memory allocation operations:
- `alignedAllocFunctionName`
- `mallocFunctionName`
- `cppStandardLibraryHeader`
- `cStandardLibraryHeader`

**Action Required:** Update any custom MemRefToEmitC configurations to use the new constants if needed.

### 4. OpenMP Dialect Atomic Operations
Atomic operations in the OpenMP dialect now include an optional `atomic_control` attribute.

**Action Required:** Review and update OpenMP atomic operation definitions and usage if custom atomic control is required.

## Files Modified
- `llvm` (submodule)