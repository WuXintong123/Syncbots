# LLVM Upgrade: 42a8ff877d47 → 2bc22ea02edd

This PR upgrades the LLVM dependency in StableHLO from commit `42a8ff877d47` to `2bc22ea02edd`.

## Breaking Changes

This upgrade includes several breaking changes in LLVM/MLIR APIs:

### MLIR Dense Dataflow Analysis
- **Added `visitBlockTransfer` hook** for customizing block-to-block lattice propagation
- **Migration required:** Replace direct `join(after, *getLatticeFor(point, getProgramPointAfter(predecessor->getTerminator())))` calls with the new `visitBlockTransfer(block, point, predecessor, before, after)` hook

### APInt Constructor Changes
- **Deprecated constructor** `APInt(unsigned numBits, unsigned numWords, const uint64_t bigVal[])` 
- **Migration required:** Use ArrayRef-based constructor `APInt(typeSizeInBits, ArrayRef(intValue.getRawData(), intValue.getNumWords()))` instead of `APInt(typeSizeInBits, intValue.getNumWords(), intValue.getRawData())`

### Type Declaration Modernization
- **Replaced typedef with using declarations** in APFloat and APInt classes
- Examples: `typedef int32_t ExponentType` → `using ExponentType = int32_t`

## Files Modified
- `build_tools/llvm_version.txt` - Updated LLVM commit hash

## Impact
This is a routine LLVM upgrade that maintains compatibility with upstream changes. The breaking changes primarily affect internal MLIR dataflow analysis implementations and low-level APInt usage patterns.