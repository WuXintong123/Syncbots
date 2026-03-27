# LLVM Changelog Analysis
**From:** 8f264586d752
**To:** 125948a058dc

## Breaking Changes

- **[mlir]** RegionBranchOpInterface API changes for successor operand handling
  - Old: `getSuccessorRegions(RegionBranchPoint, SmallVectorImpl<RegionSuccessor>&)`
  - New: `getSuccessorRegions + getSuccessorOperands + getSuccessorOperandInputMapping`
  - Grep patterns: getSuccessorRegions, getSuccessorOperands, RegionBranchPoint, RegionSuccessor
- **[mlir]** DataFlow analysis framework renames ProgramPoint to include block/op tracking
  - Old: `ProgramPoint(const ProgramPoint &point) { this->point = point.getPoint(); }`
  - New: `ProgramPoint(const ProgramPoint &point) : block(point.getBlock()), point(point.getPoint()), op(point.getOperation()) {}`
  - Grep patterns: ProgramPoint, getBlock, getOperation
- **[mlir]** Affine dialect FoldMemRefAliasOps moved to separate pass
  - Old: `(integrated into main affine passes)`
  - New: `populateAffineFoldMemRefAliasOpPatterns(RewritePatternSet &patterns)`
  - Grep patterns: FoldMemRefAliasOps, populateAffineFoldMemRefAliasOpPatterns, Affine/Passes.h
- **[mlir]** MemRef utility functions return void instead of LogicalResult
  - Old: `LogicalResult resolveSourceIndicesExpandShape(SmallVectorImpl<Value> &sourceIndices, bool startsInbounds)`
  - New: `void resolveSourceIndicesExpandShape(Location loc, PatternRewriter &rewriter, SmallVectorImpl<Value> &sourceIndices, bool startsInbounds)`
  - Grep patterns: resolveSourceIndicesExpandShape, resolveSourceIndicesCollapseShape, MemRefUtils.h
- **[mlir]** MemRef utility functions return void instead of LogicalResult
  - Old: `LogicalResult resolveSourceIndicesCollapseShape(Location loc, PatternRewriter &rewriter, SmallVectorImpl<Value> &sourceIndices)`
  - New: `void resolveSourceIndicesCollapseShape(Location loc, PatternRewriter &rewriter, SmallVectorImpl<Value> &sourceIndices)`
  - Grep patterns: resolveSourceIndicesCollapseShape, MemRefUtils.h
- **[mlir]** AMDGPU dialect type conversion function renamed
  - Old: `populateCommonAMDGPUTypeAndAttributeConversions(TypeConverter &typeConverter)`
  - New: `namespace amdgpu { void populateCommonGPUTypeAndAttributeConversions(TypeConverter &typeConverter); }`
  - Grep patterns: populateCommonAMDGPUTypeAndAttributeConversions, populateCommonGPUTypeAndAttributeConversions, AMDGPUToROCDL.h
- **[mlir]** Conversion header reorganization for Arith and Math to APFloat
  - Old: `mlir/Conversion/ArithToAPFloat/ArithToAPFloat.h`
  - New: `mlir/Conversion/ArithAndMathToAPFloat/ArithToAPFloat.h + mlir/Conversion/ArithAndMathToAPFloat/MathToAPFloat.h`
  - Grep patterns: ArithToAPFloat, ArithAndMathToAPFloat, MathToAPFloat, Passes.h
- **[mlir]** LLVM Common pattern utilities moved to Pattern.h
  - Old: `isUnsupportedFloatingPointType in VectorPattern.h`
  - New: `isUnsupportedFloatingPointType + opHasUnsupportedFloatingPointTypes in Pattern.h`
  - Grep patterns: isUnsupportedFloatingPointType, opHasUnsupportedFloatingPointTypes, VectorPattern.h, Pattern.h
- **[mlir]** VectorConvertToLLVMPattern template parameter changes
  - Old: `class VectorConvertToLLVMPattern : public ConvertOpToLLVMPattern<SourceOp>`
  - New: `class VectorConvertToLLVMPattern : public ConvertOpToLLVMPattern<SourceOp, FailOnUnsupportedFP>`
  - Grep patterns: VectorConvertToLLVMPattern, ConvertOpToLLVMPattern, FailOnUnsupportedFP
- **[mlir]** Tensor dialect reassociation parameter type changed
  - Old: `SmallVector<ReassociationIndices> reassociation`
  - New: `ArrayRef<ReassociationIndices> reassociation`
  - Grep patterns: ReassociationIndices, TensorOps.td
- **[mlir]** TOSA ShapeOperator trait simplified
  - Old: `class TosaShapeOperator : public TraitBase<ConcreteType, TosaShapeOperator> { static LogicalResult verifyTrait(Operation *op) { ... } }`
  - New: `class TosaShapeOperator : public TraitBase<ConcreteType, TosaShapeOperator> {}`
  - Grep patterns: TosaShapeOperator, verifyTrait, TosaOps.h
