# LLVM Changelog Analysis
**From:** e2402615a5a7
**To:** 5d6d982df61d

## Breaking Changes

- **[mlir]** Float type accessors removed from Builders; use concrete type classes instead
  - Old: `mlir::Builder::getFloat4E2M1FNType()`
  - New: `mlir::Float4E2M1FNType::get(context)`
  - Grep patterns: getFloat4E2M1FNType, getFloat6E2M3FNType, getFloat6E3M2FNType, getFloat8E5M2Type, getFloat8E4M3Type, getFloat8E4M3FNType, getFloat8E5M2FNUZType, getFloat8E4M3FNUZType, getFloat8E4M3B11FNUZType, getFloat8E3M4Type, getFloat8E8M0FNUType
- **[mlir]** Float type query methods removed from Type; use isa<> or TypeSwitch instead
  - Old: `mlir::Type::isFloat4E2M1FN()`
  - New: `isa<Float4E2M1FNType>(type)`
  - Grep patterns: isFloat4E2M1FN, isFloat6E2M3FN, isFloat6E3M2FN, isFloat8E5M2, isFloat8E4M3, isFloat8E4M3FN, isFloat8E5M2FNUZ, isFloat8E4M3FNUZ, isFloat8E4M3B11FNUZ, isFloat8E3M4, isFloat8E8M0FNU
- **[mlir]** MemRefType stride/layout methods moved from free functions to member functions
  - Old: `mlir::getStridesAndOffset(MemRefType t, SmallVectorImpl<int64_t> &strides, int64_t &offset)`
  - New: `memrefType.getStridesAndOffset(SmallVectorImpl<int64_t> &strides, int64_t &offset)`
  - Grep patterns: getStridesAndOffset, canonicalizeStridedLayout, isStrided, isLastMemrefDimUnitStride, trailingNDimsContiguous
- **[mlir]** MemRefType stride/layout methods now return std::pair instead of LogicalResult
  - Old: `LogicalResult getStridesAndOffset(MemRefType t, SmallVectorImpl<int64_t> &strides, int64_t &offset)`
  - New: `std::pair<SmallVector<int64_t>, int64_t> memrefType.getStridesAndOffset()`
  - Grep patterns: getStridesAndOffset
- **[mlir]** GPU to LLVM conversion pattern signature changed; removed LLVMTypeConverter parameter
  - Old: `populateGpuToLLVMConversionPatterns(LLVMTypeConverter &converter, RewritePatternSet &patterns, bool kernelBarePtrCallConv, bool typeCheckKernelArgs)`
  - New: `populateGpuToLLVMConversionPatterns(RewritePatternSet &patterns, bool kernelBarePtrCallConv, bool kernelIntersperseSizeCallConv)`
  - Grep patterns: populateGpuToLLVMConversionPatterns
- **[mlir]** GPU to Vulkan conversion pass header removed; functionality moved or deprecated
  - Old: `mlir/Conversion/GPUToVulkan/ConvertGPUToVulkanPass.h`
  - New: `(header removed; check if functionality moved to different module)`
  - Grep patterns: ConvertGPUToVulkanPass, ConvertVulkanLaunchFunctionToVulkanCallsPass, ConvertGPULaunchFuncToVulkanLaunchFunc
- **[mlir]** Removed populateExpandFloorFPattern from Math dialect transforms
  - Old: `mlir::populateExpandFloorFPattern(RewritePatternSet &patterns)`
  - New: `(function removed; use alternative pattern or pass)`
  - Grep patterns: populateExpandFloorFPattern
- **[mlir]** NVVM CpAsyncOp API refactored; replaced hasIntrinsic/getAsmValues with getIntrinsicIDAndArgs
  - Old: `bool CpAsyncOp::hasIntrinsic(); void CpAsyncOp::getAsmValues(RewriterBase &rewriter, SmallVectorImpl<std::pair<mlir::Value, mlir::NVVM::PTXRegisterMod>> &asmValues)`
  - New: `static llvm::Intrinsic::ID CpAsyncOp::getIntrinsicIDAndArgs(Operation &op, LLVM::ModuleTranslation &mt, llvm::SmallVector<llvm::Value *> &args)`
  - Grep patterns: CpAsyncOp, hasIntrinsic, getAsmValues, getIntrinsicIDAndArgs
