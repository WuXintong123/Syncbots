# LLVM Changelog Analysis
**From:** c6a892e0ed82
**To:** 9deb08a30196

## Breaking Changes

- **[mlir]** Removed deprecated isa/dyn_cast/cast member functions from AffineExpr
  - Old: `AffineExpr::isa<U>(), AffineExpr::dyn_cast<U>(), AffineExpr::dyn_cast_or_null<U>(), AffineExpr::cast<U>()`
  - New: `llvm::isa<U>(affineExpr), llvm::dyn_cast<U>(affineExpr), llvm::dyn_cast_or_null<U>(affineExpr), llvm::cast<U>(affineExpr)`
  - Grep patterns: AffineExpr::isa, AffineExpr::dyn_cast, AffineExpr::cast
- **[mlir]** Removed deprecated isa/dyn_cast/cast member functions from Attribute
  - Old: `Attribute::isa<U>(), Attribute::isa_and_nonnull<U>(), Attribute::dyn_cast<U>(), Attribute::dyn_cast_or_null<U>(), Attribute::cast<U>()`
  - New: `llvm::isa<U>(attr), llvm::isa_and_nonnull<U>(attr), llvm::dyn_cast<U>(attr), llvm::dyn_cast_or_null<U>(attr), llvm::cast<U>(attr)`
  - Grep patterns: Attribute::isa, Attribute::dyn_cast, Attribute::cast, Attribute::isa_and_nonnull
- **[mlir]** Removed deprecated isa/dyn_cast/cast member functions from Type
  - Old: `Type::isa<U>(), Type::isa_and_nonnull<U>(), Type::dyn_cast<U>(), Type::dyn_cast_or_null<U>(), Type::cast<U>()`
  - New: `llvm::isa<U>(type), llvm::isa_and_nonnull<U>(type), llvm::dyn_cast<U>(type), llvm::dyn_cast_or_null<U>(type), llvm::cast<U>(type)`
  - Grep patterns: Type::isa, Type::dyn_cast, Type::cast, Type::isa_and_nonnull
- **[mlir]** Removed deprecated isa/dyn_cast/cast member functions from Location
  - Old: `Location::isa<U>(), Location::dyn_cast<U>(), Location::cast<U>()`
  - New: `llvm::isa<U>(loc), llvm::dyn_cast<U>(loc), llvm::cast<U>(loc)`
  - Grep patterns: Location::isa, Location::dyn_cast, Location::cast
- **[mlir]** Removed deprecated isa/dyn_cast/cast member functions from Value
  - Old: `Value::isa<U>(), Value::dyn_cast<U>(), Value::dyn_cast_or_null<U>(), Value::cast<U>()`
  - New: `llvm::isa<U>(value), llvm::dyn_cast<U>(value), llvm::dyn_cast_or_null<U>(value), llvm::cast<U>(value)`
  - Grep patterns: Value::isa, Value::dyn_cast, Value::cast
- **[mlir]** Removed deprecated isa/dyn_cast/cast member functions from PDLL AST types
  - Old: `PDLLType::isa<U>(), PDLLType::dyn_cast<U>(), PDLLType::dyn_cast_or_null<U>(), PDLLType::cast<U>()`
  - New: `llvm::isa<U>(type), llvm::dyn_cast<U>(type), llvm::dyn_cast_or_null<U>(type), llvm::cast<U>(type)`
  - Grep patterns: dyn_cast<
- **[mlir]** EnumProp now takes EnumInfo parameter instead of string storage type
  - Old: `class EnumProp<string storageTypeParam, string desc = "", string default = "">`
  - New: `class EnumProp<EnumInfo enumInfo>`
  - Grep patterns: EnumProp<, EnumProperty<
- **[mlir]** IntegerOverflowFlags changed from I32BitEnumAttr to I32BitEnum with new property form
  - Old: `def IntegerOverflowFlags : I32BitEnumAttr<...> with genSpecializedAttr = 0`
  - New: `def IntegerOverflowFlags : I32BitEnum<...> with LLVM_IntegerOverflowFlagsProp : NamedEnumPropWithAttrForm`
  - Grep patterns: IntegerOverflowFlags, I32BitEnumAttr, I32BitEnumAttrCase
- **[mlir]** AArch64 intrinsic class names changed from SME2 to SVE2 for vector operations
  - Old: `class SME2_VG2_Multi_Imm_Intrinsic, class SME2_VG4_Multi_Imm_Intrinsic, etc.`
  - New: `class SVE2_VG2_Multi_Imm_Intrinsic, class SVE2_VG4_Multi_Imm_Intrinsic, etc.`
  - Grep patterns: SME2_VG2_Multi, SME2_VG4_Multi, SME2_CVT, SME2_BFMLS, SME2_FP8_CVT
- **[llvm]** Removed isIEEE() member function from APFloat and Type
  - Old: `APFloat::isIEEE(), Type::isIEEE()`
  - New: `APFloat::hasSignBitInMSB(const fltSemantics &) static function`
  - Grep patterns: isIEEE(), hasSignBitInMSB
- **[llvm]** Removed Name field from ELFAttributes header
  - Old: `StringRef Name; in ELFAttributes`
  - New: `(field removed, use alternative API)`
  - Grep patterns: ELFAttributes, StringRef Name
- **[cmake]** TableGen CMake flag handling changed for MLIR_SRC_SHARDER
  - Old: `if (MSVC AND project STREQUAL LLVM)`
  - New: `if (MSVC AND NOT "${project}" STREQUAL "MLIR_SRC_SHARDER")`
  - Grep patterns: LLVM_TABLEGEN_FLAGS, long-string-literals

## Raw LLM Analysis