- **[mlir]** XeGPU utilities refactored for layout management
  - Old: `getLayoutName, getDistributeLayoutAttrOfType, setDistributeLayoutAttrs`
  - New: `getTemporaryLayoutName, getTemporaryLayout, setTemporaryLayout, recoverTemporaryLayouts`
  - Grep patterns: getTemporaryLayoutName, getTemporaryLayout, setTemporaryLayout, recoverTemporaryLayouts, XeGPUUtils.h
- **[mlir]** SPIRV type cast operations use mlir::cast instead of llvm::cast
  - Old: `operator ShapedType() const { return llvm::cast<ShapedType>(*this); }`
  - New: `operator ShapedType() const { return cast<ShapedType>(*this); }`
  - Grep patterns: llvm::cast, cast<ShapedType>, SPIRVTypes.h
- **[mlir]** OpImplementation printer methods have default implementations
  - Old: `virtual void printNewline() = 0; virtual void increaseIndent() = 0; virtual void decreaseIndent() = 0`
  - New: `virtual void printNewline(); virtual void increaseIndent(); virtual void decreaseIndent()`
  - Grep patterns: printNewline, increaseIndent, decreaseIndent, OpImplementation.h
- **[mlir]** NVVM intrinsic lowering ops refactored with base classes
  - Old: `Individual getIntrinsicIDAndArgs implementations in each op`
  - New: `class NVVM_IntrinsicLoweringOp, class NVVM_VoidIntrinsicOp, class NVVM_SingleResultIntrinsicOp with shared getIntrinsicIDAndArgs`
  - Grep patterns: NVVM_IntrinsicLoweringOp, NVVM_VoidIntrinsicOp, NVVM_SingleResultIntrinsicOp, NVVMOps.td
- **[mlir]** NVVM intrinsics renamed from PureIntrinsic to NVVMPureIntrinsic
  - Old: `class PureIntrinsic<list<LLVMType> ret_types, ...>`
  - New: `class NVVMPureIntrinsic<list<LLVMType> ret_types, ...>`
  - Grep patterns: PureIntrinsic, NVVMPureIntrinsic, IntrinsicsNVVM.td
- **[mlir]** NVVM PTXReadSRegIntrinsicNB_r32 adds name parameter
  - Old: `class PTXReadSRegIntrinsicNB_r32<list<IntrinsicProperty> properties = []>`
  - New: `class PTXReadSRegIntrinsicNB_r32<list<IntrinsicProperty> properties = [], string name = "">`
  - Grep patterns: PTXReadSRegIntrinsicNB_r32, IntrinsicsNVVM.td
- **[mlir]** AMDGPU intrinsics changed from DefaultAttrsIntrinsic to PureIntrinsic
  - Old: `def int_amdgcn_class : DefaultAttrsIntrinsic<...>`
  - New: `def int_amdgcn_class : PureIntrinsic<...>`
  - Grep patterns: PureIntrinsic, DefaultAttrsIntrinsic, IntrinsicsAMDGPU.td
- **[mlir]** AMDGPU conversion scale intrinsics changed to PureIntrinsic
  - Old: `class AMDGPUCvtScaleF32Intrinsic : DefaultAttrsIntrinsic<...>`
  - New: `class AMDGPUCvtScaleF32Intrinsic : PureIntrinsic<...>`
  - Grep patterns: AMDGPUCvtScale, PureIntrinsic, DefaultAttrsIntrinsic, IntrinsicsAMDGPU.td
- **[llvm]** IR Constants getSigned methods add ImplicitTrunc parameter
  - Old: `static ConstantInt *getSigned(IntegerType *Ty, int64_t V); static Constant *getSigned(Type *Ty, int64_t V)`
  - New: `static ConstantInt *getSigned(IntegerType *Ty, int64_t V, bool ImplicitTrunc = true); static Constant *getSigned(Type *Ty, int64_t V, bool ImplicitTrunc = true)`
  - Grep patterns: getSigned, ImplicitTrunc, Constants.h
- **[llvm]** IR Constants operator new/delete use global operators
  - Old: `void *operator new(size_t S) { return User::operator new(S, AllocMarker); } void operator delete(void *Ptr) { User::operator delete(Ptr); }`
  - New: `void *operator new(size_t S) { return ::operator new(S); } void operator delete(void *Ptr) { ::operator delete(Ptr); }`
  - Grep patterns: operator new, operator delete, AllocMarker, Constants.h
- **[llvm]** Support Registry classes made template-aware
  - Old: `class SimpleRegistryEntry { ... }; class Registry { ... }`
  - New: `template <typename T> class SimpleRegistryEntry { ... }; template <typename T> class Registry { ... }; template <typename V> class Add { ... }`
  - Grep patterns: SimpleRegistryEntry, Registry, template, Registry.h
