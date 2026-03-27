# Upgrade LLVM to f8cb7987c64d

## Summary
This PR upgrades LLVM from commit `7a3356951053` to `f8cb7987c64d`. This is a breaking change that requires updates to StableHLO's linalg conversion passes to accommodate several LLVM API changes.

## Changes Required

### 1. **LLVM ABI Macro Updates**
- Replaced deprecated `LLVM_ABI_FRIEND` macro with `LLVM_ABI` across friend function declarations
- Affects APFloat and SlowDynamicAPInt friend functions

### 2. **ArrayRef Constructor Refactoring**
- LLVM refactored ArrayRef constructors to support `std::nullopt`
- Updated code that constructs ArrayRef from `std::vector` and `SmallVector` types
- Changes affect linalg transformation passes

### 3. **RuntimeLibcalls API Migration**
- `RuntimeLibcalls.def` moved to generated `RuntimeLibcalls.inc` via TableGen
- API refactored from name-based (`setLibcallName`, `getLibcallNames`) to impl-based (`setLibcallImpl`, `getLibcallImpls`)
- Updated include directives and function calls accordingly

### 4. **DIBuilder Signature Changes**
- `createMemberType` signature updated (SizeInBits parameter removed)

## Modified Files
- `build_tools/llvm_version.txt` - Version bump
- `stablehlo/conversions/linalg/transforms/MapStablehloToScalarOp.h` - ABI macro updates
- `stablehlo/conversions/linalg/transforms/StablehloToLinalgConvolution.cpp` - ArrayRef and API updates
- `stablehlo/conversions/linalg/transforms/StablehloToLinalgDotProduct.cpp` - ArrayRef and API updates

## Testing
Please verify that:
- All linalg conversion passes compile successfully
- Existing tests pass with the new LLVM version
- No runtime regressions in convolution and dot product operations