---
CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Removed deprecated isa/dyn_cast/cast member functions from AffineExpr
OLD_API: AffineExpr::isa<U>(), AffineExpr::dyn_cast<U>(), AffineExpr::dyn_cast_or_null<U>(), AffineExpr::cast<U>()
NEW_API: llvm::isa<U>(affineExpr), llvm::dyn_cast<U>(affineExpr), llvm::dyn_cast_or_null<U>(affineExpr), llvm::cast<U>(affineExpr)
GREP_PATTERNS: AffineExpr::isa, AffineExpr::dyn_cast, AffineExpr::cast
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Removed deprecated isa/dyn_cast/cast member functions from Attribute
OLD_API: Attribute::isa<U>(), Attribute::isa_and_nonnull<U>(), Attribute::dyn_cast<U>(), Attribute::dyn_cast_or_null<U>(), Attribute::cast<U>()
NEW_API: llvm::isa<U>(attr), llvm::isa_and_nonnull<U>(attr), llvm::dyn_cast<U>(attr), llvm::dyn_cast_or_null<U>(attr), llvm::cast<U>(attr)
GREP_PATTERNS: Attribute::isa, Attribute::dyn_cast, Attribute::cast, Attribute::isa_and_nonnull
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Removed deprecated isa/dyn_cast/cast member functions from Type
OLD_API: Type::isa<U>(), Type::isa_and_nonnull<U>(), Type::dyn_cast<U>(), Type::dyn_cast_or_null<U>(), Type::cast<U>()
NEW_API: llvm::isa<U>(type), llvm::isa_and_nonnull<U>(type), llvm::dyn_cast<U>(type), llvm::dyn_cast_or_null<U>(type), llvm::cast<U>(type)
GREP_PATTERNS: Type::isa, Type::dyn_cast, Type::cast, Type::isa_and_nonnull
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Removed deprecated isa/dyn_cast/cast member functions from Location
OLD_API: Location::isa<U>(), Location::dyn_cast<U>(), Location::cast<U>()
NEW_API: llvm::isa<U>(loc), llvm::dyn_cast<U>(loc), llvm::cast<U>(loc)
GREP_PATTERNS: Location::isa, Location::dyn_cast, Location::cast
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Removed deprecated isa/dyn_cast/cast member functions from Value
OLD_API: Value::isa<U>(), Value::dyn_cast<U>(), Value::dyn_cast_or_null<U>(), Value::cast<U>()
NEW_API: llvm::isa<U>(value), llvm::dyn_cast<U>(value), llvm::dyn_cast_or_null<U>(value), llvm::cast<U>(value)
GREP_PATTERNS: Value::isa, Value::dyn_cast, Value::cast
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: Removed deprecated isa/dyn_cast/cast member functions from PDLL AST types
OLD_API: PDLLType::isa<U>(), PDLLType::dyn_cast<U>(), PDLLType::dyn_cast_or_null<U>(), PDLLType::cast<U>()
NEW_API: llvm::isa<U>(type), llvm::dyn_cast<U>(type), llvm::dyn_cast_or_null<U>(type), llvm::cast<U>(type)
GREP_PATTERNS: isa<, dyn_cast<, cast<
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: EnumProp now takes EnumInfo parameter instead of string storage type
OLD_API: class EnumProp<string storageTypeParam, string desc = "", string default = "">
NEW_API: class EnumProp<EnumInfo enumInfo>
GREP_PATTERNS: EnumProp<, EnumProperty<
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: IntegerOverflowFlags changed from I32BitEnumAttr to I32BitEnum with new property form
OLD_API: def IntegerOverflowFlags : I32BitEnumAttr<...> with genSpecializedAttr = 0
NEW_API: def IntegerOverflowFlags : I32BitEnum<...> with LLVM_IntegerOverflowFlagsProp : NamedEnumPropWithAttrForm
GREP_PATTERNS: IntegerOverflowFlags, I32BitEnumAttr, I32BitEnumAttrCase
---

CATEGORY: breaking
COMPONENT: mlir
SUMMARY: AArch64 intrinsic class names changed from SME2 to SVE2 for vector operations
OLD_API: class SME2_VG2_Multi_Imm_Intrinsic, class SME2_VG4_Multi_Imm_Intrinsic, etc.
NEW_API: class SVE2_VG2_Multi_Imm_Intrinsic, class SVE2_VG4_Multi_Imm_Intrinsic, etc.
GREP_PATTERNS: SME2_VG2_Multi, SME2_VG4_Multi, SME2_CVT, SME2_BFMLS, SME2_FP8_CVT
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Removed isIEEE() member function from APFloat and Type
OLD_API: APFloat::isIEEE(), Type::isIEEE()
NEW_API: APFloat::hasSignBitInMSB(const fltSemantics &) static function
GREP_PATTERNS: isIEEE(), hasSignBitInMSB
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Removed Name field from ELFAttributes header
OLD_API: StringRef Name; in ELFAttributes
NEW_API: (field removed, use alternative API)
GREP_PATTERNS: ELFAttributes, StringRef Name
---

CATEGORY: breaking
COMPONENT: llvm
SUMMARY: Added ulittle8_t type alias to Endian.h
OLD_API: (no ulittle8_t)
NEW_API: using ulittle8_t = ...
GREP_PATTERNS: ulittle8_t
---

CATEGORY: breaking
COMPONENT: cmake
SUMMARY: TableGen CMake flag handling changed for MLIR_SRC_SHARDER
OLD_API: if (MSVC AND project STREQUAL LLVM)
NEW_API: if (MSVC AND NOT "${project}" STREQUAL "MLIR_SRC_SHARDER")
GREP_PATTERNS: MSVC, LLVM_TABLEGEN_FLAGS, long-string-literals
---