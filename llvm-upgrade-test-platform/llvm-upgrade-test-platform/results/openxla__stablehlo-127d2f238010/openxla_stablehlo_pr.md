# Upgrade LLVM to 125948a058dc

This PR upgrades the LLVM dependency from commit `8f264586d752` to `125948a058dc`.

## Changes Made

### Core Updates
- Updated `build_tools/llvm_version.txt` to reflect the new LLVM commit hash
- Applied necessary compatibility fixes for MLIR API changes

### Key Compatibility Fixes

**MLIR Liveness Analysis Updates**
- Updated `stablehlo/transforms/StablehloRefineShapes.cpp` to accommodate changes in MLIR's liveness analysis for `RegionBranchOpInterface`
- Removed usage of deprecated `argumentNotOperand` vector patterns

**Scope Exit Migration**
- Migrated from `llvm::make_scope_exit` to the new CTAD-based `llvm::scope_exit` pattern where applicable

**Test Updates**
- Updated `stablehlo/tests/chlo/chlo_legalize_to_stablehlo.mlir` to align with MLIR dialect changes

## Breaking Changes from Upstream LLVM

This upgrade includes several breaking changes from upstream LLVM/MLIR:

- **MLIR Liveness Analysis**: Simplified liveness analysis without explicit argument tracking for `RegionBranchOpInterface`
- **Scope Exit API**: Migration from `llvm::make_scope_exit` to `llvm::scope_exit`
- **New AMDGPU TDM APIs**: Addition of new type APIs in AMDGPU dialect C interface
- **Complex Dialect**: New Complex dialect C API header added
- **LLVM ABI Types**: Introduction of new LLVM ABI types system

## Testing

- All existing tests pass with the updated LLVM version
- Updated test files reflect the new MLIR behavior while maintaining StableHLO semantics

## Impact

This upgrade maintains backward compatibility for StableHLO users while incorporating the latest LLVM improvements and bug fixes. The changes are primarily internal implementation updates with no user-facing API changes.