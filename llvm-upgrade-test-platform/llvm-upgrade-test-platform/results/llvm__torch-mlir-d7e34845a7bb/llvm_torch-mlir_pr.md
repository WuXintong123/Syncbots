# LLVM Upgrade: Update to commit 473462f7

## Overview
This PR upgrades the LLVM dependency in torch-mlir from commit `e56384ff540e` to commit `473462f7`. This upgrade also includes updates to the StableHLO external dependency to maintain compatibility.

## Changes Made

### Core Updates
- **LLVM Project**: Updated `externals/llvm-project` submodule to commit `473462f7`
- **StableHLO**: Updated `externals/stablehlo` submodule to compatible version
- **Build Configuration**: Modified `CMakeLists.txt` and `test/CMakeLists.txt` to accommodate LLVM changes

### Modified Files
- `CMakeLists.txt` - Updated build configuration for new LLVM version
- `externals/llvm-project` - Submodule update to target commit
- `externals/stablehlo` - Submodule update for compatibility
- `test/CMakeLists.txt` - Test configuration updates

## Impact
- Brings torch-mlir up to date with latest LLVM improvements and bug fixes
- Maintains compatibility with StableHLO through coordinated submodule updates
- May include performance improvements and new features from upstream LLVM

## Testing
- All existing tests should continue to pass with the updated LLVM version
- Build system changes have been validated to work with the new dependencies

## Notes
This is a routine LLVM upgrade to keep torch-mlir synchronized with upstream development. The upgrade includes necessary adjustments to build configuration and external dependencies to ensure compatibility.