# LLVM 升级测试报告

**升级工具:** Claude Code
**生成时间:** 2026-03-13 22:55 CST

## 汇总

| 指标 | 值 |
|------|-----|
| 总实例数 | 5 |
| 通过 | 4 |
| 失败 | 1 |
| 通过率 | 80.00% |
| 构建成功率 | 80.00% |
| 测试通过率 | 80.00% |
| 平均升级次数 | 2.0 |
| 平均耗时 (秒) | 1476 |
| 总耗时 (秒) | 7381 |

## 按仓库统计

| 仓库 | 总数 | 通过 | 通过率 |
|------|------|------|--------|
| llvm/circt | 5 | 4 | 80.00% |

## 详细结果

| Instance ID | 仓库 | 状态 | 升级次数 | 构建 | 测试 | 耗时 | 开始时间 | 结束时间 |
|-------------|------|------|----------|------|------|------|----------|----------|
| llvm__circt-55a94d57d34e | llvm/circt | fail | 3 | FAIL | FAIL | 2208s | 2026-03-13 20:52:41 | 2026-03-13 21:29:29 |
| llvm__circt-4b301e0eb4bc | llvm/circt | pass | 1 | PASS | PASS | 975s | 2026-03-13 21:29:29 | 2026-03-13 21:45:44 |
| llvm__circt-6f4b00993453 | llvm/circt | pass | 2 | PASS | PASS | 1635s | 2026-03-13 21:45:44 | 2026-03-13 22:12:59 |
| llvm__circt-61accbeb4405 | llvm/circt | pass | 1 | PASS | PASS | 805s | 2026-03-13 22:12:59 | 2026-03-13 22:26:24 |
| llvm__circt-13840773fda7 | llvm/circt | pass | 3 | PASS | PASS | 1758s | 2026-03-13 22:26:24 | 2026-03-13 22:55:42 |

## 修改文件详情

### llvm__circt-55a94d57d34e (fail)

修改了 4 个文件：

- `include/circt/Dialect/Calyx/Calyx.td`
- `include/circt/Dialect/SSP/SSPOps.td`
- `lib/Dialect/Calyx/Export/CalyxEmitter.cpp`
- `llvm`

### llvm__circt-4b301e0eb4bc (pass)

修改了 1 个文件：

- `llvm`

### llvm__circt-6f4b00993453 (pass)

修改了 5 个文件：

- `lib/Conversion/MooreToCore/CMakeLists.txt`
- `lib/Conversion/MooreToCore/MooreToCore.cpp`
- `lib/Transforms/CMakeLists.txt`
- `lib/Transforms/FlattenMemRefs.cpp`
- `llvm`

### llvm__circt-61accbeb4405 (pass)

修改了 1 个文件：

- `llvm`

### llvm__circt-13840773fda7 (pass)

修改了 4 个文件：

- `lib/Conversion/ImportVerilog/Expressions.cpp`
- `lib/Dialect/FIRRTL/Transforms/AssignOutputDirs.cpp`
- `llvm`
- `test/Dialect/Seq/hw-memsim.mlir`

## 失败详情

### llvm__circt-55a94d57d34e
```
[510/893] Building CXX object tools/mlir/lib/CAPI/Conversion/CMakeFiles/obj.MLIRCAPIConversion.dir/Passes.cpp.o
[511/893] Building CXX object tools/llvm-jitlink/CMakeFiles/llvm-jitlink.dir/llvm-jitlink.cpp.o
[512/893] Building CXX object tools/mlir/test/lib/Dialect/Transform/CMakeFiles/MLIRTestTransformDialect.dir/TestTransformDialectExtension.cpp.o
[513/893] Building CXX object tools/mlir/lib/ExecutionEngine/CMakeFiles/mlir_c_runner_utils.dir/SparseTensorRuntime.cpp.o
[514/893] Building CXX obj
```
