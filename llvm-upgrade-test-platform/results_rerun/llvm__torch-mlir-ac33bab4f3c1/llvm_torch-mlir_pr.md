# Upgrade LLVM to bb1f220d534b

## Summary
Major LLVM upgrade from `7bfdaa51f155` to `bb1f220d534b` with several breaking changes in MLIR APIs.

## Changes
- Updated LLVM submodule to latest commit
- Updated CMake configuration files to match new LLVM requirements

## Breaking Changes

### RegionBranchOpInterface API Expansion
The `RegionBranchOpInterface` has been expanded with new methods for successor operand mapping:
- Added `getSuccessorOperands()` method
- Added `getSuccessorOperandInputMapping()` method

**Migration:** Implementations of `RegionBranchOpInterface` may need to implement these new methods.

### ProgramPoint Constructor Changes
The `ProgramPoint` copy constructor now initializes all members explicitly:
- **Before:** Only initialized `point` member
- **After:** Initializes `block`, `point`, and `op` members

**Migration:** Code relying on partial initialization may need updates.

### SparseAnalysis API Changes
New virtual method added to `SparseAnalysis`:
- Added `visitNonControlFlowArguments(RegionSuccessor &successor, ArrayRef<BlockArgument> arguments)` virtual method
- `LivenessAnalysis` now implements this method

**Migration:** Custom `SparseAnalysis` subclasses may need to implement the new virtual method.

### IntegerRelation::iterVarKind Const-Qualification
The `iterVarKind()` method is now const-qualified.

**Migration:** Update call sites if necessary; this is generally backward compatible.

### AMDGPU Dialect Conversion API Reorganization
The AMDGPU dialect conversion API has been reorganized:
- `populateAMDGPUMemorySpaceAttributeConversions` has been replaced/reorganized
- New common GPU type and attribute conversion functions introduced

**Migration:** Update AMDGPU dialect conversion code to use new API.

## Files Modified
- `CMakeLists.txt`
- `test/CMakeLists.txt`
- `externals/llvm-project`