- **[mlir]** NVVM CpAsyncOp now has optional multicastMask and l2CacheHint attributes
  - Old: `CpAsyncOp with fixed operands`
  - New: `CpAsyncOp with Optional<I16>:$multicastMask and Optional<I64>:$l2CacheHint`
  - Grep patterns: CpAsyncOp, multicastMask, l2CacheHint
- **[mlir]** Arith integer binary ops now accept index type in addition to signless integers
  - Old: `Arguments<(ins SignlessIntegerLike:$lhs, SignlessIntegerLike:$rhs)>`
  - New: `Arguments<(ins SignlessIntegerOrIndexLike:$lhs, SignlessIntegerOrIndexLike:$rhs)>`
  - Grep patterns: SignlessIntegerLike, SignlessIntegerOrIndexLike, Arith_IntBinaryOp, Arith_IntBinaryOpWithOverflowFlags
- **[mlir]** OpenMP dialect now includes reduction_mod attribute in reduction operations
  - Old: `type($private_vars), $private_syms, $reduction_vars`
  - New: `type($private_vars), $private_syms, $reduction_mod, $reduction_vars`
  - Grep patterns: reduction_mod, OpenMP_ExclusiveClauseSkip, OpenMP_InclusiveClauseSkip
- **[mlir]** XeGPU dialect now uses member function getStridesAndOffset instead of free function
  - Old: `auto [strides, offset] = getStridesAndOffset(memrefType)`
  - New: `auto [strides, offset] = memrefType.getStridesAndOffset()`
  - Grep patterns: getStridesAndOffset
- **[mlir]** NamedAttribute constructor now accepts StringRef name parameter
  - Old: `NamedAttribute(Identifier name, Attribute value)`
  - New: `NamedAttribute(StringRef name, Attribute value)`
  - Grep patterns: NamedAttribute
- **[mlir]** BlockRange and RegionRange constructors now use LLVM_LIFETIME_BOUND annotation
  - Old: `BlockRange(Arg &&arg); BlockRange(std::initializer_list<Block *> blocks)`
  - New: `BlockRange(Arg &&arg LLVM_LIFETIME_BOUND); BlockRange(std::initializer_list<Block *> blocks LLVM_LIFETIME_BOUND)`
  - Grep patterns: BlockRange, RegionRange, LLVM_LIFETIME_BOUND
- **[mlir]** TypeRange and ValueRange constructors now use LLVM_LIFETIME_BOUND annotation
  - Old: `TypeRange(Arg &&arg); TypeRange(std::initializer_list<Type> types); ValueRange(Arg &&arg); ValueRange(const Value &value); ValueRange(const std::initializer_list<Value> &values)`
  - New: `TypeRange(Arg &&arg LLVM_LIFETIME_BOUND); TypeRange(std::initializer_list<Type> types LLVM_LIFETIME_BOUND); ValueRange(Arg &&arg LLVM_LIFETIME_BOUND); ValueRange(const Value &value LLVM_LIFETIME_BOUND); ValueRange(const std::initializer_list<Value> &values LLVM_LIFETIME_BOUND)`
  - Grep patterns: TypeRange, ValueRange, LLVM_LIFETIME_BOUND
- **[mlir]** OperationState append method now has inline implementation
  - Old: `void append(StringRef name, Attribute attr);`
  - New: `void append(StringRef name, Attribute attr) { ... }`
  - Grep patterns: OperationState::append
- **[llvm]** Removed HAVE_DLFCN_H CMake configuration variable; dladdr symbol check removed
  - Old: `set(HAVE_DLFCN_H 1/0); check_symbol_exists(dladdr dlfcn.h HAVE_DLADDR)`
  - New: `(variables removed; dlopen check remains)`
  - Grep patterns: HAVE_DLFCN_H, HAVE_DLADDR
- **[llvm]** Removed ciso646 header include from Threading.h
  - Old: `#include <ciso646>`
  - New: `(include removed)`
  - Grep patterns: ciso646
