# LLVM 升级测试报告

**升级工具:** llvm-upgrader (custom)
**生成时间:** 2026-03-18 22:39 CST

## 汇总

| 指标 | 值 |
|------|-----|
| 总实例数 | 1 |
| 通过 | 0 |
| 失败 | 1 |
| 通过率 | 0.00% |
| 构建成功率 | 100.00% |
| 测试通过率 | 0.00% |
| 平均升级次数 | 3.0 |
| 平均耗时 (秒) | 1279 |
| 总耗时 (秒) | 1279 |

## 按仓库统计

| 仓库 | 总数 | 通过 | 通过率 |
|------|------|------|--------|
| openxla/stablehlo | 1 | 0 | 0.00% |

## 详细结果

| Instance ID | 仓库 | 状态 | 升级次数 | 构建 | 测试 | 耗时 | 开始时间 | 结束时间 |
|-------------|------|------|----------|------|------|------|----------|----------|
| openxla__stablehlo-127d2f238010 | openxla/stablehlo | fail | 3 | PASS | FAIL | 1279s | 2026-03-18 22:17:48 | 2026-03-18 22:39:07 |

## 修改文件详情

### openxla__stablehlo-127d2f238010 (fail)

修改了 3 个文件：

- `build_tools/llvm_version.txt`
- `stablehlo/tests/chlo/chlo_legalize_to_stablehlo.mlir`
- `stablehlo/transforms/StablehloRefineShapes.cpp`

## 失败详情

### openxla__stablehlo-127d2f238010
```
                                                  
           INFO         out|                                                                                           
           INFO         out| Testing Time: 1.19s                                                                       
           INFO         out|                                                                                           
           INFO         out| Total Discovered Tests: 250                                 
```
