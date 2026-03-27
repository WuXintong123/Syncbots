# LLVM 升级测试报告

**升级工具:** Claude Code
**生成时间:** 2026-03-14 17:34 CST

## 汇总

| 指标 | 值 |
|------|-----|
| 总实例数 | 5 |
| 通过 | 5 |
| 失败 | 0 |
| 通过率 | 100.00% |
| 构建成功率 | 100.00% |
| 测试通过率 | 100.00% |
| 平均升级次数 | 1.8 |
| 平均耗时 (秒) | 920 |
| 总耗时 (秒) | 4602 |

## 按仓库统计

| 仓库 | 总数 | 通过 | 通过率 |
|------|------|------|--------|
| llvm/torch-mlir | 5 | 5 | 100.00% |

## 详细结果

| Instance ID | 仓库 | 状态 | 升级次数 | 构建 | 测试 | 耗时 | 开始时间 | 结束时间 |
|-------------|------|------|----------|------|------|------|----------|----------|
| llvm__torch-mlir-867eb3904bed | llvm/torch-mlir | pass | 1 | PASS | PASS | 641s | 2026-03-14 16:17:22 | 2026-03-14 16:28:04 |
| llvm__torch-mlir-55c638e8a9b8 | llvm/torch-mlir | pass | 2 | PASS | PASS | 684s | 2026-03-14 16:28:04 | 2026-03-14 16:39:28 |
| llvm__torch-mlir-22a68fd1f521 | llvm/torch-mlir | pass | 3 | PASS | PASS | 1580s | 2026-03-14 16:39:28 | 2026-03-14 17:05:48 |
| llvm__torch-mlir-3497c24a745f | llvm/torch-mlir | pass | 2 | PASS | PASS | 1197s | 2026-03-14 17:05:48 | 2026-03-14 17:25:45 |
| llvm__torch-mlir-389541fb9ddd | llvm/torch-mlir | pass | 1 | PASS | PASS | 500s | 2026-03-14 17:25:45 | 2026-03-14 17:34:05 |

## 修改文件详情

### llvm__torch-mlir-867eb3904bed (pass)

修改了 1 个文件：

- `externals/llvm-project`

### llvm__torch-mlir-55c638e8a9b8 (pass)

修改了 3 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `test/CMakeLists.txt`

### llvm__torch-mlir-22a68fd1f521 (pass)

修改了 5 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `lib/Conversion/TorchToTosa/TorchToTosa.cpp`
- `test/CMakeLists.txt`
- `test/Conversion/TorchToTosa/basic.mlir`

### llvm__torch-mlir-3497c24a745f (pass)

修改了 8 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `lib/Dialect/TMTensor/Transforms/Bufferize.cpp`
- `lib/Dialect/Torch/Transforms/InlineGlobalSlots.cpp`
- `lib/RefBackend/RefBackend.cpp`
- `test/CMakeLists.txt`
- `test/Dialect/TMTensor/bufferize.mlir`
- `test/RefBackend/mlprogram-bufferize.mlir`

### llvm__torch-mlir-389541fb9ddd (pass)

修改了 1 个文件：

- `externals/llvm-project`