- **[llvm]** BasicBlock getFirstNonPHI methods refactored to return iterators
  - Old: `const Instruction *getFirstNonPHIOrDbg(bool SkipPseudoOp = true) const; Instruction *getFirstNonPHIOrDbg(bool SkipPseudoOp = true)`
  - New: `InstListType::iterator getFirstNonPHIOrDbg(bool SkipPseudoOp = true); getFirstNonPHIOrDbgOrLifetime returns iterator`
  - Grep patterns: getFirstNonPHIOrDbg, getFirstNonPHIOrDbgOrLifetime, getFirstNonPHI
- **[llvm]** BasicBlock isEHPad now uses getFirstNonPHIIt instead of getFirstNonPHI
  - Old: `bool isEHPad() const { return getFirstNonPHI()->isEHPad(); }`
  - New: `bool isEHPad() const { return getFirstNonPHIIt()->isEHPad(); }`
  - Grep patterns: isEHPad, getFirstNonPHIIt
- **[llvm]** GlobalValue PointerType constructor now requires context parameter
  - Old: `Constant(PointerType::get(Ty, AddressSpace), VTy, AllocInfo)`
  - New: `Constant(PointerType::get(Ty->getContext(), AddressSpace), VTy, AllocInfo)`
  - Grep patterns: PointerType::get
- **[llvm]** PassManagerInternal Checker template now uses std::remove_cv_t
  - Old: `template <typename T> struct Checker : CheckerBase, T {}`
  - New: `template <typename T> struct Checker : CheckerBase, std::remove_cv_t<T> {}`
  - Grep patterns: PassManagerInternal, Checker
- **[llvm]** MathExtras constants now use hexadecimal floating-point literals
  - Old: `constexpr double e = 2.7182818284590452354; constexpr float ef = 2.71828183F`
  - New: `constexpr double e = 0x1.5bf0a8b145769P+1; constexpr float ef = 0x1.5bf0a8P+1F`
  - Grep patterns: MathExtras, constexpr double e, constexpr float ef
- **[llvm]** YAMLTraits error methods now use override keyword
  - Old: `std::error_code error();`
  - New: `std::error_code error() override;`
  - Grep patterns: YAMLTraits, error()
- **[mlir]** IRDL dialect documentation updated with named regions instead of numbered
  - Old: `Region `%r0`, Region `%r1`, Region `%r2`, Region `%r3``
  - New: `Region `foo`, Region `bar`, Region `baz`, Region `qux``
- **[mlir]** CMake AddMLIR module documentation updated for EXCLUDE_FROM_LIBMLIR option
  - Old: `(minimal documentation)`
  - New: `(expanded documentation with mlir_target_link_libraries guidance)`
  - Grep patterns: EXCLUDE_FROM_LIBMLIR, mlir_target_link_libraries
- **[mlir]** CMake AddMLIRPython module removed PRE_BUILD from custom command
  - Old: `add_custom_command(OUTPUT ... PRE_BUILD ...)`
  - New: `add_custom_command(OUTPUT ... COMMENT ...)`
  - Grep patterns: add_custom_command, PRE_BUILD
