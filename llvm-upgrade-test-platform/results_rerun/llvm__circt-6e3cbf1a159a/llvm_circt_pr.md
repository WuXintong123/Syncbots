# Upgrade LLVM to c6c2e21028ca

## Summary
This is a **major LLVM upgrade** from `f87109f018fa` to `c6c2e21028ca` that includes several breaking changes to LLVM IR APIs, particularly around debug location tracking, block addressing, and global value identification.

## Breaking Changes

### 1. BlockAddress API Refactoring
- **Change**: `BlockAddress` constructor now takes `Type*` instead of `Function*`
- **Impact**: Code creating `BlockAddress` instances must be updated to pass the appropriate type
- **Files affected**: Multiple conversion and transformation passes

### 2. BasicBlock Address Tracking Refactored
- **Change**: Address taken tracking moved from `BasicBlockBits` struct to bitfield methods
- **Old API**: Direct struct access via `getBasicBlockBits()` / `setBasicBlockBits()`
- **New API**: Use `setHasAddressTaken()` and related accessor methods
- **Impact**: Any code manipulating `BasicBlockBits` or `BlockAddressRefCount` requires updates

### 3. DILocation Constructor Extended
- **Change**: Added `AtomGroup` (uint64_t) and `AtomRank` (uint8_t) parameters
- **New signature**: `DILocation(unsigned Column, uint64_t AtomGroup, uint8_t AtomRank, ArrayRef<Metadata*> MDs, bool ImplicitCode)`
- **Impact**: All `DILocation` instantiations must provide the new parameters

### 4. DebugLoc Coverage Tracking
- **Change**: New `DebugLocKind` enum and `DILocAndCoverageTracking` structure
- **New methods**: `getKind()`, `getTemporary()`, `getUnknown()`, `getCompilerGenerated()`, `getDropped()`
- **Impact**: Debug location handling code may need refactoring for coverage tracking support

### 5. GlobalValue GUID Method Renamed
- **Change**: `GlobalValue::getGUID()` → `GlobalValue::getGUIDAssumingExternalLinkage()`
- **Impact**: All call sites must use the new method name to clarify external linkage assumption

## Files Modified
- Conversion passes: LoopScheduleToCalyx, SCFToCalyx
- Dialect transforms: AIG, Arc, Calyx, Handshake, Kanagawa
- Core utilities: Passes, MemoryBanking, GenericReductions
- Tools: hlstool, kanagawatool

## Migration Notes
- Review all `BlockAddress` instantiations and update constructor calls
- Update `BasicBlock` address tracking code to use new bitfield methods
- Add `AtomGroup` and `AtomRank` parameters to `DILocation` creations
- Replace `getGUID()` calls with `getGUIDAssumingExternalLinkage()`
- Test debug location handling with new coverage tracking features