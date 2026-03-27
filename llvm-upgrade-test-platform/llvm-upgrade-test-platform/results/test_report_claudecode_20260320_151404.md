# LLVM 升级测试报告

**升级工具:** Claude Code
**生成时间:** 2026-03-20 15:14 CST

## 汇总

| 指标 | 值 |
|------|-----|
| 总实例数 | 1 |
| 通过 | 1 |
| 失败 | 0 |
| 通过率 | 100.00% |
| 构建成功率 | 100.00% |
| 测试通过率 | 100.00% |
| 平均升级次数 | 2.0 |
| 平均耗时 (秒) | 487 |
| 总耗时 (秒) | 487 |

## 按仓库统计

| 仓库 | 总数 | 通过 | 通过率 |
|------|------|------|--------|
| openxla/stablehlo | 1 | 1 | 100.00% |

## 详细结果

| Instance ID | 仓库 | 状态 | 升级次数 | 构建 | 测试 | 耗时 | 开始时间 | 结束时间 |
|-------------|------|------|----------|------|------|------|----------|----------|
| openxla__stablehlo-63246aea4a03 | openxla/stablehlo | pass | 2 | PASS | PASS | 487s | 2026-03-20 15:05:57 | 2026-03-20 15:14:04 |

## 修改文件详情

### openxla__stablehlo-63246aea4a03 (pass)

修改了 5 个文件：

- `build_tools/llvm_version.txt`
- `stablehlo/conversions/linalg/transforms/TypeConversion.cpp`
- `stablehlo/dialect/VhloAttrs.td`
- `stablehlo/dialect/VhloTypes.cpp`
- `stablehlo/transforms/conversions/TypeConversion.cpp`
