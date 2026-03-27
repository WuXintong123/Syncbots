# LLVM 升级测试报告

**升级工具:** llvm-upgrader (custom)
**生成时间:** 2026-03-16 22:50 CST

## 汇总

| 指标 | 值 |
|------|-----|
| 总实例数 | 1 |
| 通过 | 1 |
| 失败 | 0 |
| 通过率 | 100.00% |
| 构建成功率 | 100.00% |
| 测试通过率 | 100.00% |
| 平均升级次数 | 1.0 |
| 平均耗时 (秒) | 544 |
| 总耗时 (秒) | 544 |

## 按仓库统计

| 仓库 | 总数 | 通过 | 通过率 |
|------|------|------|--------|
| llvm/torch-mlir | 1 | 1 | 100.00% |

## 详细结果

| Instance ID | 仓库 | 状态 | 升级次数 | 构建 | 测试 | 耗时 | 开始时间 | 结束时间 |
|-------------|------|------|----------|------|------|------|----------|----------|
| llvm__torch-mlir-1b221cd8cc3f | llvm/torch-mlir | pass | 1 | PASS | PASS | 544s | 2026-03-16 22:41:07 | 2026-03-16 22:50:11 |

## 修改文件详情

### llvm__torch-mlir-1b221cd8cc3f (pass)

修改了 5 个文件：

- `CMakeLists.txt`
- `externals/llvm-project`
- `include/torch-mlir/Dialect/Torch/IR/TorchOps.td`
- `lib/Dialect/Torch/IR/TorchOps.cpp`
- `test/CMakeLists.txt`
