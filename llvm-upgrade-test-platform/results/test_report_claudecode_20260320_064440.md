# LLVM 升级测试报告

**升级工具:** Claude Code
**生成时间:** 2026-03-20 06:44 CST

## 汇总

| 指标 | 值 |
|------|-----|
| 总实例数 | 9 |
| 通过 | 8 |
| 失败 | 1 |
| 通过率 | 88.89% |
| 构建成功率 | 100.00% |
| 测试通过率 | 88.89% |
| 平均升级次数 | 1.4 |
| 平均耗时 (秒) | 727 |
| 总耗时 (秒) | 6545 |

## 按仓库统计

| 仓库 | 总数 | 通过 | 通过率 |
|------|------|------|--------|
| openxla/stablehlo | 9 | 8 | 88.89% |

## 详细结果

| Instance ID | 仓库 | 状态 | 升级次数 | 构建 | 测试 | 耗时 | 开始时间 | 结束时间 |
|-------------|------|------|----------|------|------|------|----------|----------|
| openxla__stablehlo-9018c682b99e | openxla/stablehlo | fail | 3 | PASS | FAIL | 1635s | 2026-03-20 04:55:34 | 2026-03-20 05:22:49 |
| openxla__stablehlo-69d6dae46e1c | openxla/stablehlo | pass | 3 | PASS | PASS | 669s | 2026-03-20 05:22:49 | 2026-03-20 05:33:57 |
| openxla__stablehlo-9df3b5564c21 | openxla/stablehlo | pass | 1 | PASS | PASS | 785s | 2026-03-20 05:33:57 | 2026-03-20 05:47:02 |
| openxla__stablehlo-955fa7e6e3b0 | openxla/stablehlo | pass | 1 | PASS | PASS | 384s | 2026-03-20 05:47:02 | 2026-03-20 05:53:27 |
| openxla__stablehlo-8c4c3d6961f1 | openxla/stablehlo | pass | 1 | PASS | PASS | 566s | 2026-03-20 05:53:27 | 2026-03-20 06:02:54 |
| openxla__stablehlo-20a9bc1604ec | openxla/stablehlo | pass | 1 | PASS | PASS | 751s | 2026-03-20 06:02:54 | 2026-03-20 06:15:25 |
| openxla__stablehlo-ba4ab03e44cb | openxla/stablehlo | pass | 1 | PASS | PASS | 543s | 2026-03-20 06:15:25 | 2026-03-20 06:24:27 |
| openxla__stablehlo-889764690ccc | openxla/stablehlo | pass | 1 | PASS | PASS | 567s | 2026-03-20 06:24:28 | 2026-03-20 06:33:54 |
| openxla__stablehlo-630c315b1d28 | openxla/stablehlo | pass | 1 | PASS | PASS | 646s | 2026-03-20 06:33:54 | 2026-03-20 06:44:40 |

## 修改文件详情

### openxla__stablehlo-9018c682b99e (fail)

修改了 14 个文件：

- `build_tools/llvm_version.txt`
- `stablehlo/dialect/StablehloOps.td`
- `stablehlo/tests/vhlo/vhlo_to_version_downgrade_invalid.0_16_0.mlir`
- `stablehlo/tests/vhlo/vhlo_to_version_downgrade_invalid.0_9_0.mlir`
- `stablehlo/tests/vhlo/vhlo_to_version_downgrade_invalid.1_11_0.mlir`
- `stablehlo/tests/vhlo/vhlo_to_version_downgrade_invalid.1_1_0.mlir`
- `stablehlo/tests/vhlo/vhlo_to_version_downgrade_invalid.1_2_0.mlir`
- `stablehlo/tests/vhlo/vhlo_to_version_downgrade_invalid.1_4_0.mlir`
- `stablehlo/tests/vhlo/vhlo_to_version_downgrade_invalid.1_5_0.mlir`
- `stablehlo/tests/vhlo/vhlo_to_version_downgrade_invalid.1_6_0.mlir`
- `stablehlo/tests/vhlo/vhlo_to_version_downgrade_invalid.1_7_0.mlir`
- `stablehlo/tests/vhlo/vhlo_to_version_downgrade_invalid.1_8_0.mlir`
- `stablehlo/tests/vhlo/vhlo_to_version_downgrade_invalid.1_9_0.mlir`
- `stablehlo/tools/CMakeLists.txt`

### openxla__stablehlo-69d6dae46e1c (pass)

修改了 4 个文件：

- `build_tools/llvm_version.txt`
- `stablehlo/conversions/linalg/transforms/MapStablehloToScalarOp.h`
- `stablehlo/conversions/linalg/transforms/StablehloToLinalgConvolution.cpp`
- `stablehlo/conversions/linalg/transforms/StablehloToLinalgDotProduct.cpp`

### openxla__stablehlo-9df3b5564c21 (pass)

修改了 1 个文件：

- `build_tools/llvm_version.txt`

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

修改了 1 个文件：

- `build_tools/llvm_version.txt`

### openxla__stablehlo-630c315b1d28 (pass)

修改了 9 个文件：

- `build_tools/llvm_version.txt`
- `stablehlo/tests/TestUtils.cpp`
- `stablehlo/transforms/StablehloCanonicalizeDynamism.cpp`
- `stablehlo/transforms/StablehloCompatibilityExpander.cpp`
- `stablehlo/transforms/StablehloComplexMathExpander.cpp`
- `stablehlo/transforms/StablehloLegalizeQDQToQuantizedOp.cpp`
- `stablehlo/transforms/StablehloLegalizeQuantizedOpToQDQ.cpp`
- `stablehlo/transforms/StablehloRefineShapes.cpp`
- `stablehlo/transforms/StablehloWrapInComposite.cpp`

## 失败详情

### openxla__stablehlo-9018c682b99e
```
-- Testing: 246 tests, 192 workers --
Testing:  0.. 10.. 20.. 30.. 40
FAIL: STABLEHLO_TESTS_SUITE :: transforms/stablehlo_refine_shapes.mlir (206 of 246)
******************** TEST 'STABLEHLO_TESTS_SUITE :: transforms/stablehlo_refine_shapes.mlir' FAILED ********************
Exit Code: 1

Command Output (stderr):
--
/home/wuxintong/SyncBots/stablehlo/build/bin/stablehlo-opt --stablehlo-refine-shapes --split-input-file --verify-diagnostics /home/wuxintong/SyncBots/stablehlo/stablehlo/tests/transfo
```
