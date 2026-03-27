# LLVM 升级测试报告

**升级工具:** Claude Code
**生成时间:** 2026-03-13 14:38 CST

## 汇总

| 指标 | 值 |
|------|-----|
| 总实例数 | 3 |
| 通过 | 3 |
| 失败 | 0 |
| 通过率 | 100.00% |
| 构建成功率 | 100.00% |
| 测试通过率 | 100.00% |
| 平均升级次数 | 1.7 |
| 平均耗时 (秒) | 993 |
| 总耗时 (秒) | 2979 |

## 按仓库统计

| 仓库 | 总数 | 通过 | 通过率 |
|------|------|------|--------|
| triton-lang/triton | 3 | 3 | 100.00% |

## 详细结果

| Instance ID | 仓库 | 状态 | 升级次数 | 构建 | 测试 | 耗时 | 开始时间 | 结束时间 |
|-------------|------|------|----------|------|------|------|----------|----------|
| triton-lang__triton-d8da7c998c75 | triton-lang/triton | pass | 1 | PASS | PASS | 902s | 2026-03-13 13:48:49 | 2026-03-13 14:03:50 |
| triton-lang__triton-2446c2f91a87 | triton-lang/triton | pass | 2 | PASS | PASS | 1100s | 2026-03-13 14:03:50 | 2026-03-13 14:22:10 |
| triton-lang__triton-28e7587c5f67 | triton-lang/triton | pass | 2 | PASS | PASS | 978s | 2026-03-13 14:22:10 | 2026-03-13 14:38:28 |

## 修改文件详情

### triton-lang__triton-d8da7c998c75 (pass)

修改了 1 个文件：

- `cmake/llvm-hash.txt`

### triton-lang__triton-2446c2f91a87 (pass)

修改了 2 个文件：

- `cmake/llvm-hash.txt`
- `lib/Conversion/TritonToTritonGPU/RelayoutTritonGPU.cpp`

### triton-lang__triton-28e7587c5f67 (pass)

修改了 2 个文件：

- `cmake/llvm-hash.txt`
- `test/Conversion/warp_specialize_to_llvm.mlir`
