# Upgrade LLVM to 945ce1aa3d29

## Summary
This is a **major LLVM upgrade** from commit `4425b513f3f6` to `945ce1aa3d29`. The primary change involves the introduction of `LLVM_ABI` macro annotations across the LLVM IR API for improved ABI stability and compatibility.

## Changes Overview

### LLVM IR API Enhancements
LLVM has added `LLVM_ABI` macro annotations to numerous public methods across core IR classes to ensure stable ABI boundaries. This is a breaking change that affects how these classes are used and compiled.

**Affected Components:**
- `Attributes.h` - Attribute and AttributeSet methods
- `Argument` class - Methods like `hasNonNullAttr()`, `getDereferenceableBytes()`
- `BasicBlock` class - Methods like `getModule()`, `removeFromParent()`
- `Constant` class - Methods like `isNullValue()`, `getNullValue()`
- `ConstantRange` class - Methods like `isFullSet()`, `contains()`
- `Constants.h` - ConstantInt, ConstantFP factory methods
- `DataLayout` class - Methods like `getPointerSize()`, `getABIType()`

### CIRCT Updates
Updated the following CIRCT files to accommodate the LLVM API changes:
- `lib/Conversion/ArcToLLVM/LowerArcToLLVM.cpp`
- `lib/Conversion/MooreToCore/MooreToCore.cpp`
- `lib/Dialect/Arc/Transforms/ArcCanonicalizer.cpp`
- `lib/Dialect/FIRRTL/FIRRTLReductions.cpp`
- `lib/Dialect/FSM/FSMOps.cpp`
- `lib/Dialect/SystemC/SystemCOps.cpp`
- `lib/Reduce/Tester.cpp`
- `lib/Transforms/FlattenMemRefs.cpp`

## Migration Notes
- Code using the affected IR classes may need recompilation
- No functional changes expected, but ABI compatibility is now enforced
- Ensure all LLVM-dependent code is rebuilt with the new LLVM version