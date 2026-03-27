# LLVM Changelog Analysis
**From:** 072c320ee174
**To:** 0bdbc1cb2d2b

## Breaking Changes

- **[mlir]** FloatType builder API removed; use concrete type classes instead
  - Old: `mlir::FloatType::getF32(ctx), mlir::FloatType::getF64(ctx), mlir::FloatType::getF16(ctx), mlir::FloatType::getBF16(ctx), mlir::FloatType::getTF32(ctx), mlir::FloatType::getF80(ctx), mlir::FloatType::getF128(ctx), mlir::FloatType::getFloat8E5M2(ctx), mlir::FloatType::getFloat8E4M3(ctx), mlir::FloatType::getFloat8E4M3FN(ctx), mlir::FloatType::getFloat8E5M2FNUZ(ctx), mlir::FloatType::getFloat8E4M3FNUZ(ctx), mlir::FloatType::getFloat8E4M3B11FNUZ(ctx), mlir::FloatType::getFloat8E3M4(ctx), mlir::FloatType::getFloat4E2M1FN(ctx), mlir::FloatType::getFloat6E2M3FN(ctx), mlir::FloatType::getFloat6E3M2FN(ctx), mlir::FloatType::getFloat8E8M0FNU(ctx)`
  - New: `mlir::Float32Type::get(ctx), mlir::Float64Type::get(ctx), mlir::Float16Type::get(ctx), mlir::BFloat16Type::get(ctx), mlir::TF32Type::get(ctx), mlir::Float80Type::get(ctx), mlir::Float128Type::get(ctx), mlir::Float8E5M2Type::get(ctx), mlir::Float8E4M3Type::get(ctx), mlir::Float8E4M3FNType::get(ctx), mlir::Float8E5M2FNUZType::get(ctx), mlir::Float8E4M3FNUZType::get(ctx), mlir::Float8E4M3B11FNUZType::get(ctx), mlir::Float8E3M4Type::get(ctx), mlir::Float4E2M1FNType::get(ctx), mlir::Float6E2M3FNType::get(ctx), mlir::Float6E3M2FNType::get(ctx), mlir::Float8E8M0FNUType::get(ctx)`
  - Grep patterns: FloatType::getF32, FloatType::getF64, FloatType::getF16, FloatType::getBF16, FloatType::getTF32, FloatType::getF80, FloatType::getF128, FloatType::getFloat8, FloatType::getFloat4, FloatType::getFloat6
- **[mlir]** FloatType class removed; use isa<Float32Type> or TypeSwitch for type dispatch
  - Old: `dyn_cast<mlir::FloatType>(ty), isa<mlir::FloatType>(ty), mlir::FloatType::classof(type)`
  - New: `isa<Float32Type>/isa<Float64Type>/etc or llvm::TypeSwitch<Type>`
  - Grep patterns: FloatType::classof, dyn_cast.*FloatType, isa.*FloatType
- **[mlir]** Builder API for low-precision float types removed from Builders.h
  - Old: `mlir::Builder::getFloat4E2M1FNType(), getFloat6E2M3FNType(), getFloat6E3M2FNType(), getFloat8E5M2Type(), getFloat8E4M3Type(), getFloat8E4M3FNType(), getFloat8E5M2FNUZType(), getFloat8E4M3FNUZType(), getFloat8E4M3B11FNUZType(), getFloat8E3M4Type(), getFloat8E8M0FNUType()`
  - New: `Use concrete type classes: Float4E2M1FNType::get(ctx), Float6E2M3FNType::get(ctx), etc.`
  - Grep patterns: getFloat4E2M1FNType, getFloat6E2M3FNType, getFloat6E3M2FNType, getFloat8E5M2Type, getFloat8E4M3Type, getFloat8E4M3FNType, getFloat8E5M2FNUZType, getFloat8E4M3FNUZType, getFloat8E4M3B11FNUZType, getFloat8E3M4Type, getFloat8E8M0FNUType
- **[mlir]** GPU common pass API extended with typeCheckKernelArgs parameter
  - Old: `createGpuToLLVMConversionPass(bool kernelBarePtrCallConv = false)`
  - New: `createGpuToLLVMConversionPass(bool kernelBarePtrCallConv = false, bool typeCheckKernelArgs = false)`
  - Grep patterns: kernelBarePtrCallConv, createGpuToLLVMConversionPass
