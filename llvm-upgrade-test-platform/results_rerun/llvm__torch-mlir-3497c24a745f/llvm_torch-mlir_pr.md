# Upgrade LLVM to eda3e96b401a

## Summary
This is a major LLVM upgrade from `d78ff5f6a9c1` to `eda3e96b401a`. The primary change involves the introduction of `LLVM_ABI` macro annotations across numerous ADT and Support API functions for improved ABI stability.

## Breaking Changes
The LLVM project has added `LLVM_ABI` macro annotations to many core APIs for ABI stability guarantees. This affects:

- **APFloat/IEEEFloat**: Constructors and methods now marked with `LLVM_ABI`
- **APInt**: Arithmetic and manipulation methods (`udiv`, `sdiv`, `urem`, `srem`, etc.) marked with `LLVM_ABI`
- **APSInt**: `Profile` method marked with `LLVM_ABI`
- **StringRef**: String search and manipulation methods (`find`, `rfind`, `find_first_of`) marked with `LLVM_ABI`
- **CommandLine**: Parser classes and functions marked with `LLVM_ABI`
- **BinaryStream**: Reader/writer classes marked with `LLVM_ABI`
- **General APIs**: `print()` and other common methods across ADT and Support libraries

## Changes Made
- Updated `CMakeLists.txt` and `test/CMakeLists.txt` for LLVM compatibility
- Updated bufferization transforms in `lib/Dialect/TMTensor/Transforms/Bufferize.cpp`
- Updated global slot inlining in `lib/Dialect/Torch/Transforms/InlineGlobalSlots.cpp`
- Updated RefBackend implementation in `lib/RefBackend/RefBackend.cpp`
- Updated test files to reflect API changes

## Migration Notes
These changes are primarily internal to LLVM and should not require significant changes to torch-mlir code. The `LLVM_ABI` annotations are transparent to callers and only affect binary compatibility guarantees.