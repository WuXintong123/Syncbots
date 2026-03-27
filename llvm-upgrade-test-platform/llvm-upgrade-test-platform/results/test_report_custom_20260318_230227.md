# LLVM 升级测试报告

**升级工具:** llvm-upgrader (custom)
**生成时间:** 2026-03-18 23:02 CST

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
| 平均耗时 (秒) | 460 |
| 总耗时 (秒) | 460 |

## 按仓库统计

| 仓库 | 总数 | 通过 | 通过率 |
|------|------|------|--------|
| openxla/stablehlo | 1 | 1 | 100.00% |

## 详细结果

| Instance ID | 仓库 | 状态 | 升级次数 | 构建 | 测试 | 耗时 | 开始时间 | 结束时间 |
|-------------|------|------|----------|------|------|------|----------|----------|
| openxla__stablehlo-127d2f238010 | openxla/stablehlo | pass | 2 | PASS | PASS | 460s | 2026-03-18 22:54:48 | 2026-03-18 23:02:27 |

## 修改文件详情

### openxla__stablehlo-127d2f238010 (pass)

修改了 3 个文件：

- `build_tools/llvm_version.txt`
- `stablehlo/tests/chlo/chlo_legalize_to_stablehlo.mlir`
- `stablehlo/transforms/StablehloRefineShapes.cpp`
