# LLVM Upgrade: 741fef3a4453 → 2b8bff6f66fd

## Summary
This PR upgrades LLVM to include ABI stability improvements via the `LLVM_ABI` macro annotation on public API functions. This is a breaking change that requires updates to StableHLO's LLVM integration.

## Changes
- Updated LLVM version reference in `build_tools/llvm_version.txt`
- Updated test expectations in `stablehlo/tests/transforms/stablehlo_convert_to_signless.mlir` to accommodate LLVM API changes

## Breaking Changes
The LLVM upgrade introduces `LLVM_ABI` macro annotations to the following public APIs for improved ABI stability:

- **APFloat/APFixedPoint**: Constructors and methods now marked with `LLVM_ABI`
- **APInt**: Arithmetic operations (`udiv`, `sdiv`, `urem`, `srem`) now marked with `LLVM_ABI`
- **StringRef utilities**: `getAsUnsignedInteger`, `getAsSignedInteger`, `consumeUnsignedInteger` now marked with `LLVM_ABI`
- **CommandLine parser**: `ParseCommandLineOptions` now marked with `LLVM_ABI`
- **BinaryStream**: Reader/writer constructors and methods now marked with `LLVM_ABI`
- **SmallVector**: Now includes `DenseMapInfo` specialization

## Impact
These changes ensure better ABI stability across LLVM library boundaries. No functional changes are expected, but the API signatures have been updated with the `LLVM_ABI` annotation for consistency.

## Testing
Updated test expectations to reflect the LLVM API changes. All existing functionality remains intact.