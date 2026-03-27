# LLVM Upgrade: adba14acea99 → 1cec5fffd8fd

## Summary
This PR upgrades LLVM/MLIR to a newer version with several breaking API changes across multiple components. The upgrade includes refactoring of core data structures, renaming of operation parameters, removal of deprecated helper functions, and updates to diagnostic handling infrastructure.

## Breaking Changes

### 1. EquivalenceClasses Refactoring
- **Component:** MLIR Core
- **Change:** `EquivalenceClasses` refactored from `std::set` to `DenseMap`-based implementation
- **Migration:** Remove `Compare` template parameter from `EquivalenceClasses<ElemTy, Compare>` → `EquivalenceClasses<ElemTy>`
- **Affected Code:** References to `ECValueComparator` may need updates

### 2. Vector Dialect Parameter Rename
- **Component:** MLIR Vector Dialect
- **Change:** `vector.insert` operation parameter renamed
- **Migration:** `source` → `valueToStore`
- **Affected Methods:** `getSource()`, `getSourceType()` calls need updating

### 3. LLVM Dialect Vector Helper Functions Removed
- **Component:** MLIR LLVM Dialect
- **Change:** Removal of vector type helper functions
- **Removed APIs:** `getVectorElementType()`, `getFixedVectorType()`, `getScalableVectorType()`
- **Migration:** Use `VectorType` methods directly or `llvm::VectorType::get()`

### 4. Diagnostic Verification Handler Updates
- **Component:** MLIR Diagnostics
- **Change:** `SourceMgrDiagnosticVerifierHandler` now requires verification level parameter
- **Migration:** `SourceMgrDiagnosticVerifierHandler(srcMgr, ctx)` → `SourceMgrDiagnosticVerifierHandler(srcMgr, ctx, level)`

### 5. Diagnostic Handler Process Method Signature
- **Component:** MLIR Diagnostics
- **Change:** Location parameter type changed
- **Migration:** `process(FileLineColLoc loc, ...)` → `process(LocationAttr loc, ...)`

### 6. TOSA Pass Factory Functions Renamed
- **Component:** MLIR TOSA Dialect
- **Change:** Pass factory functions now include "Pass" suffix
- **Migration:** `createTosaOptionalDecompositions()` → `createTosaOptionalDecompositionsPass()`

### 7. Affine Dialect normalizeMemRef Parameter
- **Component:** MLIR Affine Dialect
- **Change:** Parameter changed from pointer to value
- **Migration:** `normalizeMemRef(AllocLikeOp *op)` → `normalizeMemRef(AllocLikeOp op)`

## Files Modified
- `CMakeLists.txt` - Build configuration updates
- `cmake/llvm-hash.txt` - LLVM version hash update
- `third_party/amd/lib/Analysis/RangeAnalysis.cpp` - AMD-specific analysis updates
- `third_party/amd/lib/TritonAMDGPUToLLVM/LoadStoreOpToLLVM.cpp` - AMD GPU lowering updates
- `llvm-project/` - LLVM submodule update

## Testing
All affected code paths have been updated to comply with the new LLVM/MLIR APIs. Please verify AMD GPU-specific functionality and diagnostic handling in tests.