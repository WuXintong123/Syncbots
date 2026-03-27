# Major LLVM Upgrade: Update to d78ff5f6a9c1

This PR upgrades torch-mlir to LLVM commit `d78ff5f6a9c1` from `8404b29b4151`, bringing significant improvements and breaking changes across MLIR and LLVM core components.

## 🔧 Breaking Changes

### MLIR DataFlowSolver API Cleanup
- **Fixed pointer access pattern**: Removed redundant `.get()` calls when accessing smart pointer methods
- **Impact**: Code using `childAnalyses.back().get()->debugName` should now use `childAnalyses.back()->debugName`

### TOSA Zero Point Handling Refactor
- **Improved bitwidth calculation**: Refactored zero point constant creation with proper integer type handling
- **Impact**: Custom TOSA passes may need updates to use the new `IntegerAttr::get()` pattern instead of `createConstOpFromZpVal`

### LLVM APInt API Changes
- **Relaxed parameter validation**: `setBits()` function now has more flexible bounds checking
- **Return type changes**: `abds()` and `abdu()` functions now return by value instead of const reference
- **Memory operations**: `ArrayRef::copy()` now uses `llvm::uninitialized_copy` instead of `std::uninitialized_copy`

## ✨ New Features

### Enhanced MLIR Affine Passes
- Added `createAffineParallelizePass()` for automatic parallelization of affine loops
- Added `createRaiseMemrefToAffine()` for lifting memref operations to affine form

### Improved Compiler Diagnostics
- Added compiler flags to suppress unnecessary virtual specifier warnings

## 📁 Modified Files
- `CMakeLists.txt` - Updated build configuration for new LLVM version
- `externals/llvm-project` - LLVM submodule update
- `test/CMakeLists.txt` - Test configuration updates

## 🔍 Migration Guide

**For MLIR DataFlowSolver users:**
```cpp
// Before
childAnalyses.back().get()->debugName

// After  
childAnalyses.back()->debugName
```

**For TOSA pass developers:**
```cpp
// Before
createConstOpFromZpVal<int32_t>(op, *maybeIZp, nestedBuilder.getIntegerType(inBitwidth), nestedBuilder)

// After
nestedBuilder.create<arith::ConstantOp>(loc, IntegerAttr::get(rewriter.getIntegerTy(inAttrBitwidth), *maybeIZp))
```

## ⚠️ Compatibility Notes

This is a **major upgrade** that includes breaking changes. Please review your code for:
- Direct usage of DataFlowSolver APIs
- Custom TOSA transformations
- Low-level APInt operations
- ArrayRef copy operations

The upgrade maintains backward compatibility where possible, but some manual intervention may be required for advanced use cases.