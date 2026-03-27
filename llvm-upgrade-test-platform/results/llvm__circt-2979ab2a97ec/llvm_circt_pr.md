# Upgrade LLVM to b63a9b7a3cdc

## Summary

This is a **major version upgrade** of LLVM from `76bebb5be9da` to `b63a9b7a3cdc`. The upgrade includes several breaking changes across MLIR dialects that require updates to CIRCT's dialect definitions and implementations.

## Breaking Changes

### 1. LLVM IR Intrinsic Call Attributes
**Impact:** LLVMOpBase operations now require explicit `arg_attrs` and `res_attrs` parameters.
- **Old:** `OptionalAttr<ArrayAttr>:$op_bundle_tags`
- **New:** `(ins OptionalAttr<DictArrayAttr>:$arg_attrs, OptionalAttr<DictArrayAttr>:$res_attrs), OptionalAttr<ArrayAttr>:$op_bundle_tags`

### 2. SPIR-V Struct Decorations
**Impact:** SPIR-V struct decoration API extended with `StructDecorationInfo`.
- **Old:** `ArrayRef<MemberDecorationInfo> memberDecorations = {}`
- **New:** Added `ArrayRef<StructDecorationInfo> structDecorations = {}`

### 3. EmitC Dialect Variable Attributes
**Impact:** Variable initial value representation changed.
- **Old:** `OptionalAttr<AnyAttr>:$attrs`
- **New:** `OptionalAttr<EmitC_OpaqueOrTypedAttr>:$initial_value`

### 4. LLVM Module-Level Assembly
**Impact:** New accessor method for module-level assembly attributes.
- **New:** `static StringRef getModuleLevelAsmAttrName() { return "llvm.module_asm"; }`

### 5. NVVM stmatrix Intrinsics
**Impact:** stmatrix operations now use `LdStMatrixEltType` enum with operand translation.
- **Old:** Direct size queries via `getSources().size()`
- **New:** Requires `moduleTranslation.lookupValues()` and `getStMatrixIntrinsicId()` with layout, size, shape, and element type parameters

### 6. XeGPU Dialect Enhancements
**Impact:** XeGPU operations now support raw pointer sources and chunk size configuration.
- **New:** `Optional<XeGPU_OffsetType>: $offsets`, `OptionalAttr<I64Attr>: $chunk_size`, and `Type getSourceTy()` method

## Files Modified

- Dialect operation definitions (`.td` files):
  - `include/circt/Dialect/Arc/ArcOps.td`
  - `include/circt/Dialect/Handshake/HandshakeOps.td`
  - `include/circt/Dialect/Kanagawa/KanagawaOps.td`
  - `include/circt/Dialect/SV/SVStatements.td`
  - `include/circt/Dialect/Sim/SimOps.td`
  - `include/circt/Dialect/SystemC/SystemCStatements.td`
- Build configuration: `tools/circt-lsp-server/CMakeLists.txt`
- LLVM submodule: `llvm`

## Migration Notes

Users should review their custom LLVM dialect operations and ensure they comply with the new attribute requirements, particularly for intrinsic calls and struct decorations.