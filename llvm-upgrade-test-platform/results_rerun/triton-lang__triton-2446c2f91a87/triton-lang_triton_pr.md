# LLVM Upgrade: ebf5d9ef7de2 → a992f29451b9

## Summary
This PR upgrades LLVM to commit a992f29451b9, incorporating several breaking API changes across MLIR and LLVM components.

## Breaking Changes

### MLIR DebugCounter API Refactoring
- **DebugCounter registration** now uses `CounterInfo` objects instead of returning unsigned IDs
  - Old: `DebugCounter::registerCounter(StringRef Name, StringRef Desc) -> unsigned`
  - New: `DebugCounter::registerCounter(CounterInfo *Info) -> void`
- **Debug counter macro** changed from static unsigned to static `CounterInfo` object
  - Affects: `LLVM_DEBUG_COUNTER_MACRO` and related debug counter APIs

### LLVM Container API Changes
- **SetVector::contains()** parameter type changed to `const_arg_type` for better const-correctness
- **MapVector** now provides `[[nodiscard]]` `keys()` and `values()` methods
- **Argument::getParamAlign()** deprecation notice updated

### LLVM Internal Changes
- `IntrusiveOperandsAllocMarker` constant updated from 4 to 5
- `DIVariable` bound type extended to include `DIDerivedType`

## Files Modified
- `cmake/llvm-hash.txt` - Updated LLVM commit hash
- `lib/Conversion/TritonToTritonGPU/RelayoutTritonGPU.cpp` - Adapted to API changes

## Migration Notes
Review changes in `RelayoutTritonGPU.cpp` for specific adaptations made to accommodate the new LLVM APIs, particularly around debug counter usage and container operations.