- **[mlir]** CMake AddMLIRPython module now respects MLIR_DISABLE_CONFIGURE_PYTHON_DEV_PACKAGES
  - Old: `if (LLVM_COMPILER_IS_GCC_COMPATIBLE OR CLANG_CL)`
  - New: `if (NOT MLIR_DISABLE_CONFIGURE_PYTHON_DEV_PACKAGES AND (LLVM_COMPILER_IS_GCC_COMPATIBLE OR CLANG_CL))`
  - Grep patterns: MLIR_DISABLE_CONFIGURE_PYTHON_DEV_PACKAGES, nanobind-static

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Float type accessors removed from Builders; use concrete type classes instead
OLD_API: mlir::Builder::getFloat4E2M1FNType()
NEW_API: mlir::Float4E2M1FNType::get(context)
GREP_PATTERNS: getFloat4E2M1FNType, getFloat6E2M3FNType, getFloat6E3M2FNType, getFloat8E5M2Type, getFloat8E4M3Type, getFloat8E4M3FNType, getFloat8E5M2FNUZType, getFloat8E4M3FNUZType, getFloat8E4M3B11FNUZType, getFloat8E3M4Type, getFloat8E8M0FNUType
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Float type query methods removed from Type; use isa<> or TypeSwitch instead
OLD_API: mlir::Type::isFloat4E2M1FN()
NEW_API: isa<Float4E2M1FNType>(type)
GREP_PATTERNS: isFloat4E2M1FN, isFloat6E2M3FN, isFloat6E3M2FN, isFloat8E5M2, isFloat8E4M3, isFloat8E4M3FN, isFloat8E5M2FNUZ, isFloat8E4M3FNUZ, isFloat8E4M3B11FNUZ, isFloat8E3M4, isFloat8E8M0FNU
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRefType stride/layout methods moved from free functions to member functions
OLD_API: mlir::getStridesAndOffset(MemRefType t, SmallVectorImpl<int64_t> &strides, int64_t &offset)
NEW_API: memrefType.getStridesAndOffset(SmallVectorImpl<int64_t> &strides, int64_t &offset)
GREP_PATTERNS: getStridesAndOffset, canonicalizeStridedLayout, isStrided, isLastMemrefDimUnitStride, trailingNDimsContiguous
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: MemRefType stride/layout methods now return std::pair instead of LogicalResult
OLD_API: LogicalResult getStridesAndOffset(MemRefType t, SmallVectorImpl<int64_t> &strides, int64_t &offset)
NEW_API: std::pair<SmallVector<int64_t>, int64_t> memrefType.getStridesAndOffset()
GREP_PATTERNS: getStridesAndOffset
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPU to LLVM conversion pattern signature changed; removed LLVMTypeConverter parameter
OLD_API: populateGpuToLLVMConversionPatterns(LLVMTypeConverter &converter, RewritePatternSet &patterns, bool kernelBarePtrCallConv, bool typeCheckKernelArgs)
NEW_API: populateGpuToLLVMConversionPatterns(RewritePatternSet &patterns, bool kernelBarePtrCallConv, bool kernelIntersperseSizeCallConv)
GREP_PATTERNS: populateGpuToLLVMConversionPatterns
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: GPU to Vulkan conversion pass header removed; functionality moved or deprecated
OLD_API: mlir/Conversion/GPUToVulkan/ConvertGPUToVulkanPass.h
NEW_API: (header removed; check if functionality moved to different module)
GREP_PATTERNS: ConvertGPUToVulkanPass, ConvertVulkanLaunchFunctionToVulkanCallsPass, ConvertGPULaunchFuncToVulkanLaunchFunc
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Math to EmitC conversion patterns added with new header files
OLD_API: (no previous API)
NEW_API: mlir/Conversion/MathToEmitC/MathToEmitC.h, mlir/Conversion/MathToEmitC/MathToEmitCPass.h
GREP_PATTERNS: MathToEmitC, populateConvertMathToEmitCPatterns, LanguageTarget
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Removed populateExpandFloorFPattern from Math dialect transforms
OLD_API: mlir::populateExpandFloorFPattern(RewritePatternSet &patterns)
NEW_API: (function removed; use alternative pattern or pass)
GREP_PATTERNS: populateExpandFloorFPattern
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM CpAsyncOp API refactored; replaced hasIntrinsic/getAsmValues with getIntrinsicIDAndArgs
OLD_API: bool CpAsyncOp::hasIntrinsic(); void CpAsyncOp::getAsmValues(RewriterBase &rewriter, SmallVectorImpl<std::pair<mlir::Value, mlir::NVVM::PTXRegisterMod>> &asmValues)
NEW_API: static llvm::Intrinsic::ID CpAsyncOp::getIntrinsicIDAndArgs(Operation &op, LLVM::ModuleTranslation &mt, llvm::SmallVector<llvm::Value *> &args)
GREP_PATTERNS: CpAsyncOp, hasIntrinsic, getAsmValues, getIntrinsicIDAndArgs
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM CpAsyncOp now has optional multicastMask and l2CacheHint attributes
OLD_API: CpAsyncOp with fixed operands
NEW_API: CpAsyncOp with Optional<I16>:$multicastMask and Optional<I64>:$l2CacheHint
GREP_PATTERNS: CpAsyncOp, multicastMask, l2CacheHint
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Arith integer binary ops now accept index type in addition to signless integers
OLD_API: Arguments<(ins SignlessIntegerLike:$lhs, SignlessIntegerLike:$rhs)>
NEW_API: Arguments<(ins SignlessIntegerOrIndexLike:$lhs, SignlessIntegerOrIndexLike:$rhs)>
GREP_PATTERNS: SignlessIntegerLike, SignlessIntegerOrIndexLike, Arith_IntBinaryOp, Arith_IntBinaryOpWithOverflowFlags
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OpenMP dialect now includes reduction_mod attribute in reduction operations
OLD_API: type($private_vars), $private_syms, $reduction_vars
NEW_API: type($private_vars), $private_syms, $reduction_mod, $reduction_vars
GREP_PATTERNS: reduction_mod, OpenMP_ExclusiveClauseSkip, OpenMP_InclusiveClauseSkip
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tensor dialect getMixedOutputShape method added
OLD_API: (no previous method)
NEW_API: SmallVector<OpFoldResult> getMixedOutputShape()
GREP_PATTERNS: getMixedOutputShape
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Tosa dialect ConversionUtils helper functions added
OLD_API: (no previous functions)
NEW_API: getTosaConstShape, convertFromMlirShape, getConstShapeValue
GREP_PATTERNS: getTosaConstShape, convertFromMlirShape, getConstShapeValue
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: StaticValueUtils helper function added for mixed values
OLD_API: (no previous function)
NEW_API: SmallVector<OpFoldResult> getMixedValues(ArrayRef<int64_t> staticValues, MLIRContext *context)
GREP_PATTERNS: getMixedValues
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Vector dialect mask poison value constant added
OLD_API: (no previous constant)
NEW_API: static constexpr int64_t kMaskPoisonValue = -1
GREP_PATTERNS: kMaskPoisonValue
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: XeGPU dialect now uses member function getStridesAndOffset instead of free function
OLD_API: auto [strides, offset] = getStridesAndOffset(memrefType)
NEW_API: auto [strides, offset] = memrefType.getStridesAndOffset()
GREP_PATTERNS: getStridesAndOffset
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NamedAttribute constructor now accepts StringRef name parameter
OLD_API: NamedAttribute(Identifier name, Attribute value)
NEW_API: NamedAttribute(StringRef name, Attribute value)
GREP_PATTERNS: NamedAttribute
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: BlockRange and RegionRange constructors now use LLVM_LIFETIME_BOUND annotation
OLD_API: BlockRange(Arg &&arg); BlockRange(std::initializer_list<Block *> blocks)
NEW_API: BlockRange(Arg &&arg LLVM_LIFETIME_BOUND); BlockRange(std::initializer_list<Block *> blocks LLVM_LIFETIME_BOUND)
GREP_PATTERNS: BlockRange, RegionRange, LLVM_LIFETIME_BOUND
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: TypeRange and ValueRange constructors now use LLVM_LIFETIME_BOUND annotation
OLD_API: TypeRange(Arg &&arg); TypeRange(std::initializer_list<Type> types); ValueRange(Arg &&arg); ValueRange(const Value &value); ValueRange(const std::initializer_list<Value> &values)
NEW_API: TypeRange(Arg &&arg LLVM_LIFETIME_BOUND); TypeRange(std::initializer_list<Type> types LLVM_LIFETIME_BOUND); ValueRange(Arg &&arg LLVM_LIFETIME_BOUND); ValueRange(const Value &value LLVM_LIFETIME_BOUND); ValueRange(const std::initializer_list<Value> &values LLVM_LIFETIME_BOUND)
GREP_PATTERNS: TypeRange, ValueRange, LLVM_LIFETIME_BOUND
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Location API now includes isStrictFileLineColLoc helper function
OLD_API: (no previous function)
NEW_API: bool isStrictFileLineColLoc(Location loc)
GREP_PATTERNS: isStrictFileLineColLoc
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: OperationState append method now has inline implementation
OLD_API: void append(StringRef name, Attribute attr);
NEW_API: void append(StringRef name, Attribute attr) { ... }
GREP_PATTERNS: OperationState::append
---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Removed HAVE_DLFCN_H CMake configuration variable; dladdr symbol check removed
OLD_API: set(HAVE_DLFCN_H 1/0); check_symbol_exists(dladdr dlfcn.h HAVE_DLADDR)
NEW_API: (variables removed; dlopen check remains)
GREP_PATTERNS: HAVE_DLFCN_H, HAVE_DLADDR
---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Removed ciso646 header include from Threading.h
OLD_API: #include <ciso646>
NEW_API: (include removed)
GREP_PATTERNS: ciso646
---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: StringTable iterator API added with constexpr support
OLD_API: (no iterator API)
NEW_API: class Iterator; constexpr Iterator begin(); constexpr Iterator end()
GREP_PATTERNS: StringTable::Iterator, StringTable::begin, StringTable::end
---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: BasicBlock getFirstNonPHI methods refactored to return iterators
OLD_API: const Instruction *getFirstNonPHIOrDbg(bool SkipPseudoOp = true) const; Instruction *getFirstNonPHIOrDbg(bool SkipPseudoOp = true)
NEW_API: InstListType::iterator getFirstNonPHIOrDbg(bool SkipPseudoOp = true); getFirstNonPHIOrDbgOrLifetime returns iterator
GREP_PATTERNS: getFirstNonPHIOrDbg, getFirstNonPHIOrDbgOrLifetime, getFirstNonPHI
---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: BasicBlock isEHPad now uses getFirstNonPHIIt instead of getFirstNonPHI
OLD_API: bool isEHPad() const { return getFirstNonPHI()->isEHPad(); }
NEW_API: bool isEHPad() const { return getFirstNonPHIIt()->isEHPad(); }
GREP_PATTERNS: isEHPad, getFirstNonPHIIt
---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: DebugProgramInstruction now has insertBefore, insertAfter, moveBefore, moveAfter methods
OLD_API: (no insertion/movement methods)
NEW_API: void insertBefore(self_iterator InsertBefore); void insertAfter(self_iterator InsertAfter); void moveBefore(self_iterator MoveBefore); void moveAfter(self_iterator MoveAfter)
GREP_PATTERNS: DebugProgramInstruction, insertBefore, insertAfter, moveBefore, moveAfter
---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Instruction now has insertAfter, moveBefore, moveBeforePreserving, moveAfter methods
OLD_API: (no iterator-based insertion/movement methods)
NEW_API: void insertAfter(InstListType::iterator InsertPos); void moveBefore(InstListType::iterator InsertPos); void moveBeforePreserving(InstListType::iterator I); void moveAfter(InstListType::iterator MovePos)
GREP_PATTERNS: Instruction::insertAfter, Instruction::moveBefore, Instruction::moveBeforePreserving, Instruction::moveAfter
---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: GlobalValue PointerType constructor now requires context parameter
OLD_API: Constant(PointerType::get(Ty, AddressSpace), VTy, AllocInfo)
NEW_API: Constant(PointerType::get(Ty->getContext(), AddressSpace), VTy, AllocInfo)
GREP_PATTERNS: PointerType::get
---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: PassManagerInternal Checker template now uses std::remove_cv_t
OLD_API: template <typename T> struct Checker : CheckerBase, T {}
NEW_API: template <typename T> struct Checker : CheckerBase, std::remove_cv_t<T> {}
GREP_PATTERNS: PassManagerInternal, Checker
---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: PatternMatch now includes XorLike_match struct and m_c_XorLike function
OLD_API: (no XorLike pattern)
NEW_API: struct XorLike_match; inline auto m_c_XorLike(const LHS &L, const RHS &R)
GREP_PATTERNS: XorLike_match, m_c_XorLike
---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: AArch64BuildAttributes header refactored with new enums and helper functions
OLD_API: (minimal header)
NEW_API: enum VendorID; enum SubsectionOptional; enum SubsectionType; enum PauthABITags; enum FeatureAndBitsTags; enum FeatureAndBitsFlag; getVendorName; getVendorID; getOptionalStr; getOptionalID; getTypeStr; getTypeID; getPauthABITagsStr; getPauthABITagsID; getFeatureAndBitsTagsStr; getFeatureAndBitsTagsID
GREP_PATTERNS: AArch64BuildAttributes, VendorID, SubsectionOptional, SubsectionType, PauthABITags, FeatureAndBitsTags
---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: MathExtras constants now use hexadecimal floating-point literals
OLD_API: constexpr double e = 2.7182818284590452354; constexpr float ef = 2.71828183F
NEW_API: constexpr double e = 0x1.5bf0a8b145769P+1; constexpr float ef = 0x1.5bf0a8P+1F
GREP_PATTERNS: MathExtras, constexpr double e, constexpr float ef
---
CATEGORY: breaking
COMPONENT: llvm
SUMMARY: YAMLTraits error methods now use override keyword
OLD_API: std::error_code error();
NEW_API: std::error_code error() override;
GREP_PATTERNS: YAMLTraits, error()
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: VectorToLLVM conversion pass now includes VectorTransforms header
OLD_API: (no VectorTransforms include)
NEW_API: #include "mlir/Dialect/Vector/Transforms/VectorTransforms.h"
GREP_PATTERNS: ConvertVectorToLLVMPass, VectorTransforms
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: NVVM dialect now includes ModuleTranslation header
OLD_API: (no ModuleTranslation include)
NEW_API: #include "mlir/Target/LLVMIR/ModuleTranslation.h"
GREP_PATTERNS: NVVMDialect, ModuleTranslation
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: EmitC dialect now has getDefaultDialect static methods
OLD_API: (no getDefaultDialect)
NEW_API: static ::llvm::StringRef getDefaultDialect()
GREP_PATTERNS: EmitC, getDefaultDialect
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IRDL dialect documentation updated with named regions instead of numbered
OLD_API: Region `%r0`, Region `%r1`, Region `%r2`, Region `%r3`
NEW_API: Region `foo`, Region `bar`, Region `baz`, Region `qux`
GREP_PATTERNS: IRDL, Region
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: ROCDL dialect adds new Mfma_OO and LDS_Read_Tr intrinsic op classes
OLD_API: (no Mfma_OO_IntrOp or LDS_Read_Tr_IntrOp)
NEW_API: class ROCDL_Mfma_OO_IntrOp; class ROCDL_LDS_Read_Tr_IntrOp
GREP_PATTERNS: ROCDL_Mfma_OO_IntrOp, ROCDL_LDS_Read_Tr_IntrOp
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: SPIRV dialect adds header guard define
OLD_API: (no header guard)
NEW_API: #define MLIR_DIALECT_SPIRV_PRIMITIVE_OPS
GREP_PATTERNS: SPIRV, PRIMITIVE_OPS
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: CMake AddMLIR module documentation updated for EXCLUDE_FROM_LIBMLIR option
OLD_API: (minimal documentation)
NEW_API: (expanded documentation with mlir_target_link_libraries guidance)
GREP_PATTERNS: EXCLUDE_FROM_LIBMLIR, mlir_target_link_libraries
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: CMake AddMLIRPython module removed PRE_BUILD from custom command
OLD_API: add_custom_command(OUTPUT ... PRE_BUILD ...)
NEW_API: add_custom_command(OUTPUT ... COMMENT ...)
GREP_PATTERNS: add_custom_command, PRE_BUILD
---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: CMake AddMLIRPython module now respects MLIR_DISABLE_CONFIGURE_PYTHON_DEV_PACKAGES
OLD_API: if (LLVM_COMPILER_IS_GCC_COMPATIBLE OR CLANG_CL)
NEW_API: if (NOT MLIR_DISABLE_CONFIGURE_PYTHON_DEV_PACKAGES AND (LLVM_COMPILER_IS_GCC_COMPATIBLE OR CLANG_CL))
GREP_PATTERNS: MLIR_DISABLE_CONFIGURE_PYTHON_DEV_PACKAGES, nanobind-static