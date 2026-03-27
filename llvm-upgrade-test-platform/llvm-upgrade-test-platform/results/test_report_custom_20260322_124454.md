# LLVM 升级测试报告

**升级工具:** llvm-upgrader (custom)
**生成时间:** 2026-03-22 12:44 CST

## 汇总

| 指标 | 值 |
|------|-----|
| 总实例数 | 10 |
| 通过 | 9 |
| 失败 | 1 |
| 通过率 | 90.00% |
| 构建成功率 | 100.00% |
| 测试通过率 | 90.00% |
| 平均升级次数 | 1.7 |
| 平均耗时 (秒) | 617 |
| 总耗时 (秒) | 6174 |

## 按仓库统计

| 仓库 | 总数 | 通过 | 通过率 |
|------|------|------|--------|
| openxla/stablehlo | 10 | 9 | 90.00% |

## 详细结果

| Instance ID | 仓库 | 状态 | 升级次数 | 构建 | 测试 | 耗时 | 开始时间 | 结束时间 |
|-------------|------|------|----------|------|------|------|----------|----------|
| openxla__stablehlo-9018c682b99e | openxla/stablehlo | fail | 3 | PASS | FAIL | 1283s | 2026-03-22 11:01:58 | 2026-03-22 11:23:21 |
| openxla__stablehlo-69d6dae46e1c | openxla/stablehlo | pass | 2 | PASS | PASS | 764s | 2026-03-22 11:23:21 | 2026-03-22 11:36:06 |
| openxla__stablehlo-9df3b5564c21 | openxla/stablehlo | pass | 1 | PASS | PASS | 571s | 2026-03-22 11:36:06 | 2026-03-22 11:45:37 |
| openxla__stablehlo-955fa7e6e3b0 | openxla/stablehlo | pass | 1 | PASS | PASS | 393s | 2026-03-22 11:45:37 | 2026-03-22 11:52:10 |
| openxla__stablehlo-8c4c3d6961f1 | openxla/stablehlo | pass | 1 | PASS | PASS | 372s | 2026-03-22 11:52:10 | 2026-03-22 11:58:22 |
| openxla__stablehlo-20a9bc1604ec | openxla/stablehlo | pass | 1 | PASS | PASS | 465s | 2026-03-22 11:58:22 | 2026-03-22 12:06:07 |
| openxla__stablehlo-ba4ab03e44cb | openxla/stablehlo | pass | 2 | PASS | PASS | 568s | 2026-03-22 12:06:07 | 2026-03-22 12:15:36 |
| openxla__stablehlo-889764690ccc | openxla/stablehlo | pass | 2 | PASS | PASS | 522s | 2026-03-22 12:15:36 | 2026-03-22 12:24:17 |
| openxla__stablehlo-630c315b1d28 | openxla/stablehlo | pass | 1 | PASS | PASS | 714s | 2026-03-22 12:24:17 | 2026-03-22 12:36:11 |
| openxla__stablehlo-63246aea4a03 | openxla/stablehlo | pass | 3 | PASS | PASS | 523s | 2026-03-22 12:36:11 | 2026-03-22 12:44:54 |

## 修改文件详情

### openxla__stablehlo-9018c682b99e (fail)

修改了 3 个文件：

- `build_tools/llvm_version.txt`
- `stablehlo/dialect/StablehloOps.td`
- `stablehlo/tools/CMakeLists.txt`

### openxla__stablehlo-69d6dae46e1c (pass)

修改了 4 个文件：

- `build_tools/llvm_version.txt`
- `stablehlo/conversions/linalg/transforms/MapStablehloToScalarOp.h`
- `stablehlo/conversions/linalg/transforms/StablehloToLinalgConvolution.cpp`
- `stablehlo/conversions/linalg/transforms/StablehloToLinalgDotProduct.cpp`

### openxla__stablehlo-9df3b5564c21 (pass)

修改了 3 个文件：

- `build_tools/llvm_version.txt`
- `stablehlo/dialect/StablehloOps.cpp`
- `stablehlo/dialect/TypeInference.cpp`

### openxla__stablehlo-955fa7e6e3b0 (pass)

修改了 1 个文件：

- `build_tools/llvm_version.txt`

### openxla__stablehlo-8c4c3d6961f1 (pass)

修改了 1 个文件：

- `build_tools/llvm_version.txt`

### openxla__stablehlo-20a9bc1604ec (pass)

修改了 1 个文件：

- `build_tools/llvm_version.txt`

### openxla__stablehlo-ba4ab03e44cb (pass)

修改了 2 个文件：

- `build_tools/llvm_version.txt`
- `stablehlo/tests/transforms/stablehlo_convert_to_signless.mlir`

### openxla__stablehlo-889764690ccc (pass)

修改了 2 个文件：

- `build_tools/llvm_version.txt`
- `stablehlo/transforms/optimization/StablehloAggressiveSimplification.cpp`

### openxla__stablehlo-630c315b1d28 (pass)

修改了 10 个文件：

- `CMakeLists.txt`
- `build_tools/llvm_version.txt`
- `stablehlo/tests/TestUtils.cpp`
- `stablehlo/transforms/StablehloCanonicalizeDynamism.cpp`
- `stablehlo/transforms/StablehloCompatibilityExpander.cpp`
- `stablehlo/transforms/StablehloComplexMathExpander.cpp`
- `stablehlo/transforms/StablehloLegalizeQDQToQuantizedOp.cpp`
- `stablehlo/transforms/StablehloLegalizeQuantizedOpToQDQ.cpp`
- `stablehlo/transforms/StablehloRefineShapes.cpp`
- `stablehlo/transforms/StablehloWrapInComposite.cpp`

### openxla__stablehlo-63246aea4a03 (pass)

修改了 5 个文件：

- `build_tools/llvm_version.txt`
- `stablehlo/conversions/linalg/transforms/TypeConversion.cpp`
- `stablehlo/dialect/VhloAttrs.td`
- `stablehlo/dialect/VhloTypes.cpp`
- `stablehlo/transforms/conversions/TypeConversion.cpp`

## 失败详情

### openxla__stablehlo-9018c682b99e
```
                                                                 
           INFO         out|                                                                                  
           INFO         out| Testing Time: 1.11s                                                              
           INFO         out|                                                                                  
           INFO         out| Total Discovered Tests: 246                                             
```