- **[mlir]** NVVM ops extended with float-to-integer conversion intrinsic support
  - Old: `IntrinsicShouldFTZ, IntrinsicConvertsToSignedInteger, IntrinsicGetRoundingMode`
  - New: `FPToIntegerIntrinsicShouldFTZ, FPToIntegerIntrinsicResultIsSigned, GetFPToIntegerRoundingMode, FMinFMaxShouldFTZ, FMinFMaxPropagatesNaNs, FMinFMaxIsXorSignAbs`
  - Grep patterns: IntrinsicShouldFTZ, IntrinsicConvertsToSignedInteger, IntrinsicGetRoundingMode, FPToIntegerIntrinsic, FMinFMax
- **[mlir]** NVVM CvtFloatToTF32Op intrinsic ID method signature changed
  - Old: `NVVM::CvtFloatToTF32Op::getIntrinsicID(rounding_mode, saturate)`
  - New: `NVVM::CvtFloatToTF32Op::getIntrinsicID(rounding_mode, saturate, hasRelu)`
  - Grep patterns: CvtFloatToTF32Op::getIntrinsicID, hasRelu
- **[mlir]** OpenMP dialect extended with host-evaluated clause support
  - Old: `numInReductionBlockArgs()`
  - New: `numHostEvalBlockArgs(), HostEvaluatedOperands type, OpenMP_HostEvalClauseSkip class`
  - Grep patterns: numInReductionBlockArgs, numHostEvalBlockArgs, HostEvaluatedOperands, OpenMP_HostEvalClauseSkip
- **[mlir]** OpenMP dialect includes OMPDeviceConstants header
  - Old: `No direct include of llvm/Frontend/OpenMP/OMPDeviceConstants.h`
  - New: `mlir::Dialect::OpenMP includes llvm/Frontend/OpenMP/OMPDeviceConstants.h`
  - Grep patterns: OMPDeviceConstants, OMPTgtExecModeFlags
- **[mlir]** OpenMP ops extended with kernel execution flags and in_reduction support
  - Old: `No getKernelExecFlags(), limited in_reduction support`
  - New: `Operation::getInnermostCapturedOmpOp(), llvm::omp::OMPTgtExecModeFlags getKernelExecFlags(), in_reduction_vars/byref/syms operands`
  - Grep patterns: getKernelExecFlags, getInnermostCapturedOmpOp, in_reduction_vars, OMPTgtExecModeFlags
- **[mlir]** SPIRV base type predicates extended
  - Old: `No SPIRV_IsVectorType predicate`
  - New: `SPIRV_IsVectorType CPred for vector type checking`
  - Grep patterns: SPIRV_IsVectorType
- **[mlir]** SPIRV GL ops documentation updated with type constraints
  - Old: `Minimal type constraint documentation`
  - New: `Detailed Result Type and operand type constraints documented for GL ops`
  - Grep patterns: SPIRVGLOps, Result Type must be
- **[mlir]** SPIRV matrix ops extended with MatrixTimesVector
  - Old: `No MatrixTimesVector op`
  - New: `spirv.MatrixTimesVector op with vector result type constraints`
  - Grep patterns: MatrixTimesVector, SPIRVMatrixOps
- **[mlir]** IRDL region documentation uses named regions instead of numbered
  - Old: `Region `%r0`, `%r1`, `%r2`, `%r3` in documentation`
  - New: `Region `foo`, `bar`, `baz`, `qux` in documentation`
  - Grep patterns: Region.*%r0, Region.*%r1, IRDL region documentation
- **[mlir]** ViewLikeInterface parameter renamed from scalables to scalableFlags
  - Old: `ArrayRef<bool> scalables`
  - New: `ArrayRef<bool> scalableFlags`
  - Grep patterns: scalables, scalableFlags, ViewLikeInterface
- **[mlir]** InliningUtils interface extended with allowSingleBlockOptimization
  - Old: `No allowSingleBlockOptimization method`
  - New: `virtual bool allowSingleBlockOptimization(Operation *op, Region *region)`
  - Grep patterns: allowSingleBlockOptimization
- **[mlir]** Diagnostics handler call stack limit can be configured
  - Old: `No setCallStackLimit method`
  - New: `void setCallStackLimit(unsigned limit) in SourceMgrDiagnosticHandler`
  - Grep patterns: setCallStackLimit
