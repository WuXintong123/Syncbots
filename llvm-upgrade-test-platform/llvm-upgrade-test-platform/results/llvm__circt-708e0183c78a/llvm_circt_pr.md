# [LLVM Upgrade] Major update from 8f7dfc689c47 to 681ecae9133b

This PR upgrades LLVM to commit `681ecae9133b`, bringing several breaking changes that require code adaptations in CIRCT.

## 🔧 Key Changes

### MLIR ExecutionEngine API Changes
- **Breaking**: ExecutionEngine initialization has been split from constructor into explicit method
- Updated from `mlirExecutionEngineCreate` to `mlirExecutionEngineCreate + mlirExecutionEngineInitialize`
- Modified `tools/arcilator/arcilator.cpp` to use the new two-step initialization pattern

### MLIR IntegerRelation Enhancements
- **New APIs**: Added `addLocalModulo` method for modular arithmetic operations
- **New APIs**: Added `iterVarKind` method for variable iteration support

### LLVM Core Changes
- **Removed**: `LLVM_EXPERIMENTAL_KEY_INSTRUCTIONS` compile definition
- **Removed**: `__SHORT_FILE__` compile definitions from source processing
- **API Change**: Removed `APFloat::getExactLog2` method, use `APFloat::getExactLog2Abs` instead

### Build System Updates
- **New**: Added `LIBC_THREAD_MODE=LIBC_THREAD_MODE_SINGLE` definition when threads are disabled in libcxx

## 📁 Modified Files
- `llvm` (submodule update)
- `tools/arcilator/arcilator.cpp` (ExecutionEngine API adaptation)

## ⚠️ Breaking Changes
This is a **major upgrade** with multiple breaking changes. Projects depending on CIRCT should:
1. Update ExecutionEngine usage to use the new two-step initialization
2. Replace any usage of removed LLVM APIs with their new equivalents
3. Review build configurations for removed compile definitions

## 🧪 Testing
- [ ] All existing tests pass with the new LLVM version
- [ ] Arcilator functionality verified with updated ExecutionEngine API
- [ ] Build system changes validated across supported platforms