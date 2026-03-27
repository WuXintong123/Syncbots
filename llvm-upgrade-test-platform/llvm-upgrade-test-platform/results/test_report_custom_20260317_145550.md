# LLVM 升级测试报告

**升级工具:** llvm-upgrader (custom)
**生成时间:** 2026-03-17 14:55 CST

## 汇总

| 指标 | 值 |
|------|-----|
| 总实例数 | 1 |
| 通过 | 0 |
| 失败 | 1 |
| 通过率 | 0.00% |
| 构建成功率 | 100.00% |
| 测试通过率 | 0.00% |
| 平均升级次数 | 1.0 |
| 平均耗时 (秒) | 12 |
| 总耗时 (秒) | 12 |

## 按仓库统计

| 仓库 | 总数 | 通过 | 通过率 |
|------|------|------|--------|
| openxla/stablehlo | 1 | 0 | 0.00% |

## 详细结果

| Instance ID | 仓库 | 状态 | 升级次数 | 构建 | 测试 | 耗时 | 开始时间 | 结束时间 |
|-------------|------|------|----------|------|------|------|----------|----------|
| openxla__stablehlo-127d2f238010 | openxla/stablehlo | fail | 1 | PASS | FAIL | 12s | 2026-03-17 14:55:37 | 2026-03-17 14:55:49 |

## 修改文件详情

### openxla__stablehlo-127d2f238010 (fail)

无文件修改

## 失败详情

### openxla__stablehlo-127d2f238010
```
       │
                    │ /home/wuxintong/miniconda3/envs/torch2.8/lib/python3.11/site-packag │
                    │ es/openai/_base_client.py:1070 in request                           │
                    │                                                                     │
                    │   1067 │   │   │   │   │   err.response.read()                      │
                    │   1068 │   │   │   │                                                │
                    │   1069 │ 
```
