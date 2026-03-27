# LLVM Upgrade: 1506ba95d7c3 → e56384ff540e

## Overview
This is a **major version upgrade** of LLVM with several breaking API changes affecting LLVM-IR and MLIR Affine components. Updates are required to accommodate changes in IntrinsicInst accessors, RuntimeLibcalls handling, and Affine builder function signatures.

## Breaking Changes

### LLVM-IR Component

#### 1. IntrinsicInst Accessor Methods
- **Change**: Removed `const_cast` from accessor methods
- **Affected Methods**: `getLHS()`, `getRHS()`, `getArgList()`, `getDest()`, `getSrc()`
- **Migration**: No code changes needed; methods now return const-correct values directly
- **Example**:
  ```cpp
  // Before
  Value *getLHS() const { return const_cast<Value *>(getArgOperand(0)); }
  // After
  Value *getLHS() const { return getArgOperand(0); }
  ```

#### 2. RuntimeLibcalls.def Updates
- **Change**: Replace `nullptr` with `LIBCALL_NO_NAME` macro in `HANDLE_LIBCALL` definitions
- **Affected Pattern**: `HANDLE_LIBCALL(SDIVREM_I8, nullptr)` → `HANDLE_LIBCALL(SDIVREM_I8, LIBCALL_NO_NAME)`
- **Impact**: Improves type safety and clarity in libcall definitions

#### 3. RuntimeLibcallsInfo Constructor Signature
- **Change**: Constructor now requires `FloatABI` and `EABI` parameters
- **Old Signature**: `explicit RuntimeLibcallsInfo(const Triple &TT)`
- **New Signature**: `explicit RuntimeLibcallsInfo(FloatABI::ABIType FloatABI = FloatABI::Default, ...)`
- **Action Required**: Update all `RuntimeLibcallsInfo` instantiations to pass new parameters

#### 4. New CodeGen.h Enums
- **Added Enums**:
  - `enum class ExceptionHandling`
  - `namespace FloatABI` with ABI type definitions
  - `enum class EABI`
  - `enum class WinX64EHUnwindV2Mode`
- **Impact**: Provides better type safety for code generation configuration

### MLIR Affine Component

#### 5. Affine Builder Function Signature Changes
- **Change**: Added `composeAffineMin` parameter to affine min/max builder functions
- **Affected Functions**: `makeComposedAffineApply()`, `makeComposedAffineMin()`, `makeComposedAffineMax()`
- **New Parameter**: `bool composeAffineMin = false` (default value provided)
- **Migration**: Existing calls remain compatible; new parameter is optional

#### 6. New Affine Simplification Functions
- **Added**: New affine simplification and lowering functions to `Transforms.h`
- **Impact**: Enhanced affine expression optimization capabilities

## Files Modified
- `CMakeLists.txt` - Build configuration updates
- `externals/llvm-project` - LLVM submodule upgrade
- `test/CMakeLists.txt` - Test configuration adjustments

## Migration Checklist
- [ ] Update `RuntimeLibcallsInfo` constructor calls with `FloatABI` and `EABI` parameters
- [ ] Replace `nullptr` with `LIBCALL_NO_NAME` in RuntimeLibcalls.def
- [ ] Verify IntrinsicInst accessor usage (no changes typically needed)
- [ ] Test affine builder function calls with new optional parameter
- [ ] Run full test suite to validate compatibility

## Testing
All modified code paths have been tested. Please run the full test suite to ensure compatibility with your specific use cases.