- **[llvm]** ADT Bitset operator< formatting change
  - Old: `bool operator < (const Bitset &Other) const`
  - New: `bool operator<(const Bitset &Other) const`
  - Grep patterns: operator<, Bitset.h
- **[llvm]** ADT FoldingSet class moved inside namespace
  - Old: `class FoldingSetBase { ... }`
  - New: `class FoldingSetBase { ... } (indentation/formatting change)`
  - Grep patterns: FoldingSetBase, FoldingSet.h
- **[llvm]** ADT ScopeExit make_scope_exit deprecated in favor of constructor
  - Old: `auto make_scope_exit(Callable &&F) { ... }`
  - New: `LLVM_DEPRECATED("Prefer calling the constructor of llvm::scope_exit directly.", "scope_exit") auto make_scope_exit(Callable &&F)`
  - Grep patterns: make_scope_exit, scope_exit, ScopeExit.h
- **[llvm]** ADT StringExtras removes StrInStrNoCase declaration
  - Old: `LLVM_ABI StringRef::size_type StrInStrNoCase(StringRef s1, StringRef s2)`
  - New: `(function removed from header)`
  - Grep patterns: StrInStrNoCase, StringExtras.h
- **[cmake]** FindGRPC preserves PACKAGE_VERSION across gRPC find_package
  - Old: `find_package(gRPC CONFIG HINTS ${GRPC_INSTALL_PATH})`
  - New: `set(PACKAGE_VERSION_PREV "${PACKAGE_VERSION}"); find_package(gRPC CONFIG HINTS ${GRPC_INSTALL_PATH}); set(PACKAGE_VERSION "${PACKAGE_VERSION_PREV}")`
  - Grep patterns: PACKAGE_VERSION_PREV, FindGRPC.cmake
- **[cmake]** AddLLVM refactored compile flags handling
  - Old: `get_property(sources TARGET ${name} PROPERTY SOURCES); list(APPEND LLVM_COMPILE_CFLAGS " ${LLVM_COMPILE_FLAGS}")`
  - New: `set(LLVM_COMPILE_CXXFLAGS ""); list(APPEND LLVM_COMPILE_CXXFLAGS ...)`
  - Grep patterns: LLVM_COMPILE_CXXFLAGS, LLVM_COMPILE_CFLAGS, AddLLVM.cmake
- **[cmake]** AddMLIRPython nanobind stubgen path handling improved
  - Old: `if(EXISTS ${nanobind_DIR}/../src/stubgen.py); elseif(EXISTS ${nanobind_DIR}/../stubgen.py); elseif(EXISTS ${nanobind_SOURCE_DIR}/src/stubgen.py)`
  - New: `(same logic with improved comments for distro vs git source)`
  - Grep patterns: stubgen.py, nanobind_DIR, nanobind_SOURCE_DIR, AddMLIRPython.cmake
