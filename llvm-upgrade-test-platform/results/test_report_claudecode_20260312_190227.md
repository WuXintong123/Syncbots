# LLVM 升级测试报告

**升级工具:** Claude Code
**生成时间:** 2026-03-12 19:02 CST

## 汇总

| 指标 | 值 |
|------|-----|
| 总实例数 | 10 |
| 通过 | 10 |
| 失败 | 0 |
| 通过率 | 100.00% |
| 构建成功率 | 100.00% |
| 测试通过率 | 100.00% |
| 平均升级次数 | 1.3 |
| 平均耗时 (秒) | 1027 |
| 总耗时 (秒) | 10275 |

## 按仓库统计

| 仓库 | 总数 | 通过 | 通过率 |
|------|------|------|--------|
| openxla/stablehlo | 10 | 10 | 100.00% |

## 详细结果

| Instance ID | 仓库 | 状态 | 升级次数 | 构建 | 测试 | 耗时 | 开始时间 | 结束时间 |
|-------------|------|------|----------|------|------|------|----------|----------|
| openxla__stablehlo-127d2f238010 | openxla/stablehlo | pass | 2 | PASS | PASS | 1481s | 2026-03-11 22:23:50 | 2026-03-11 22:48:31 |
| openxla__stablehlo-d496423cdb7f | openxla/stablehlo | pass | 1 | PASS | PASS | 992s | 2026-03-11 22:48:31 | 2026-03-11 23:05:04 |
| openxla__stablehlo-1ef9e390b529 | openxla/stablehlo | pass | 1 | PASS | PASS | 817s | 2026-03-11 23:05:04 | 2026-03-11 23:18:41 |
| openxla__stablehlo-96acdcb7724f | openxla/stablehlo | pass | 1 | PASS | PASS | 988s | 2026-03-11 23:18:41 | 2026-03-11 23:35:09 |
| openxla__stablehlo-3f27c53c20b9 | openxla/stablehlo | pass | 1 | PASS | PASS | 697s | 2026-03-12 17:13:04 | 2026-03-12 17:24:41 |
| openxla__stablehlo-127d2f238010 | openxla/stablehlo | pass | 3 | PASS | PASS | 1976s | 2026-03-12 17:34:06 | 2026-03-12 18:07:03 |
| openxla__stablehlo-d496423cdb7f | openxla/stablehlo | pass | 1 | PASS | PASS | 955s | 2026-03-12 18:07:03 | 2026-03-12 18:22:58 |
| openxla__stablehlo-1ef9e390b529 | openxla/stablehlo | pass | 1 | PASS | PASS | 969s | 2026-03-12 18:22:58 | 2026-03-12 18:39:08 |
| openxla__stablehlo-96acdcb7724f | openxla/stablehlo | pass | 1 | PASS | PASS | 556s | 2026-03-12 18:39:08 | 2026-03-12 18:48:24 |
| openxla__stablehlo-3f27c53c20b9 | openxla/stablehlo | pass | 1 | PASS | PASS | 843s | 2026-03-12 18:48:24 | 2026-03-12 19:02:27 |

## 修改文件详情

### openxla__stablehlo-127d2f238010 (pass)

无文件修改

### openxla__stablehlo-d496423cdb7f (pass)

无文件修改

### openxla__stablehlo-1ef9e390b529 (pass)

无文件修改

### openxla__stablehlo-96acdcb7724f (pass)

无文件修改

### openxla__stablehlo-3f27c53c20b9 (pass)

修改了 1 个文件：

- `build_tools/llvm_version.txt`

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

修改了 4 个文件：

- `build_tools/llvm_version.txt`
- `stablehlo/conversions/linalg/tests/miscellaneous.mlir`
- `stablehlo/conversions/linalg/tests/pointwise.mlir`
- `stablehlo/conversions/linalg/transforms/StablehloLegalizeToLinalg.cpp`