- **[llvm]** PointerUnion template methods now require explicit template parameter
  - Old: `template <typename T> inline bool is() const, template <typename T> inline T get() const`
  - New: `inline bool is() const (no template), inline T get() const (no template)`
  - Grep patterns: PointerUnion::is, PointerUnion::get
- **[llvm]** DIBuilder createObjectPointerType signature changed
  - Old: `static DIType *createObjectPointerType(DIType *Ty)`
  - New: `static DIType *createObjectPointerType(DIType *Ty, bool Implicit)`
  - Grep patterns: createObjectPointerType
- **[llvm]** IRBuilder masked expand/compress load/store signatures changed
  - Old: `CreateMaskedExpandLoad(Type *Ty, Value *Ptr, Value *Mask = nullptr), CreateMaskedCompressStore(Value *Val, Value *Ptr, Value *Mask = nullptr)`
  - New: `CreateMaskedExpandLoad(Type *Ty, Value *Ptr, MaybeAlign Align, Value *Mask = nullptr), CreateMaskedCompressStore(Value *Val, Value *Ptr, MaybeAlign Align, Value *Mask = nullptr)`
  - Grep patterns: CreateMaskedExpandLoad, CreateMaskedCompressStore
- **[llvm]** Instructions comparison predicate implication methods refactored
  - Old: `static bool isImpliedTrueByMatchingCmp(CmpPredicate Pred1, CmpPredicate Pred2), static bool isImpliedFalseByMatchingCmp(CmpPredicate Pred1, CmpPredicate Pred2)`
  - New: `static std::optional<bool> isImpliedByMatchingCmp(CmpPredicate Pred1, CmpPredicate Pred2)`
  - Grep patterns: isImpliedTrueByMatchingCmp, isImpliedFalseByMatchingCmp, isImpliedByMatchingCmp
- **[llvm]** IntrinsicInst methods made const
  - Old: `bool isAnchor(), bool isEntry(), bool isLoop()`
  - New: `bool isAnchor() const, bool isEntry() const, bool isLoop() const`
  - Grep patterns: isAnchor, isEntry, isLoop
- **[llvm]** FileSystem header no longer includes sys/stat.h
  - Old: `#include <sys/stat.h> in FileSystem.h`
  - New: `sys/stat.h not included; include explicitly if needed`
  - Grep patterns: FileSystem.h, sys/stat.h
- **[llvm]** MathExtras constant e precision corrected
  - Old: `constexpr double e = 2.7182818284590452354 (0x1.5bf0a8b145749P+1)`
  - New: `constexpr double e = 2.7182818284590452354 (0x1.5bf0a8b145769P+1)`
  - Grep patterns: constexpr double e
- **[llvm]** Path functions annotated with LLVM_LIFETIME_BOUND
  - Old: `const_iterator begin(StringRef path, Style style = Style::native), end, rbegin, rend, remove_leading_dotslash, root_name, root_directory, root_path, relative_path, parent_path, filename, stem, extension`
  - New: `All path functions have LLVM_LIFETIME_BOUND annotation on StringRef parameter`
  - Grep patterns: LLVM_LIFETIME_BOUND, path::begin, path::end, path::root_name, path::filename
- **[cmake]** LLVM CMake config-ix.cmake refactored for platform-specific header detection
  - Old: `check_include_file calls for dlfcn.h, errno.h, mach/mach.h, malloc/malloc.h, pthread.h, sys/mman.h, sysexits.h, unistd.h`
  - New: `Platform-specific conditional blocks (ANDROID, CYGWIN, APPLE, PURE_WINDOWS, ZOS) with hardcoded HAVE_* variables`
  - Grep patterns: HAVE_DLFCN_H, HAVE_PTHREAD_H, HAVE_SYS_MMAN_H, config-ix.cmake
