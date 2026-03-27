# LLVM 升级测试报告

**升级工具:** llvm-upgrader (custom)
**生成时间:** 2026-03-17 14:00 CST

## 汇总

| 指标 | 值 |
|------|-----|
| 总实例数 | 5 |
| 通过 | 4 |
| 失败 | 1 |
| 通过率 | 80.00% |
| 构建成功率 | 100.00% |
| 测试通过率 | 80.00% |
| 平均升级次数 | 1.2 |
| 平均耗时 (秒) | 553 |
| 总耗时 (秒) | 2767 |

## 按仓库统计

| 仓库 | 总数 | 通过 | 通过率 |
|------|------|------|--------|
| openxla/stablehlo | 5 | 4 | 80.00% |

## 详细结果

| Instance ID | 仓库 | 状态 | 升级次数 | 构建 | 测试 | 耗时 | 开始时间 | 结束时间 |
|-------------|------|------|----------|------|------|------|----------|----------|
| openxla__stablehlo-127d2f238010 | openxla/stablehlo | fail | 2 | PASS | FAIL | 772s | 2026-03-17 13:14:11 | 2026-03-17 13:27:03 |
| openxla__stablehlo-d496423cdb7f | openxla/stablehlo | pass | 1 | PASS | PASS | 493s | 2026-03-17 13:27:03 | 2026-03-17 13:35:16 |
| openxla__stablehlo-1ef9e390b529 | openxla/stablehlo | pass | 1 | PASS | PASS | 503s | 2026-03-17 13:35:16 | 2026-03-17 13:43:39 |
| openxla__stablehlo-96acdcb7724f | openxla/stablehlo | pass | 1 | PASS | PASS | 490s | 2026-03-17 13:43:39 | 2026-03-17 13:51:49 |
| openxla__stablehlo-3f27c53c20b9 | openxla/stablehlo | pass | 1 | PASS | PASS | 508s | 2026-03-17 13:51:50 | 2026-03-17 14:00:18 |

## 修改文件详情

### openxla__stablehlo-127d2f238010 (fail)

修改了 1 个文件：

- `build_tools/llvm_version.txt`

### openxla__stablehlo-d496423cdb7f (pass)

修改了 1 个文件：

- `build_tools/llvm_version.txt`

### openxla__stablehlo-1ef9e390b529 (pass)

修改了 2 个文件：

- `WORKSPACE.bazel`
- `build_tools/llvm_version.txt`

### openxla__stablehlo-96acdcb7724f (pass)

修改了 1 个文件：

- `build_tools/llvm_version.txt`

### openxla__stablehlo-3f27c53c20b9 (pass)

修改了 1 个文件：

- `build_tools/llvm_version.txt`

## 失败详情

### openxla__stablehlo-127d2f238010
```
       out| FAILED: [code=1]                                              
                    stablehlo/tests/CMakeFiles/check-stablehlo-tests                       
                    /home/wuxintong/SyncBots/stablehlo/build/stablehlo/tests/CMakeFiles/che
                    ck-stablehlo-tests                                                     
           INFO         out| cd /home/wuxintong/SyncBots/stablehlo/build/stablehlo/tests &&
                    /home/wuxintong/SyncBots/stablehlo/ll
```
