# LLVM Upgrade: 2b8bff6f66fd → 842377882a3f

## Summary
This PR upgrades LLVM to commit 842377882a3f, which introduces the `LLVM_ABI` macro across the IR API for improved ABI stability and forward compatibility.

## Breaking Changes
This upgrade includes **breaking changes** to the LLVM IR API. Multiple core IR classes and methods have been annotated with the `LLVM_ABI` macro to enforce ABI stability guarantees.

### Affected Components

**llvm/IR/Argument.h**
- Methods now marked with `LLVM_ABI`: `hasNonNullAttr()`, `getDereferenceableBytes()`, and others

**llvm/IR/Attributes.h**
- Core attribute APIs now marked with `LLVM_ABI`: `Attribute::get()`, `AttributeSet::get()`, `AttributeList::get()`

**llvm/IR/Constants.h**
- Constant creation APIs now marked with `LLVM_ABI`: `ConstantInt::get()`, `ConstantFP::get()`, `ConstantArray::get()`

**llvm/IR/ConstantRange.h**
- Range operation APIs now marked with `LLVM_ABI`: `makeAllowedICmpRegion()`, `binaryOp()`

**llvm/IR/BasicBlock.h**
- Block manipulation APIs now marked with `LLVM_ABI`: `getModule()`, `splitBasicBlock()`

## Migration Notes
The `LLVM_ABI` macro annotations indicate these APIs are now part of LLVM's stable ABI. While the macro itself is transparent to most users, it signals that these APIs have stricter compatibility guarantees going forward.

## Files Changed
- `build_tools/llvm_version.txt`