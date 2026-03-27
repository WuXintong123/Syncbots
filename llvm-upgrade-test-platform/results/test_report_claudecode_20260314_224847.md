# LLVM 升级测试报告

**升级工具:** Claude Code
**生成时间:** 2026-03-14 22:48 CST

## 汇总

| 指标 | 值 |
|------|-----|
| 总实例数 | 5 |
| 通过 | 4 |
| 失败 | 1 |
| 通过率 | 80.00% |
| 构建成功率 | 80.00% |
| 测试通过率 | 80.00% |
| 平均升级次数 | 2.0 |
| 平均耗时 (秒) | 1139 |
| 总耗时 (秒) | 5694 |

## 按仓库统计

| 仓库 | 总数 | 通过 | 通过率 |
|------|------|------|--------|
| openxla/stablehlo | 5 | 4 | 80.00% |

## 详细结果

| Instance ID | 仓库 | 状态 | 升级次数 | 构建 | 测试 | 耗时 | 开始时间 | 结束时间 |
|-------------|------|------|----------|------|------|------|----------|----------|
| openxla__stablehlo-baaf7475f892 | openxla/stablehlo | fail | 3 | FAIL | FAIL | 2347s | 2026-03-14 21:12:53 | 2026-03-14 21:52:00 |
| openxla__stablehlo-4227a87e42cd | openxla/stablehlo | pass | 2 | PASS | PASS | 658s | 2026-03-14 21:53:00 | 2026-03-14 22:03:57 |
| openxla__stablehlo-0a4440a5c8de | openxla/stablehlo | pass | 3 | PASS | PASS | 1586s | 2026-03-14 22:03:57 | 2026-03-14 22:30:23 |
| openxla__stablehlo-be61781ab8e7 | openxla/stablehlo | pass | 1 | PASS | PASS | 574s | 2026-03-14 22:30:24 | 2026-03-14 22:39:57 |
| openxla__stablehlo-54ed073f70da | openxla/stablehlo | pass | 1 | PASS | PASS | 530s | 2026-03-14 22:39:58 | 2026-03-14 22:48:47 |

## 修改文件详情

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
/home/wuxintong/SyncBots/stablehlo/llvm-project/llvm/include/llvm/Support/Casting.h:547:27: note:   template argument deduction/substitution failed:
/home/wuxintong/SyncBots/stablehlo/build/stablehlo/dialect/StablehloOps.cpp.inc:529: error: template argument 1 is invalid
  529 |   if (!(((((::llvm::isa<::mlir::RankedTensorType>(type))) && ([](::mlir::Type elementType) { return (((::llvm::isa<::mlir::Float4E2M1FNType>(elementType))) || ((::llvm::isa<::mlir::Float6E2M3FNType>(elementType))) || ((:
```
