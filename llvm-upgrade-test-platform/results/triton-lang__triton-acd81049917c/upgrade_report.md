# LLVM Upgrade Report
**Date:** 2026-03-19 05:31 UTC
**Target LLVM:**  (49d5bb0ad0cb)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| triton-lang/triton | build_fail | FAIL | N/A | 0 |

**Overall: 0/1 repos upgraded successfully.**

## Modified Files: triton-lang/triton

- `cmake/llvm-hash.txt`
- `lib/Dialect/TritonGPU/IR/Ops.cpp`
- `lib/Dialect/TritonGPU/Transforms/WarpSpecialization/PartitionLoops.cpp`
- `third_party/amd/include/Analysis/RangeAnalysis.h`
- `third_party/amd/lib/Analysis/RangeAnalysis.cpp`
- `third_party/amd/lib/TritonAMDGPUToLLVM/MemoryOpToLLVM.cpp`
- `third_party/nvidia/lib/Dialect/NVWS/Transforms/LowerAref.cpp`

*7 file(s) changed*

## Key Breaking Changes Detected

- **[mlir]** Function/method removed: get_type
- **[mlir]** Function/method removed: llvm::ConstantInt::get
- **[mlir]** Function/method removed: std::back_inserter
- **[mlir]** Function signature changed: clEnumValN
- **[mlir]** Function signature changed: isDeclaration
- **[mlir]** Function signature changed: DenseI32ArrayAttr
- **[mlir]** Function signature changed: DenseI32ArrayAttr::get
- **[mlir]** Function signature changed: getOffsets
- **[mlir]** Function signature changed: getStrides
- **[mlir]** Function signature changed: getRes
- **[mlir]** Function signature changed: getData
- **[mlir]** Function signature changed: RegionSuccessor
- **[mlir]** Function signature changed: isParent
- **[mlir]** Function signature changed: RegionBranchPoint
- **[mlir]** Function signature changed: getSuccessorOperands
- **[mlir]** Function signature changed: IntegerValueRange
- **[mlir]** Function signature changed: InterfaceMethod
- **[llvm]** Function signature changed: llvm_unreachable
- **[llvm]** Function signature changed: Storage
- **[llvm]** Function signature changed: AddressRange
- **[llvm]** Function signature changed: ArrayRef
- **[llvm]** Function signature changed: Unsigned
- **[llvm]** Function signature changed: bitWidth
- **[llvm]** Function/method removed: llvm::make_range
- **[llvm]** Function signature changed: NextPowerOf2
- **[llvm]** Function signature changed: isEmpty
- **[llvm]** Function signature changed: inBounds
- **[llvm]** Function signature changed: takeVector
- **[llvm]** Function signature changed: getArrayRef
- **[llvm]** Function signature changed: getValue
- **[llvm]** Function signature changed: setValue
- **[llvm]** Function signature changed: StringSwitch
- **[llvm]** Function signature changed: ResultT
- **[llvm]** Function signature changed: isValid
- **[llvm]** Function signature changed: isRequired
- **[llvm]** Function signature changed: printLoop
- **[llvm]** Function signature changed: TargetLibraryInfoImpl
- **[llvm]** Function signature changed: disableAllFunctions
- **[llvm]** Function signature changed: CacheKey
- **[llvm]** Function signature changed: toString
- **[llvm]** Function signature changed: hash_combine_range
- **[llvm]** Function signature changed: const_iterator
- **[llvm]** Function signature changed: MemDesc
- **[llvm]** Function signature changed: MemoryTy
- **[llvm]** Function signature changed: equal_to
- **[llvm]** Function signature changed: Register
- **[llvm]** Function signature changed: Constraints
- **[llvm]** Function signature changed: llvm::append_range
- **[llvm]** Function signature changed: Message
- **[llvm]** Function signature changed: llvm::any_of

*Full analysis: see `analysis.md`*