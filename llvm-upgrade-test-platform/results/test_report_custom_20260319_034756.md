# LLVM 升级测试报告

**升级工具:** llvm-upgrader (custom)
**生成时间:** 2026-03-19 03:47 CST

## 汇总

| 指标 | 值 |
|------|-----|
| 总实例数 | 10 |
| 通过 | 10 |
| 失败 | 0 |
| 通过率 | 100.00% |
| 构建成功率 | 100.00% |
| 测试通过率 | 100.00% |
| 平均升级次数 | 1.2 |
| 平均耗时 (秒) | 582 |
| 总耗时 (秒) | 5816 |

## 按仓库统计

| 仓库 | 总数 | 通过 | 通过率 |
|------|------|------|--------|
| llvm/circt | 10 | 10 | 100.00% |

## 详细结果

| Instance ID | 仓库 | 状态 | 升级次数 | 构建 | 测试 | 耗时 | 开始时间 | 结束时间 |
|-------------|------|------|----------|------|------|------|----------|----------|
| llvm__circt-55a94d57d34e | llvm/circt | pass | 1 | PASS | PASS | 586s | 2026-03-19 02:11:00 | 2026-03-19 02:20:46 |
| llvm__circt-4b301e0eb4bc | llvm/circt | pass | 1 | PASS | PASS | 566s | 2026-03-19 02:20:46 | 2026-03-19 02:30:12 |
| llvm__circt-6f4b00993453 | llvm/circt | pass | 1 | PASS | PASS | 564s | 2026-03-19 02:30:12 | 2026-03-19 02:39:36 |
| llvm__circt-61accbeb4405 | llvm/circt | pass | 1 | PASS | PASS | 499s | 2026-03-19 02:39:36 | 2026-03-19 02:47:55 |
| llvm__circt-13840773fda7 | llvm/circt | pass | 2 | PASS | PASS | 815s | 2026-03-19 02:47:55 | 2026-03-19 03:01:30 |
| llvm__circt-c3b3ab7d7f16 | llvm/circt | pass | 1 | PASS | PASS | 477s | 2026-03-19 03:01:30 | 2026-03-19 03:09:27 |
| llvm__circt-d405610aa15f | llvm/circt | pass | 2 | PASS | PASS | 802s | 2026-03-19 03:09:27 | 2026-03-19 03:22:49 |
| llvm__circt-3f3b55927cb0 | llvm/circt | pass | 1 | PASS | PASS | 517s | 2026-03-19 03:22:49 | 2026-03-19 03:31:26 |
| llvm__circt-708e0183c78a | llvm/circt | pass | 1 | PASS | PASS | 524s | 2026-03-19 03:31:26 | 2026-03-19 03:40:10 |
| llvm__circt-e6db790d5c6e | llvm/circt | pass | 1 | PASS | PASS | 466s | 2026-03-19 03:40:10 | 2026-03-19 03:47:56 |

## 修改文件详情

### llvm__circt-55a94d57d34e (pass)

修改了 1 个文件：

- `llvm`

### llvm__circt-4b301e0eb4bc (pass)

修改了 3 个文件：

- `CMakeLists.txt`
- `lib/Dialect/FIRRTL/Transforms/ResolvePaths.cpp`
- `llvm`

### llvm__circt-6f4b00993453 (pass)

修改了 1 个文件：

- `llvm`

### llvm__circt-61accbeb4405 (pass)

修改了 1 个文件：

- `llvm`

### llvm__circt-13840773fda7 (pass)

修改了 2 个文件：

- `lib/Dialect/FIRRTL/Transforms/AssignOutputDirs.cpp`
- `llvm`

### llvm__circt-c3b3ab7d7f16 (pass)

修改了 1 个文件：

- `llvm`

### llvm__circt-d405610aa15f (pass)

修改了 2 个文件：

- `lib/Conversion/SCFToCalyx/SCFToCalyx.cpp`
- `llvm`

### llvm__circt-3f3b55927cb0 (pass)

修改了 1 个文件：

- `llvm`

### llvm__circt-708e0183c78a (pass)

修改了 2 个文件：

- `llvm`
- `tools/arcilator/arcilator.cpp`

### llvm__circt-e6db790d5c6e (pass)

修改了 1 个文件：

- `llvm`
