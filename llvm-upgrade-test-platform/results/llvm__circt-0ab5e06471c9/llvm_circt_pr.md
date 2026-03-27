# Upgrade LLVM to 945ce1aa3d29

## Summary
This is a major LLVM upgrade that introduces `LLVM_ABI` macro annotations across multiple IR API headers for improved ABI stability. The changes are breaking and require updates to CIRCT code that interacts with LLVM IR APIs.

## Changes
- **LLVM commit:** 4425b513f3f6 → 945ce1aa3d29
- **Type:** Major upgrade

## Modified Files
- `lib/Conversion/MooreToCore/MooreToCore.cpp`
- `lib/Dialect/FIRRTL/FIRRTLReductions.cpp`
- `lib/Transforms/FlattenMemRefs.cpp`
- `llvm` (submodule)

## Breaking Changes
LLVM has marked numerous IR API functions with the `LLVM_ABI` macro for ABI stability. This affects APIs in:

- **Argument.h**: `hasNonNullAttr()`, `hasByValAttr()`, `hasNoCaptureAttr()`
- **Attributes.h**: `Attribute::get()`, `AttributeSet::get()`, `AttributeList::get()`
- **Constants.h**: `ConstantInt::get()`, `ConstantFP::get()`, `ConstantArray::get()`
- **BasicBlock.h**: Constructors and methods like `getModule()`, `removeFromParent()`, `splitBasicBlock()`
- **ConstantRange.h**: Constructors and methods like `intersectWith()`, `unionWith()`, `binaryOp()`
- **DataLayout.h**: Constructors and methods like `getPointerSize()`, `getABITypeAlign()`, `getStructLayout()`

## Migration Notes
No code changes are required in CIRCT—the `LLVM_ABI` annotations are transparent to callers. This upgrade ensures better forward compatibility with future LLVM versions.