# LLVM 升级测试报告

**升级工具:** llvm-upgrader (custom)
**生成时间:** 2026-03-19 07:12 CST

## 汇总

| 指标 | 值 |
|------|-----|
| 总实例数 | 10 |
| 通过 | 9 |
| 失败 | 1 |
| 通过率 | 90.00% |
| 构建成功率 | 90.00% |
| 测试通过率 | 100.00% |
| 平均升级次数 | 1.6 |
| 平均耗时 (秒) | 556 |
| 总耗时 (秒) | 5560 |

## 按仓库统计

| 仓库 | 总数 | 通过 | 通过率 |
|------|------|------|--------|
| openxla/stablehlo | 10 | 9 | 90.00% |

## 详细结果

| Instance ID | 仓库 | 状态 | 升级次数 | 构建 | 测试 | 耗时 | 开始时间 | 结束时间 |
|-------------|------|------|----------|------|------|------|----------|----------|
| openxla__stablehlo-127d2f238010 | openxla/stablehlo | pass | 3 | PASS | PASS | 1088s | 2026-03-19 05:40:18 | 2026-03-19 05:58:26 |
| openxla__stablehlo-d496423cdb7f | openxla/stablehlo | pass | 1 | PASS | PASS | 431s | 2026-03-19 05:58:26 | 2026-03-19 06:05:38 |
| openxla__stablehlo-1ef9e390b529 | openxla/stablehlo | pass | 1 | PASS | PASS | 446s | 2026-03-19 06:05:38 | 2026-03-19 06:13:04 |
| openxla__stablehlo-96acdcb7724f | openxla/stablehlo | pass | 1 | PASS | PASS | 432s | 2026-03-19 06:13:04 | 2026-03-19 06:20:16 |
| openxla__stablehlo-3f27c53c20b9 | openxla/stablehlo | pass | 1 | PASS | PASS | 424s | 2026-03-19 06:20:16 | 2026-03-19 06:27:20 |
| openxla__stablehlo-baaf7475f892 | openxla/stablehlo | fail | 3 | FAIL | N/A | 897s | 2026-03-19 06:27:20 | 2026-03-19 06:42:17 |
| openxla__stablehlo-4227a87e42cd | openxla/stablehlo | pass | 2 | PASS | PASS | 466s | 2026-03-19 06:42:18 | 2026-03-19 06:50:04 |
| openxla__stablehlo-0a4440a5c8de | openxla/stablehlo | pass | 2 | PASS | PASS | 515s | 2026-03-19 06:50:04 | 2026-03-19 06:58:38 |
| openxla__stablehlo-be61781ab8e7 | openxla/stablehlo | pass | 1 | PASS | PASS | 436s | 2026-03-19 06:58:38 | 2026-03-19 07:05:54 |
| openxla__stablehlo-54ed073f70da | openxla/stablehlo | pass | 1 | PASS | PASS | 425s | 2026-03-19 07:05:54 | 2026-03-19 07:12:59 |

## 修改文件详情

### openxla__stablehlo-127d2f238010 (pass)

修改了 3 个文件：

- `build_tools/llvm_version.txt`
- `stablehlo/tests/chlo/chlo_legalize_to_stablehlo.mlir`
- `stablehlo/transforms/StablehloRefineShapes.cpp`

### openxla__stablehlo-d496423cdb7f (pass)

修改了 1 个文件：

- `build_tools/llvm_version.txt`

### openxla__stablehlo-1ef9e390b529 (pass)

修改了 1 个文件：

- `build_tools/llvm_version.txt`

### openxla__stablehlo-96acdcb7724f (pass)

修改了 1 个文件：

- `build_tools/llvm_version.txt`

### openxla__stablehlo-3f27c53c20b9 (pass)

修改了 1 个文件：

- `build_tools/llvm_version.txt`

### openxla__stablehlo-baaf7475f892 (fail)

修改了 8 个文件：

- `build_tools/llvm_version.txt`
- `stablehlo/dialect/Base.td`
- `stablehlo/dialect/StablehloAttrs.td`
- `stablehlo/transforms/ChloDecompositionPatterns.td`
- `stablehlo/transforms/StablehloCompatibilityExpanderPatterns.td`
- `stablehlo/transforms/StablehloComplexMathExpanderPatterns.td`
- `stablehlo/transforms/StablehloLegalizeDeprecatedOpsPatterns.td`
- `stablehlo/transforms/optimization/StablehloAggressiveSimplificationPatterns.td`

### openxla__stablehlo-4227a87e42cd (pass)

修改了 2 个文件：

- `build_tools/llvm_version.txt`
- `stablehlo/tests/interpret/probe.mlir`

### openxla__stablehlo-0a4440a5c8de (pass)

修改了 3 个文件：

- `build_tools/llvm_version.txt`
- `stablehlo/conversions/tosa/transforms/StablehloQuantLegalizeToTosaRescale.cpp`
- `stablehlo/conversions/tosa/transforms/TosaRescaleLegalizeToStablehlo.cpp`

### openxla__stablehlo-be61781ab8e7 (pass)

修改了 1 个文件：

- `build_tools/llvm_version.txt`

### openxla__stablehlo-54ed073f70da (pass)

修改了 1 个文件：

- `build_tools/llvm_version.txt`

## 失败详情

### openxla__stablehlo-baaf7475f892
```
                                                 
                    stablehlo/transforms/CMakeFiles/obj.StablehloPasses.dir/VhloLegalizeToStablehlo.cpp.o              
           INFO         out| [160/195] Building CXX object                                                             
                    stablehlo/transforms/CMakeFiles/obj.StablehloPasses.dir/StablehloLegalizeToVhlo.cpp.o              
[06:41:56] INFO         out| [161/195] Building CXX object stablehlo/dialect/CMakeFiles/ob
```
