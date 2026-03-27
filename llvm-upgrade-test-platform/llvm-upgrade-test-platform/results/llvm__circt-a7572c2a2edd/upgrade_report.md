# LLVM Upgrade Report
**Date:** 2026-03-21 19:42 UTC
**Target LLVM:**  (4425b513f3f6)

## Results

| Repo | Status | Build | Test | Iterations |
|------|--------|-------|------|------------|
| llvm/circt | pass | PASS | PASS | 0 |

**Overall: 1/1 repos upgraded successfully.**

## Modified Files: llvm/circt

- `llvm`

*1 file(s) changed*

## Key Breaking Changes Detected

- **[llvm]** APFloat and APInt now require LLVM_ABI annotations on public methods
- **[llvm]** APFloat constructors and conversion methods now require LLVM_ABI annotations
- **[llvm]** APInt arithmetic operations now require LLVM_ABI annotations
- **[llvm]** ADT container classes now require LLVM_ABI annotations
- **[llvm]** PatternMatch match() methods now const-qualified
- **[llvm]** Value class use list handling changed for ConstantData
- **[llvm]** Value.def reordered constant value definitions
- **[llvm]** Module::getOrInsertGlobal now returns GlobalVariable instead of Constant
- **[llvm]** DataLayout::StructLayout changed from public to private inheritance
- **[llvm]** IRBuilder memory intrinsic methods removed TBAATag parameter
- **[llvm]** IntrinsicInst atomic memory classes removed; MemSetPatternIntrinsic renamed
- **[llvm]** Intrinsics.td vector type classes consolidated
- **[llvm]** DiagnosticInfo constructors now use LLVM_LIFETIME_BOUND for Twine parameters
- **[llvm]** DiagnosticInfoPGOProfile CodeRegion parameter changed from Value* to BasicBlock
- **[llvm]** DebugInfo::processVariable signature changed
- **[llvm]** Metadata bitfield types changed from bool to unsigned with LLVM_PREFERRED_TYPE
- **[llvm]** ModuleSummaryIndex bitfield types changed from bool to unsigned with LLVM_PREFERRED_TYPE
- **[llvm]** User bitfield types changed from bool to unsigned with LLVM_PREFERRED_TYPE
- **[llvm]** ImmutableSet bitfield types changed from bool to unsigned with LLVM_PREFERRED_TYPE
- **[llvm]** Use destructor made implicit
- **[llvm]** ConstantFolder and NoFolder anchor() methods removed
- **[llvm]** Operator classof() method removed for ConstantExpr
- **[llvm]** PassManagerImpl uses structured binding instead of std::tie
- **[llvm]** APInt abds() and abdu() return type changed from const APInt to APInt
- **[llvm]** APInt arithmetic helper functions now require LLVM_ABI
- **[llvm]** APInt slow case methods now require LLVM_ABI
- **[llvm]** APInt concatSlowCase() removed from public API
- **[llvm]** APInt static helper functions now require LLVM_ABI
- **[llvm]** APFloat friend functions now use LLVM_ABI_FRIEND
- **[llvm]** APFloat getExactLog2Abs() now marked LLVM_READONLY
- **[llvm]** APFloat dump() now marked LLVM_DUMP_METHOD
- **[llvm]** APFixedPoint methods now require LLVM_ABI
- **[llvm]** APFixedPoint getFromIntValue() and getFromFloatValue() signature changed
- **[llvm]** APSInt constructor now requires LLVM_ABI
- **[llvm]** BitmaskEnum operator! now explicitly defined
- **[llvm]** DAGDeltaAlgorithm and DeltaAlgorithm now require LLVM_ABI
- **[llvm]** DeltaTree methods now require LLVM_ABI
- **[llvm]** DynamicAPInt static_assert_layout() now requires LLVM_ABI
- **[llvm]** FloatingPointMode functions removed or changed
- **[llvm]** IntEqClasses methods now require LLVM_ABI
- **[llvm]** IntervalMap distribute() and related methods now require LLVM_ABI
- **[llvm]** RewriteBuffer methods now require LLVM_ABI
- **[llvm]** RewriteRope methods now require LLVM_ABI
- **[llvm]** SlowDynamicAPInt methods now require LLVM_ABI
- **[llvm]** SmallPtrSetImplBase methods now require LLVM_ABI
- **[llvm]** SmallVector mallocForGrow() and grow_pod() now require LLVM_ABI
- **[llvm]** Statistic functions now require LLVM_ABI
- **[llvm]** StringExtras functions now require LLVM_ABI
- **[llvm]** StringMapImpl methods now require LLVM_ABI
- **[mlir]** DataFlow analysis buildOperationEquivalentLatticeAnchor() return type changed
- **[mlir]** DataFlowFramework initializeEquivalentLatticeAnchor() return type changed
- **[mlir]** SliceAnalysis getBackwardSlice() now returns LogicalResult
- **[mlir]** LLVMCommon Pattern intrinsicRewrite() and getStridedElementPtr() signature changed
- **[mlir]** AMX dialect now uses interfaces instead of conversions
- **[mlir]** Affine Passes.td documentation updated
- **[mlir]** ArmSVE dialect documentation updated for unsigned matrix multiply

*Full analysis: see `analysis.md`*