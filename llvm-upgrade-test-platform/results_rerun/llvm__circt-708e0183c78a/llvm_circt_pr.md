# LLVM Upgrade: 8f7dfc689c47 → 681ecae9133b

## Overview
This is a **major upgrade** to LLVM that introduces significant breaking changes to the IR instruction set and builder APIs. The primary change is the addition of a new `PtrToAddr` cast instruction, which shifts existing instruction opcodes and requires updates throughout the codebase.

## Breaking Changes

### 1. **New PtrToAddr Cast Instruction**
- A new `PtrToAddr` cast instruction has been added to the LLVM IR instruction set
- This shifts instruction opcodes: `LAST_CAST_INST` changes from 50 to 51
- **Impact:** Any code that relies on specific instruction opcode values or iterates over cast instructions needs updating

### 2. **PtrToAddrInst Class Addition**
- New `PtrToAddrInst` class added as a subclass of `CastInst`
- New `PtrToAddrOperator` interface introduced
- Includes methods: `getPointerOperand()`, `getPointerAddressSpace()`
- **Impact:** Code handling cast instructions may need to account for this new instruction type

### 3. **IRBuilder API Changes**
- `CreateLifetimeStart()` and `CreateLifetimeEnd()` signatures simplified
  - Old: `CreateLifetimeStart(Value *Ptr, ConstantInt *Size = nullptr)`
  - New: `CreateLifetimeStart(Value *Ptr)`
- New method: `CreatePtrToAddr(Value *V, const Twine &Name = "")`
- **Impact:** Update all lifetime intrinsic calls to remove size parameter

### 4. **Instruction Metadata API Changes**
- `Instruction::dropUBImplyingAttrsAndMetadata()` now accepts optional parameter
  - Old: `void dropUBImplyingAttrsAndMetadata()`
  - New: `void dropUBImplyingAttrsAndMetadata(ArrayRef<unsigned> Keep = {})`
- **Impact:** Calls remain compatible but can now selectively preserve attributes

### 5. **ConstantRange and Constants API Additions**
- New `ConstantRange::truncate()` method for range truncation operations
- New `Constants::getPtrToAddr()` static method for creating pointer-to-address constants
- **Impact:** These are additive changes; existing code unaffected unless using these new features

## Migration Guide
- Search for uses of `CreateLifetimeStart` and `CreateLifetimeEnd` and remove size arguments
- Update any instruction opcode comparisons or switch statements
- Add handling for `PtrToAddrInst` where appropriate in cast instruction visitors
- Consider using new `CreatePtrToAddr()` builder method for pointer-to-address conversions

## Files Modified
- `llvm` (submodule)