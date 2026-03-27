# LLVM Upgrade Report
**Date:** 2026-03-22 09:56 UTC
**Target LLVM:**  (3c709802d31b)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| triton-lang/triton | build_fail | FAIL | N/A | 0 |

**Overall: 0/1 repos upgraded successfully.**

## Modified Files: triton-lang/triton

- `CMakeLists.txt`
- `cmake/llvm-hash.txt`
- `third_party/amd/lib/Analysis/RangeAnalysis.cpp`
- `third_party/nvidia/lib/TritonNVIDIAGPUToLLVM/TargetInfo.cpp`

*4 file(s) changed*

## Key Breaking Changes Detected

- **[llvm-ir]** BlockAddress operand layout changed from 2-operand to 1-operand with type parameter
- **[llvm-ir]** BlockAddress intrusive operand allocator marker changed from 2 to 1
- **[llvm-ir]** BlockAddress::getBasicBlock() now uses Op<0> instead of Op<1>
- **[llvm-ir]** DILocation constructor signature changed to include AtomGroup and AtomRank parameters
- **[llvm-ir]** DebugLoc now supports DebugLocKind enum for coverage tracking
- **[llvm-ir]** BasicBlock removed getBasicBlockBits() and setBasicBlockBits() methods
- **[llvm-ir]** BasicBlock removed BlockAddressRefCount bit field struct
- **[llvm-ir]** GlobalValue::getGUID() renamed to getGUIDAssumingExternalLinkage()
- **[llvm-ir]** Intrinsic::getAttributes() now requires FunctionType parameter
- **[llvm-ir]** InstVisitor removed visitMemSetInlineInst and visitMemCpyInlineInst
- **[llvm-ir]** IntrinsicInst removed AtomicMemIntrinsic, AtomicMemSetInst, AtomicMemTransferInst, AtomicMemCpyInst, AtomicMemMoveInst classes
- **[llvm-ir]** IntrinsicInst removed MemSetInlineInst and MemCpyInlineInst classes
- **[llvm-ir]** Type::isFirstClassType() changed from inline to declaration
- **[llvm-ir]** Module::dropTriviallyDeadConstantArrays() removed
- **[llvm-ir]** PatternMatch m_FMin/m_FMax renamed to m_FMinNum/m_FMaxNum with new m_FMinimum/m_FMaximum variants
- **[llvm-support]** Caching::CachedFileStream added commit() method and changed destructor
- **[llvm-support]** CommandLine setDefault() implementation simplified
- **[llvm-support]** InstructionCost::getValue() changed from optional to direct return
- **[llvm-support]** UnicodeCharRanges::contains() implementation changed
- **[llvm-support]** YAMLTraits mapOptionalWithContext() return type changed to void
- **[llvm-support]** YAMLTraits yamlizeMappingEnumInput() return type changed to bool
- **[llvm-adt]** AddressRanges changed from std::partition_point to llvm::partition_point
- **[llvm-adt]** Metadata HasDereference detection simplified
- **[llvm-adt]** ErrorOr compareThisIfSameType parameter names changed
- **[llvm-adt]** GenericLoopInfoImpl removed PreOrderWorklist member
- **[llvm-ir]** PassInstrumentation::isRequired() simplified
- **[llvm-ir]** PassManagerInternal::passIsRequiredImpl() simplified
- **[llvm-ir]** ModuleSummaryIndex changed GlobalValue::getGUID() to getGUIDAssumingExternalLinkage()
- **[mlir-analysis]** DenseAnalysis getLatticeFor() changed to virtual
- **[mlir-conversion]** FuncToEmitC conversion signature changed
- **[mlir-conversion]** MemRefToLLVM AllocLikeConversion header removed
- **[mlir-dialect-arith]** ArithBuilder constructor signature changed
- **[mlir-dialect-async]** Async passes moved to .td file definitions
- **[mlir-dialect-emitc]** EmitC.td removed Operation *def = operand.getDefiningOp() line
- **[mlir-dialect-func]** OneToNFuncConversions header removed
- **[mlir-dialect-llvmir]** LLVMIR FunctionCallUtils signatures changed to require OpBuilder parameter

*Full analysis: see `analysis.md`*