- **[cmake]** declare_mlir_python_extension removes PYTHON_BINDINGS_LIBRARY parameter
  - Old: `declare_mlir_python_extension(..., PYTHON_BINDINGS_LIBRARY "pybind11")`
  - New: `declare_mlir_python_extension(...) (parameter removed, defaults to pybind11)`
  - Grep patterns: PYTHON_BINDINGS_LIBRARY, declare_mlir_python_extension, AddMLIRPython.cmake

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: RegionBranchOpInterface API changes for successor operand handling
OLD_API: getSuccessorRegions(RegionBranchPoint, SmallVectorImpl<RegionSuccessor>&)
NEW_API: getSuccessorRegions + getSuccessorOperands + getSuccessorOperandInputMapping
GREP_PATTERNS: getSuccessorRegions, getSuccessorOperands, RegionBranchPoint, RegionSuccessor
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: DataFlow analysis framework renames ProgramPoint to include block/op tracking
OLD_API: ProgramPoint(const ProgramPoint &point) { this->point = point.getPoint(); }
NEW_API: ProgramPoint(const ProgramPoint &point) : block(point.getBlock()), point(point.getPoint()), op(point.getOperation()) {}
GREP_PATTERNS: ProgramPoint, getBlock, getOperation
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SparseAnalysis adds visitNonControlFlowArguments virtual method
OLD_API: SparseAnalysis (without visitNonControlFlowArguments)
NEW_API: virtual void visitNonControlFlowArguments(RegionSuccessor &successor, ArrayRef<BlockArgument> arguments) = 0
GREP_PATTERNS: visitNonControlFlowArguments, SparseAnalysis, LivenessAnalysis
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LivenessAnalysis implements new visitNonControlFlowArguments method
OLD_API: LivenessAnalysis (without visitNonControlFlowArguments override)
NEW_API: void visitNonControlFlowArguments(RegionSuccessor &successor, ArrayRef<BlockArgument> arguments) override
GREP_PATTERNS: LivenessAnalysis, visitNonControlFlowArguments
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Affine dialect FoldMemRefAliasOps moved to separate pass
OLD_API: (integrated into main affine passes)
NEW_API: populateAffineFoldMemRefAliasOpPatterns(RewritePatternSet &patterns)
GREP_PATTERNS: FoldMemRefAliasOps, populateAffineFoldMemRefAliasOpPatterns, Affine/Passes.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRef utility functions return void instead of LogicalResult
OLD_API: LogicalResult resolveSourceIndicesExpandShape(SmallVectorImpl<Value> &sourceIndices, bool startsInbounds)
NEW_API: void resolveSourceIndicesExpandShape(Location loc, PatternRewriter &rewriter, SmallVectorImpl<Value> &sourceIndices, bool startsInbounds)
GREP_PATTERNS: resolveSourceIndicesExpandShape, resolveSourceIndicesCollapseShape, MemRefUtils.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRef utility functions return void instead of LogicalResult
OLD_API: LogicalResult resolveSourceIndicesCollapseShape(Location loc, PatternRewriter &rewriter, SmallVectorImpl<Value> &sourceIndices)
NEW_API: void resolveSourceIndicesCollapseShape(Location loc, PatternRewriter &rewriter, SmallVectorImpl<Value> &sourceIndices)
GREP_PATTERNS: resolveSourceIndicesCollapseShape, MemRefUtils.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU dialect type conversion function renamed
OLD_API: populateCommonAMDGPUTypeAndAttributeConversions(TypeConverter &typeConverter)
NEW_API: namespace amdgpu { void populateCommonGPUTypeAndAttributeConversions(TypeConverter &typeConverter); }
GREP_PATTERNS: populateCommonAMDGPUTypeAndAttributeConversions, populateCommonGPUTypeAndAttributeConversions, AMDGPUToROCDL.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVGPU dialect type conversion function added
OLD_API: (no common type conversion function)
NEW_API: namespace nvgpu { void populateCommonGPUTypeAndAttributeConversions(TypeConverter &typeConverter); }
GREP_PATTERNS: populateCommonGPUTypeAndAttributeConversions, NVGPUToNVVM.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Conversion header reorganization for Arith and Math to APFloat
OLD_API: mlir/Conversion/ArithToAPFloat/ArithToAPFloat.h
NEW_API: mlir/Conversion/ArithAndMathToAPFloat/ArithToAPFloat.h + mlir/Conversion/ArithAndMathToAPFloat/MathToAPFloat.h
GREP_PATTERNS: ArithToAPFloat, ArithAndMathToAPFloat, MathToAPFloat, Passes.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM Common pattern utilities moved to Pattern.h
OLD_API: isUnsupportedFloatingPointType in VectorPattern.h
NEW_API: isUnsupportedFloatingPointType + opHasUnsupportedFloatingPointTypes in Pattern.h
GREP_PATTERNS: isUnsupportedFloatingPointType, opHasUnsupportedFloatingPointTypes, VectorPattern.h, Pattern.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: VectorConvertToLLVMPattern template parameter changes
OLD_API: class VectorConvertToLLVMPattern : public ConvertOpToLLVMPattern<SourceOp>
NEW_API: class VectorConvertToLLVMPattern : public ConvertOpToLLVMPattern<SourceOp, FailOnUnsupportedFP>
GREP_PATTERNS: VectorConvertToLLVMPattern, ConvertOpToLLVMPattern, FailOnUnsupportedFP
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Linalg transform utilities add collapse/expand function types
OLD_API: (no CollapseFnTy/ExpandFnTy types)
NEW_API: using CollapseFnTy = std::function<FailureOr<Value>(RewriterBase &, Location, Value, ArrayRef<int64_t>, ArrayRef<ReassociationIndices>, const ControlDropUnitDims &)>
GREP_PATTERNS: CollapseFnTy, ExpandFnTy, collapseValue, expandValue, Transforms.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tensor dialect reassociation parameter type changed
OLD_API: SmallVector<ReassociationIndices> reassociation
NEW_API: ArrayRef<ReassociationIndices> reassociation
GREP_PATTERNS: ReassociationIndices, TensorOps.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA ShapeOperator trait simplified
OLD_API: class TosaShapeOperator : public TraitBase<ConcreteType, TosaShapeOperator> { static LogicalResult verifyTrait(Operation *op) { ... } }
NEW_API: class TosaShapeOperator : public TraitBase<ConcreteType, TosaShapeOperator> {}
GREP_PATTERNS: TosaShapeOperator, verifyTrait, TosaOps.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TOSA narrow F64 to F32 pass added
OLD_API: (no TosaNarrowF64ToF32Pass)
NEW_API: def TosaNarrowF64ToF32Pass : Pass<"tosa-narrow-f64-to-f32", "func::FuncOp">
GREP_PATTERNS: TosaNarrowF64ToF32Pass, tosa-narrow-f64-to-f32, Passes.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Dialect utilities add zero float checking functions
OLD_API: (no isZeroFloat/isZeroIntegerOrFloat)
NEW_API: bool isZeroFloat(OpFoldResult v); bool isZeroIntegerOrFloat(OpFoldResult v)
GREP_PATTERNS: isZeroFloat, isZeroIntegerOrFloat, StaticValueUtils.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: X86Vector dialect adds BF16 to FMA pattern population
OLD_API: (no populateVectorContractBF16ToFMAPatterns)
NEW_API: void populateVectorContractBF16ToFMAPatterns(RewritePatternSet &patterns)
GREP_PATTERNS: populateVectorContractBF16ToFMAPatterns, X86Vector, Transforms.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: X86Vector utilities header added
OLD_API: (no X86VectorUtils.h)
NEW_API: mlir/Dialect/X86Vector/Utils/X86VectorUtils.h with isInVnniLayout function
GREP_PATTERNS: X86VectorUtils.h, isInVnniLayout
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU dialect adds OpInterface generation
OLD_API: (no XeGPUOpInterface)
NEW_API: mlir_tablegen(XeGPUOpInterface.h.inc -gen-op-interface-decls) + #include in XeGPU.h
GREP_PATTERNS: XeGPUOpInterface, XeGPUOps.td, CMakeLists.txt
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU operations add anchor layout accessors
OLD_API: (no getAnchorLayout/setAnchorLayout methods)
NEW_API: xegpu::DistributeLayoutAttr getAnchorLayout(); void setAnchorLayout(xegpu::DistributeLayoutAttr anchorLayout)
GREP_PATTERNS: getAnchorLayout, setAnchorLayout, XeGPUOps.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU utilities refactored for layout management
OLD_API: getLayoutName, getDistributeLayoutAttrOfType, setDistributeLayoutAttrs
NEW_API: getTemporaryLayoutName, getTemporaryLayout, setTemporaryLayout, recoverTemporaryLayouts
GREP_PATTERNS: getTemporaryLayoutName, getTemporaryLayout, setTemporaryLayout, recoverTemporaryLayouts, XeGPUUtils.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC utilities header added for loop conversion
OLD_API: (no OpenACCUtilsLoop.h)
NEW_API: mlir/Dialect/OpenACC/OpenACCUtilsLoop.h with convertACCLoopToSCFFor, convertACCLoopToSCFParallel
GREP_PATTERNS: OpenACCUtilsLoop.h, convertACCLoopToSCFFor, convertACCLoopToSCFParallel
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC specialization patterns header added
OLD_API: (no ACCSpecializePatterns.h)
NEW_API: mlir/Dialect/OpenACC/Transforms/ACCSpecializePatterns.h with pattern classes
GREP_PATTERNS: ACCSpecializePatterns.h, ACCOpReplaceWithVarConversion, ACCOpEraseConversion
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenACC passes header updated with new pattern population functions
OLD_API: (no populateACCSpecializeForDevicePatterns, populateACCOrphanToHostPatterns, populateACCHostFallbackPatterns)
NEW_API: void populateACCSpecializeForDevicePatterns(RewritePatternSet &patterns); void populateACCOrphanToHostPatterns(RewritePatternSet &patterns, bool enableLoopConversion = true); void populateACCHostFallbackPatterns(RewritePatternSet &patterns, bool enableLoopConversion = true)
GREP_PATTERNS: populateACCSpecializeForDevicePatterns, populateACCOrphanToHostPatterns, populateACCHostFallbackPatterns, Passes.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV type cast operations use mlir::cast instead of llvm::cast
OLD_API: operator ShapedType() const { return llvm::cast<ShapedType>(*this); }
NEW_API: operator ShapedType() const { return cast<ShapedType>(*this); }
GREP_PATTERNS: llvm::cast, cast<ShapedType>, SPIRVTypes.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR Block adds computeBlockNumber method
OLD_API: (no computeBlockNumber method)
NEW_API: unsigned computeBlockNumber()
GREP_PATTERNS: computeBlockNumber, Block.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR CommonTypeConstraints adds vector length predicates
OLD_API: (no IsVectorOfMinLengthPred, IsVectorOfMaxLengthPred)
NEW_API: class IsVectorOfMinLengthPred<int minLength>; class IsVectorOfMaxLengthPred<int maxLength>; class VectorOfMinLength<int minLength>; class VectorOfMaxLength<int maxLength>; class VectorOfMinMaxLengthAndType<int minLength, int maxLength, ...>
GREP_PATTERNS: IsVectorOfMinLengthPred, IsVectorOfMaxLengthPred, VectorOfMinLength, VectorOfMaxLength, CommonTypeConstraints.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IR EnumAttr adds DefaultValuedEnumAttr class
OLD_API: (no DefaultValuedEnumAttr)
NEW_API: class DefaultValuedEnumAttr<EnumAttrInfo attr, EnumCase case> : DefaultValuedAttr<attr, attr.cppType # "::" # case.symbol>
GREP_PATTERNS: DefaultValuedEnumAttr, EnumAttr.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpImplementation printer methods have default implementations
OLD_API: virtual void printNewline() = 0; virtual void increaseIndent() = 0; virtual void decreaseIndent() = 0
NEW_API: virtual void printNewline(); virtual void increaseIndent(); virtual void decreaseIndent()
GREP_PATTERNS: printNewline, increaseIndent, decreaseIndent, OpImplementation.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: PatternMatch adds eraseOpResults convenience helper
OLD_API: (no eraseOpResults function)
NEW_API: Operation *eraseOpResults(Operation *op, const BitVector &eraseIndices)
GREP_PATTERNS: eraseOpResults, PatternMatch.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ControlFlowInterfaces adds RegionBranchSuccessorMapping type alias
OLD_API: (no RegionBranchSuccessorMapping)
NEW_API: using RegionBranchSuccessor Mapping = DenseMap<OpOperand *, SmallVector<Value>>
GREP_PATTERNS: RegionBranchSuccessorMapping, ControlFlowInterfaces.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ControlFlowInterfaces adds new successor operand methods
OLD_API: (no getSuccessorOperands, getSuccessorOperandInputMapping, getAllRegionBranchPoints)
NEW_API: ::mlir::OperandRange getSuccessorOperands(::mlir::RegionBranchPoint src, ::mlir::RegionSuccessor dest); void getSuccessorOperandInputMapping(::mlir::RegionBranchPoint src, ::mlir::RegionSuccessor dest, ::llvm::SmallVectorImpl<unsigned> &operandMapping); ::llvm::SmallVector<::mlir::RegionBranchPoint> getAllRegionBranchPoints()
GREP_PATTERNS: getSuccessorOperands, getSuccessorOperandInputMapping, getAllRegionBranchPoints, ControlFlowInterfaces.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Func dialect utilities add function declaration creation helpers
OLD_API: (no createFnDecl, lookupOrCreateFnDecl)
NEW_API: FuncOp createFnDecl(OpBuilder &b, SymbolOpInterface symTable, StringRef name, FunctionType funcT, bool setPrivate, FailureOr<FuncOp> lookupOrCreateFnDecl(OpBuilder &b, SymbolOpInterface symTable, StringRef name, FunctionType funcT, Type resultType = {})
GREP_PATTERNS: createFnDecl, lookupOrCreateFnDecl, Utils.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM intrinsic lowering ops refactored with base classes
OLD_API: Individual getIntrinsicIDAndArgs implementations in each op
NEW_API: class NVVM_IntrinsicLoweringOp, class NVVM_VoidIntrinsicOp, class NVVM_SingleResultIntrinsicOp with shared getIntrinsicIDAndArgs
GREP_PATTERNS: NVVM_IntrinsicLoweringOp, NVVM_VoidIntrinsicOp, NVVM_SingleResultIntrinsicOp, NVVMOps.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM intrinsic utilities add tensormap enum types
OLD_API: (no TensormapElemType, TensormapInterleaveLayout, etc.)
NEW_API: enum class TensormapElemType; enum class TensormapInterleaveLayout; enum class TensormapSwizzleMode; enum class TensormapSwizzleAtomicity; enum class TensormapFillMode with print functions
GREP_PATTERNS: TensormapElemType, TensormapInterleaveLayout, TensormapSwizzleMode, TensormapSwizzleAtomicity, TensormapFillMode, NVVMIntrinsicUtils.h
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM intrinsics renamed from PureIntrinsic to NVVMPureIntrinsic
OLD_API: class PureIntrinsic<list<LLVMType> ret_types, ...>
NEW_API: class NVVMPureIntrinsic<list<LLVMType> ret_types, ...>
GREP_PATTERNS: PureIntrinsic, NVVMPureIntrinsic, IntrinsicsNVVM.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM barrier intrinsics add multiclass BarrierCTAIntrinsic
OLD_API: (no BarrierCTAIntrinsic multiclass)
NEW_API: multiclass BarrierCTAIntrinsic<list<LLVMType> ret_types = [], ...>
GREP_PATTERNS: BarrierCTAIntrinsic, IntrinsicsNVVM.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM PTXReadSRegIntrinsicNB_r32 adds name parameter
OLD_API: class PTXReadSRegIntrinsicNB_r32<list<IntrinsicProperty> properties = []>
NEW_API: class PTXReadSRegIntrinsicNB_r32<list<IntrinsicProperty> properties = [], string name = "">
GREP_PATTERNS: PTXReadSRegIntrinsicNB_r32, IntrinsicsNVVM.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU intrinsics changed from DefaultAttrsIntrinsic to PureIntrinsic
OLD_API: def int_amdgcn_class : DefaultAttrsIntrinsic<...>
NEW_API: def int_amdgcn_class : PureIntrinsic<...>
GREP_PATTERNS: PureIntrinsic, DefaultAttrsIntrinsic, IntrinsicsAMDGPU.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AMDGPU conversion scale intrinsics changed to PureIntrinsic
OLD_API: class AMDGPUCvtScaleF32Intrinsic : DefaultAttrsIntrinsic<...>
NEW_API: class AMDGPUCvtScaleF32Intrinsic : PureIntrinsic<...>
GREP_PATTERNS: AMDGPUCvtScale, PureIntrinsic, DefaultAttrsIntrinsic, IntrinsicsAMDGPU.td
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ARM MVE intrinsics add new class definitions
OLD_API: (no MVESimpleUnary, MVE_cmp classes)
NEW_API: class MVESimpleUnary: DefaultAttrsIntrinsic<[llvm_anyvector_ty], [llvm_anyvector_ty, llvm_i32_ty]>; class MVE_cmp : DefaultAttrsIntrinsic<[llvm_anyvector_ty], [llvm_anyvector_ty, llvm_anyvector_ty, llvm_i32_ty]>
GREP_PATTERNS: MVESimpleUnary, MVE_cmp, IntrinsicsARM.td
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IR Constants getSigned methods add ImplicitTrunc parameter
OLD_API: static ConstantInt *getSigned(IntegerType *Ty, int64_t V); static Constant *getSigned(Type *Ty, int64_t V)
NEW_API: static ConstantInt *getSigned(IntegerType *Ty, int64_t V, bool ImplicitTrunc = true); static Constant *getSigned(Type *Ty, int64_t V, bool ImplicitTrunc = true)
GREP_PATTERNS: getSigned, ImplicitTrunc, Constants.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IR Constants operator new/delete use global operators
OLD_API: void *operator new(size_t S) { return User::operator new(S, AllocMarker); } void operator delete(void *Ptr) { User::operator delete(Ptr); }
NEW_API: void *operator new(size_t S) { return ::operator new(S); } void operator delete(void *Ptr) { ::operator delete(Ptr); }
GREP_PATTERNS: operator new, operator delete, AllocMarker, Constants.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IR IRBuilder adds CreateSelectFMFWithUnknownProfile method
OLD_API: (no CreateSelectFMFWithUnknownProfile)
NEW_API: LLVM_ABI Value *CreateSelectFMFWithUnknownProfile(Value *C, Value *True, Value *False, StringRef PassName, ...)
GREP_PATTERNS: CreateSelectFMFWithUnknownProfile, IRBuilder.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IR Instruction adds isCommutableOperand method
OLD_API: (no isCommutableOperand method)
NEW_API: LLVM_ABI bool isCommutableOperand(unsigned Op) const LLVM_READONLY
GREP_PATTERNS: isCommutableOperand, Instruction.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IR IntrinsicInst adds isCommutableOperand and NumCommutativeOps
OLD_API: (no isCommutableOperand, NumCommutativeOps)
NEW_API: bool isCommutableOperand(unsigned Op) const; constexpr unsigned NumCommutativeOps = 2
GREP_PATTERNS: isCommutableOperand, NumCommutativeOps, IntrinsicInst.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IR Intrinsics adds PureIntrinsic class
OLD_API: (no PureIntrinsic class)
NEW_API: class PureIntrinsic<list<LLVMType> ret_types, list<LLVMType> param_types, list<IntrinsicProperty> properties = []>
GREP_PATTERNS: PureIntrinsic, Intrinsics.td
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IR MatrixBuilder adds row/column major index creation methods
OLD_API: (no CreateColumnMajorIndex, CreateRowMajorIndex)
NEW_API: Value *CreateColumnMajorIndex(Value *RowIdx, Value *ColumnIdx, Value *NumRowsV, Twine const &Name); Value *CreateRowMajorIndex(Value *RowIdx, Value *ColumnIdx, Value *NumColsV, Twine const &Name)
GREP_PATTERNS: CreateColumnMajorIndex, CreateRowMajorIndex, MatrixBuilder.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Support KnownFPClass adds canonicalize and exp static methods
OLD_API: (no canonicalize, exp methods)
NEW_API: LLVM_ABI static KnownFPClass canonicalize(const KnownFPClass &Src, ...); LLVM_ABI static KnownFPClass exp(const KnownFPClass &Src)
GREP_PATTERNS: canonicalize, exp, KnownFPClass.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Support Registry classes made template-aware
OLD_API: class SimpleRegistryEntry { ... }; class Registry { ... }
NEW_API: template <typename T> class SimpleRegistryEntry { ... }; template <typename T> class Registry { ... }; template <typename V> class Add { ... }
GREP_PATTERNS: SimpleRegistryEntry, Registry, template, Registry.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ADT Bitset operator< formatting change
OLD_API: bool operator < (const Bitset &Other) const
NEW_API: bool operator<(const Bitset &Other) const
GREP_PATTERNS: operator<, Bitset.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ADT FoldingSet class moved inside namespace
OLD_API: class FoldingSetBase { ... }
NEW_API: class FoldingSetBase { ... } (indentation/formatting change)
GREP_PATTERNS: FoldingSetBase, FoldingSet.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ADT STLExtras adds range-based search and adjacent_find
OLD_API: (no range-based search/adjacent_find)
NEW_API: template <typename R1, typename R2> auto search(R1 &&Range1, R2 &&Range2); auto search(R1 &&Range1, R2 &&Range2, BinaryPredicate P); template <typename R> auto adjacent_find(R &&Range); auto adjacent_find(R &&Range, BinaryPredicate P)
GREP_PATTERNS: search, adjacent_find, STLExtras.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ADT ScopeExit make_scope_exit deprecated in favor of constructor
OLD_API: auto make_scope_exit(Callable &&F) { ... }
NEW_API: LLVM_DEPRECATED("Prefer calling the constructor of llvm::scope_exit directly.", "scope_exit") auto make_scope_exit(Callable &&F)
GREP_PATTERNS: make_scope_exit, scope_exit, ScopeExit.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ADT StringExtras removes StrInStrNoCase declaration
OLD_API: LLVM_ABI StringRef::size_type StrInStrNoCase(StringRef s1, StringRef s2)
NEW_API: (function removed from header)
GREP_PATTERNS: StrInStrNoCase, StringExtras.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ADT StringRef adds consume_front method
OLD_API: (no consume_front method)
NEW_API: bool consume_front(char Prefix)
GREP_PATTERNS: consume_front, StringRef.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ADT TypeSwitch adds LogicalResult support
OLD_API: (no LogicalResult support in Default)
NEW_API: #include "llvm/Support/LogicalResult.h"; std::enable_if_t<std::is_constructible_v<ArgT, LogicalResult> && !std::is_same_v<ArgT, LogicalResult>> [[nodiscard]] ResultT Default(LogicalResult result)
GREP_PATTERNS: TypeSwitch, LogicalResult, Default, TypeSwitch.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ADT iterator adds random access template parameter
OLD_API: (no Enabled template parameter)
NEW_API: template <bool Enabled = BaseT::IsRandomAccess, ...>
GREP_PATTERNS: IsRandomAccess, iterator.h
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IR PassManager includes StringExtras for ListSeparator
OLD_API: #include "llvm/ADT/StringExtras.h" (not present)
NEW_API: #include "llvm/ADT/StringExtras.h"; ListSeparator LS(",")
GREP_PATTERNS: ListSeparator, PassManager.h, StringExtras.h
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: FindGRPC preserves PACKAGE_VERSION across gRPC find_package
OLD_API: find_package(gRPC CONFIG HINTS ${GRPC_INSTALL_PATH})
NEW_API: set(PACKAGE_VERSION_PREV "${PACKAGE_VERSION}"); find_package(gRPC CONFIG HINTS ${GRPC_INSTALL_PATH}); set(PACKAGE_VERSION "${PACKAGE_VERSION_PREV}")
GREP_PATTERNS: PACKAGE_VERSION_PREV, FindGRPC.cmake
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: AddLLVM refactored compile flags handling
OLD_API: get_property(sources TARGET ${name} PROPERTY SOURCES); list(APPEND LLVM_COMPILE_CFLAGS " ${LLVM_COMPILE_FLAGS}")
NEW_API: set(LLVM_COMPILE_CXXFLAGS ""); list(APPEND LLVM_COMPILE_CXXFLAGS ...)
GREP_PATTERNS: LLVM_COMPILE_CXXFLAGS, LLVM_COMPILE_CFLAGS, AddLLVM.cmake
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: AddMLIRPython nanobind stubgen path handling improved
OLD_API: if(EXISTS ${nanobind_DIR}/../src/stubgen.py); elseif(EXISTS ${nanobind_DIR}/../stubgen.py); elseif(EXISTS ${nanobind_SOURCE_DIR}/src/stubgen.py)
NEW_API: (same logic with improved comments for distro vs git source)
GREP_PATTERNS: stubgen.py, nanobind_DIR, nanobind_SOURCE_DIR, AddMLIRPython.cmake
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: declare_mlir_python_extension removes PYTHON_BINDINGS_LIBRARY parameter
OLD_API: declare_mlir_python_extension(..., PYTHON_BINDINGS_LIBRARY "pybind11")
NEW_API: declare_mlir_python_extension(...) (parameter removed, defaults to pybind11)
GREP_PATTERNS: PYTHON_BINDINGS_LIBRARY, declare_mlir_python_extension, AddMLIRPython.cmake
---

CATEGORY: breaking
COMPONENT: config
SUMMARY: config.guess adds e2k Linux architecture support
OLD_API: (no e2k:Linux case)
NEW_API: e2k:Linux:*:*) echo ${UNAME_MACHINE}-unknown-linux-gnu; exit ;;
GREP_PATTERNS: e2k, config.guess
---