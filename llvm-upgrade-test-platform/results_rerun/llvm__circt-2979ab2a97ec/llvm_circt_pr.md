# LLVM Upgrade: 76bebb5be9da → b63a9b7a3cdc

## Overview
This is a **major LLVM upgrade** that includes several breaking changes across MLIR dialects (LLVM, NVVM, SPIRV, XeGPU, and EmitC). These changes require updates to dialect operations and conversion utilities.

## Breaking Changes

### 1. LLVM Dialect: Intrinsic Call Attributes
**Impact:** LLVM IR intrinsic call attributes now require explicit `arg_attrs` and `res_attrs` fields.

- **Old API:** LLVMDialect ops without `arg_attrs`/`res_attrs`
- **New API:** LLVMDialect ops with `OptionalAttr<DictArrayAttr>:$arg_attrs` and `OptionalAttr<DictArrayAttr>:$res_attrs`
- **Action Required:** Update LLVM dialect operation definitions in `LLVMOpBase.td`

### 2. NVVM Dialect: stmatrix Intrinsic
**Impact:** NVVM `stmatrix` intrinsic now requires an element type attribute.

- **Old API:** `stmatrix` op without `eltType`
- **New API:** `stmatrix` op with `OptionalAttr<LdStMatrixEltType>:$eltType`
- **Action Required:** Update `NVVMOps.td` and any code generating `stmatrix`/`ldmatrix` operations

### 3. SPIRV Dialect: Struct-Level Decorations
**Impact:** SPIRV struct types now support decorations at the struct level via `StructDecorationInfo`.

- **Old API:** `spirv::StructType` without `structDecorations` parameter
- **New API:** `spirv::StructType` with `ArrayRef<StructDecorationInfo> structDecorations` parameter
- **Action Required:** Update struct type construction calls; review `SPIRVTypes.h` and `getStructDecorations()` usage

### 4. SPIRV Conversion: Float Type Emulation
**Impact:** SPIRV conversion now supports emulating unsupported float types.

- **Old API:** `SPIRVConversionOptions` without `emulateUnsupportedFloatTypes`
- **New API:** `SPIRVConversionOptions` with `bool emulateUnsupportedFloatTypes{true}`
- **Action Required:** Review SPIRV conversion passes in `SPIRVConversion.h`

### 5. XeGPU Dialect: Raw Pointer Support & Chunk Size
**Impact:** XeGPU load/store/prefetch ops now support raw pointers and chunk size attributes.

- **Old API:** `xegpu.load/store/prefetch` without `chunk_size` and raw pointer support
- **New API:** Operations with `Optional<XeGPU_OffsetType>:$offsets`, `OptionalAttr<I64Attr>:$chunk_size`, and `XeGPU_GatherScatterSourceType` supporting `UI64`
- **Action Required:** Update `XeGPUOps.td`; review `getSourceType()` and `getTensorDesc()` usage

### 6. EmitC Dialect: Variable Op Attribute Change
**Impact:** EmitC `variable` op now uses `initial_value` instead of `attrs`.

- **Old API:** EmitC `variable` with `OptionalAttr<...>:$attrs`
- **New API:** EmitC `variable` with `initial_value` field
- **Action Required:** Update EmitC variable operation definitions and any code generating these ops

## Files Modified
- `llvm` (submodule update)
- `tools/circt-lsp-server/CMakeLists.txt`

## Migration Checklist
- [ ] Review and update LLVM dialect operations for `arg_attrs`/`res_attrs`
- [ ] Update NVVM `stmatrix` operations with `eltType` attribute
- [ ] Migrate SPIRV struct type construction to include `structDecorations`
- [ ] Review SPIRV conversion options for float type emulation
- [ ] Update XeGPU operations for raw pointer and chunk size support
- [ ] Migrate EmitC variable ops from `attrs` to `initial_value`
- [ ] Run full test suite to validate changes