- **[cmake]** MLIR Python bindings nanobind configuration extended
  - Old: `nanobind_add_module with NB_DOMAIN mlir`
  - New: `nanobind_add_module with NB_DOMAIN ${MLIR_BINDINGS_PYTHON_NB_DOMAIN}, FREE_THREADED, and compiler-specific warning suppression`
  - Grep patterns: NB_DOMAIN, FREE_THREADED, nanobind_add_module, AddMLIRPython.cmake

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: FloatType builder API removed; use concrete type classes instead
OLD_API: mlir::FloatType::getF32(ctx), mlir::FloatType::getF64(ctx), mlir::FloatType::getF16(ctx), mlir::FloatType::getBF16(ctx), mlir::FloatType::getTF32(ctx), mlir::FloatType::getF80(ctx), mlir::FloatType::getF128(ctx), mlir::FloatType::getFloat8E5M2(ctx), mlir::FloatType::getFloat8E4M3(ctx), mlir::FloatType::getFloat8E4M3FN(ctx), mlir::FloatType::getFloat8E5M2FNUZ(ctx), mlir::FloatType::getFloat8E4M3FNUZ(ctx), mlir::FloatType::getFloat8E4M3B11FNUZ(ctx), mlir::FloatType::getFloat8E3M4(ctx), mlir::FloatType::getFloat4E2M1FN(ctx), mlir::FloatType::getFloat6E2M3FN(ctx), mlir::FloatType::getFloat6E3M2FN(ctx), mlir::FloatType::getFloat8E8M0FNU(ctx)
NEW_API: mlir::Float32Type::get(ctx), mlir::Float64Type::get(ctx), mlir::Float16Type::get(ctx), mlir::BFloat16Type::get(ctx), mlir::TF32Type::get(ctx), mlir::Float80Type::get(ctx), mlir::Float128Type::get(ctx), mlir::Float8E5M2Type::get(ctx), mlir::Float8E4M3Type::get(ctx), mlir::Float8E4M3FNType::get(ctx), mlir::Float8E5M2FNUZType::get(ctx), mlir::Float8E4M3FNUZType::get(ctx), mlir::Float8E4M3B11FNUZType::get(ctx), mlir::Float8E3M4Type::get(ctx), mlir::Float4E2M1FNType::get(ctx), mlir::Float6E2M3FNType::get(ctx), mlir::Float6E3M2FNType::get(ctx), mlir::Float8E8M0FNUType::get(ctx)
GREP_PATTERNS: FloatType::getF32, FloatType::getF64, FloatType::getF16, FloatType::getBF16, FloatType::getTF32, FloatType::getF80, FloatType::getF128, FloatType::getFloat8, FloatType::getFloat4, FloatType::getFloat6
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: FloatType class removed; use isa<Float32Type> or TypeSwitch for type dispatch
OLD_API: dyn_cast<mlir::FloatType>(ty), isa<mlir::FloatType>(ty), mlir::FloatType::classof(type)
NEW_API: isa<Float32Type>/isa<Float64Type>/etc or llvm::TypeSwitch<Type>
GREP_PATTERNS: FloatType::classof, dyn_cast.*FloatType, isa.*FloatType
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Builder API for low-precision float types removed from Builders.h
OLD_API: mlir::Builder::getFloat4E2M1FNType(), getFloat6E2M3FNType(), getFloat6E3M2FNType(), getFloat8E5M2Type(), getFloat8E4M3Type(), getFloat8E4M3FNType(), getFloat8E5M2FNUZType(), getFloat8E4M3FNUZType(), getFloat8E4M3B11FNUZType(), getFloat8E3M4Type(), getFloat8E8M0FNUType()
NEW_API: Use concrete type classes: Float4E2M1FNType::get(ctx), Float6E2M3FNType::get(ctx), etc.
GREP_PATTERNS: getFloat4E2M1FNType, getFloat6E2M3FNType, getFloat6E3M2FNType, getFloat8E5M2Type, getFloat8E4M3Type, getFloat8E4M3FNType, getFloat8E5M2FNUZType, getFloat8E4M3FNUZType, getFloat8E4M3B11FNUZType, getFloat8E3M4Type, getFloat8E8M0FNUType
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: LLVM_LIFETIME_BOUND attribute added to Range constructors
OLD_API: TypeRange(Arg &&arg), TypeRange(std::initializer_list<Type> types), ValueRange(Arg &&arg), ValueRange(const Value &value), ValueRange(const std::initializer_list<Value> &values), BlockRange(Arg &&arg), BlockRange(std::initializer_list<Block *> blocks), RegionRange(Arg &&arg)
NEW_API: TypeRange(Arg &&arg LLVM_LIFETIME_BOUND), TypeRange(std::initializer_list<Type> types LLVM_LIFETIME_BOUND), ValueRange(Arg &&arg LLVM_LIFETIME_BOUND), ValueRange(const Value &value LLVM_LIFETIME_BOUND), ValueRange(const std::initializer_list<Value> &values LLVM_LIFETIME_BOUND), BlockRange(Arg &&arg LLVM_LIFETIME_BOUND), BlockRange(std::initializer_list<Block *> blocks LLVM_LIFETIME_BOUND), RegionRange(Arg &&arg LLVM_LIFETIME_BOUND)
GREP_PATTERNS: TypeRange.*Arg.*&&arg, ValueRange.*Arg.*&&arg, BlockRange.*Arg.*&&arg, RegionRange.*Arg.*&&arg
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: EmitC ops now implement OpAsmOpInterface with default dialect
OLD_API: emitc.expression, emitc.for ops without OpAsmOpInterface
NEW_API: emitc.expression, emitc.for ops with OpAsmOpInterface; getDefaultDialect() returns "emitc"
GREP_PATTERNS: EmitC_ExpressionOp, EmitC_ForOp, getDefaultDialect
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MathToEmitC conversion pass added
OLD_API: No MathToEmitC conversion
NEW_API: mlir::emitc::populateConvertMathToEmitCPatterns, mlir::emitc::LanguageTarget enum (c99, cpp11)
GREP_PATTERNS: MathToEmitC, populateConvertMathToEmitCPatterns, LanguageTarget
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPU common pass API extended with typeCheckKernelArgs parameter
OLD_API: createGpuToLLVMConversionPass(bool kernelBarePtrCallConv = false)
NEW_API: createGpuToLLVMConversionPass(bool kernelBarePtrCallConv = false, bool typeCheckKernelArgs = false)
GREP_PATTERNS: kernelBarePtrCallConv, createGpuToLLVMConversionPass
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM ops extended with float-to-integer conversion intrinsic support
OLD_API: IntrinsicShouldFTZ, IntrinsicConvertsToSignedInteger, IntrinsicGetRoundingMode
NEW_API: FPToIntegerIntrinsicShouldFTZ, FPToIntegerIntrinsicResultIsSigned, GetFPToIntegerRoundingMode, FMinFMaxShouldFTZ, FMinFMaxPropagatesNaNs, FMinFMaxIsXorSignAbs
GREP_PATTERNS: IntrinsicShouldFTZ, IntrinsicConvertsToSignedInteger, IntrinsicGetRoundingMode, FPToIntegerIntrinsic, FMinFMax
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM CvtFloatToTF32Op intrinsic ID method signature changed
OLD_API: NVVM::CvtFloatToTF32Op::getIntrinsicID(rounding_mode, saturate)
NEW_API: NVVM::CvtFloatToTF32Op::getIntrinsicID(rounding_mode, saturate, hasRelu)
GREP_PATTERNS: CvtFloatToTF32Op::getIntrinsicID, hasRelu
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM inliner interface registration added
OLD_API: No NVVM inliner interface
NEW_API: mlir::NVVM::registerInlinerInterface(DialectRegistry &registry)
GREP_PATTERNS: NVVM::registerInlinerInterface, InlinerInterfaceImpl
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenMP dialect extended with host-evaluated clause support
OLD_API: numInReductionBlockArgs()
NEW_API: numHostEvalBlockArgs(), HostEvaluatedOperands type, OpenMP_HostEvalClauseSkip class
GREP_PATTERNS: numInReductionBlockArgs, numHostEvalBlockArgs, HostEvaluatedOperands, OpenMP_HostEvalClauseSkip
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenMP dialect includes OMPDeviceConstants header
OLD_API: No direct include of llvm/Frontend/OpenMP/OMPDeviceConstants.h
NEW_API: mlir::Dialect::OpenMP includes llvm/Frontend/OpenMP/OMPDeviceConstants.h
GREP_PATTERNS: OMPDeviceConstants, OMPTgtExecModeFlags
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenMP ops extended with kernel execution flags and in_reduction support
OLD_API: No getKernelExecFlags(), limited in_reduction support
NEW_API: Operation::getInnermostCapturedOmpOp(), llvm::omp::OMPTgtExecModeFlags getKernelExecFlags(), in_reduction_vars/byref/syms operands
GREP_PATTERNS: getKernelExecFlags, getInnermostCapturedOmpOp, in_reduction_vars, OMPTgtExecModeFlags
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV base type predicates extended
OLD_API: No SPIRV_IsVectorType predicate
NEW_API: SPIRV_IsVectorType CPred for vector type checking
GREP_PATTERNS: SPIRV_IsVectorType
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV GL ops documentation updated with type constraints
OLD_API: Minimal type constraint documentation
NEW_API: Detailed Result Type and operand type constraints documented for GL ops
GREP_PATTERNS: SPIRVGLOps, Result Type must be
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV matrix ops extended with MatrixTimesVector
OLD_API: No MatrixTimesVector op
NEW_API: spirv.MatrixTimesVector op with vector result type constraints
GREP_PATTERNS: MatrixTimesVector, SPIRVMatrixOps
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector shuffle op supports poison mask values
OLD_API: vector.shuffle mask without poison support
NEW_API: vector.shuffle mask with kMaskPoisonValue = -1 constant
GREP_PATTERNS: kMaskPoisonValue, vector.shuffle
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IRDL region documentation uses named regions instead of numbered
OLD_API: Region `%r0`, `%r1`, `%r2`, `%r3` in documentation
NEW_API: Region `foo`, `bar`, `baz`, `qux` in documentation
GREP_PATTERNS: Region.*%r0, Region.*%r1, IRDL region documentation
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ViewLikeInterface parameter renamed from scalables to scalableFlags
OLD_API: ArrayRef<bool> scalables
NEW_API: ArrayRef<bool> scalableFlags
GREP_PATTERNS: scalables, scalableFlags, ViewLikeInterface
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: InliningUtils interface extended with allowSingleBlockOptimization
OLD_API: No allowSingleBlockOptimization method
NEW_API: virtual bool allowSingleBlockOptimization(Operation *op, Region *region)
GREP_PATTERNS: allowSingleBlockOptimization
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Diagnostics handler call stack limit can be configured
OLD_API: No setCallStackLimit method
NEW_API: void setCallStackLimit(unsigned limit) in SourceMgrDiagnosticHandler
GREP_PATTERNS: setCallStackLimit
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: FloatType interface added to BuiltinTypeInterfaces
OLD_API: No FloatType interface
NEW_API: FloatType interface with getAPFloatSemantics(), getWidth(), getFPMantissaWidth()
GREP_PATTERNS: FloatType interface, getAPFloatSemantics, getFPMantissaWidth
---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APFloat::isRepresentableBy static method added
OLD_API: No isRepresentableBy method
NEW_API: static bool APFloat::isRepresentableBy(const fltSemantics &A, const fltSemantics &B)
GREP_PATTERNS: isRepresentableBy
---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: APInt::pow function added
OLD_API: No pow function in APInt
NEW_API: APInt pow(const APInt &X, int64_t N)
GREP_PATTERNS: APInt::pow
---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: PointerUnion template methods now require explicit template parameter
OLD_API: template <typename T> inline bool is() const, template <typename T> inline T get() const
NEW_API: inline bool is() const (no template), inline T get() const (no template)
GREP_PATTERNS: PointerUnion::is, PointerUnion::get
---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Attributes getCaptureInfo method added
OLD_API: No getCaptureInfo method
NEW_API: CaptureInfo getCaptureInfo() const
GREP_PATTERNS: getCaptureInfo
---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: CmpPredicate getPreferredSignedPredicate method added
OLD_API: No getPreferredSignedPredicate method
NEW_API: CmpInst::Predicate getPreferredSignedPredicate() const
GREP_PATTERNS: getPreferredSignedPredicate
---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DIBuilder createObjectPointerType signature changed
OLD_API: static DIType *createObjectPointerType(DIType *Ty)
NEW_API: static DIType *createObjectPointerType(DIType *Ty, bool Implicit)
GREP_PATTERNS: createObjectPointerType
---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IRBuilder masked expand/compress load/store signatures changed
OLD_API: CreateMaskedExpandLoad(Type *Ty, Value *Ptr, Value *Mask = nullptr), CreateMaskedCompressStore(Value *Val, Value *Ptr, Value *Mask = nullptr)
NEW_API: CreateMaskedExpandLoad(Type *Ty, Value *Ptr, MaybeAlign Align, Value *Mask = nullptr), CreateMaskedCompressStore(Value *Val, Value *Ptr, MaybeAlign Align, Value *Mask = nullptr)
GREP_PATTERNS: CreateMaskedExpandLoad, CreateMaskedCompressStore
---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Instructions comparison predicate implication methods refactored
OLD_API: static bool isImpliedTrueByMatchingCmp(CmpPredicate Pred1, CmpPredicate Pred2), static bool isImpliedFalseByMatchingCmp(CmpPredicate Pred1, CmpPredicate Pred2)
NEW_API: static std::optional<bool> isImpliedByMatchingCmp(CmpPredicate Pred1, CmpPredicate Pred2)
GREP_PATTERNS: isImpliedTrueByMatchingCmp, isImpliedFalseByMatchingCmp, isImpliedByMatchingCmp
---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: IntrinsicInst methods made const
OLD_API: bool isAnchor(), bool isEntry(), bool isLoop()
NEW_API: bool isAnchor() const, bool isEntry() const, bool isLoop() const
GREP_PATTERNS: isAnchor, isEntry, isLoop
---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Metadata PoisonGeneratingIDs array added
OLD_API: No PoisonGeneratingIDs array
NEW_API: constexpr static const unsigned PoisonGeneratingIDs[]
GREP_PATTERNS: PoisonGeneratingIDs
---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: PatternMatch XorLike_match pattern added
OLD_API: No XorLike_match pattern
NEW_API: struct XorLike_match with m_c_XorLike helper
GREP_PATTERNS: XorLike_match, m_c_XorLike
---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: PrintPasses forcePrintFuncIR function added
OLD_API: No forcePrintFuncIR function
NEW_API: bool forcePrintFuncIR()
GREP_PATTERNS: forcePrintFuncIR
---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: FileSystem header no longer includes sys/stat.h
OLD_API: #include <sys/stat.h> in FileSystem.h
NEW_API: sys/stat.h not included; include explicitly if needed
GREP_PATTERNS: FileSystem.h, sys/stat.h
---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: MathExtras constant e precision corrected
OLD_API: constexpr double e = 2.7182818284590452354 (0x1.5bf0a8b145749P+1)
NEW_API: constexpr double e = 2.7182818284590452354 (0x1.5bf0a8b145769P+1)
GREP_PATTERNS: constexpr double e
---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: ModRef CaptureComponents enum and CaptureInfo class added
OLD_API: No CaptureComponents enum or CaptureInfo class
NEW_API: enum class CaptureComponents, class CaptureInfo with helper functions capturesNothing, capturesAnything, capturesAddress, etc.
GREP_PATTERNS: CaptureComponents, CaptureInfo, capturesNothing, capturesAnything, capturesAddress
---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Path functions annotated with LLVM_LIFETIME_BOUND
OLD_API: const_iterator begin(StringRef path, Style style = Style::native), end, rbegin, rend, remove_leading_dotslash, root_name, root_directory, root_path, relative_path, parent_path, filename, stem, extension
NEW_API: All path functions have LLVM_LIFETIME_BOUND annotation on StringRef parameter
GREP_PATTERNS: LLVM_LIFETIME_BOUND, path::begin, path::end, path::root_name, path::filename
---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Win64EH getEpilogOffset method added
OLD_API: No getEpilogOffset method
NEW_API: uint32_t getEpilogOffset() const
GREP_PATTERNS: getEpilogOffset
---
CATEGORY: breaking
COMPONENT: cmake
SUMMARY: LLVM CMake config-ix.cmake refactored for platform-specific header detection
OLD_API: check_include_file calls for dlfcn.h, errno.h, mach/mach.h, malloc/malloc.h, pthread.h, sys/mman.h, sysexits.h, unistd.h
NEW_API: Platform-specific conditional blocks (ANDROID, CYGWIN, APPLE, PURE_WINDOWS, ZOS) with hardcoded HAVE_* variables
GREP_PATTERNS: HAVE_DLFCN_H, HAVE_PTHREAD_H, HAVE_SYS_MMAN_H, config-ix.cmake
---
CATEGORY: breaking
COMPONENT: cmake
SUMMARY: MLIR Python bindings nanobind configuration extended
OLD_API: nanobind_add_module with NB_DOMAIN mlir
NEW_API: nanobind_add_module with NB_DOMAIN ${MLIR_BINDINGS_PYTHON_NB_DOMAIN}, FREE_THREADED, and compiler-specific warning suppression
GREP_PATTERNS: NB_DOMAIN, FREE_THREADED, nanobind_add_module, AddMLIRPython.cmake
---