# LLVM 升级测试报告

**升级工具:** llvm-upgrader (custom)
**生成时间:** 2026-03-22 11:01 CST

## 汇总

| 指标 | 值 |
|------|-----|
| 总实例数 | 3 |
| 通过 | 3 |
| 失败 | 0 |
| 通过率 | 100.00% |
| 构建成功率 | 100.00% |
| 测试通过率 | 100.00% |
| 平均升级次数 | 1.0 |
| 平均耗时 (秒) | 578 |
| 总耗时 (秒) | 1735 |

## 按仓库统计

| 仓库 | 总数 | 通过 | 通过率 |
|------|------|------|--------|
| llvm/circt | 3 | 3 | 100.00% |

## 详细结果

| Instance ID | 仓库 | 状态 | 升级次数 | 构建 | 测试 | 耗时 | 开始时间 | 结束时间 |
|-------------|------|------|----------|------|------|------|----------|----------|
| llvm__circt-6e3cbf1a159a | llvm/circt | pass | 1 | PASS | PASS | 818s | 2026-03-22 10:33:03 | 2026-03-22 10:46:41 |
| llvm__circt-06c3902a6542 | llvm/circt | pass | 1 | PASS | PASS | 500s | 2026-03-22 10:46:41 | 2026-03-22 10:55:01 |
| llvm__circt-d07c799f6022 | llvm/circt | pass | 1 | PASS | PASS | 417s | 2026-03-22 10:55:01 | 2026-03-22 11:01:58 |

## 修改文件详情

### llvm__circt-6e3cbf1a159a (pass)

修改了 13 个文件：

- `lib/Conversion/LoopScheduleToCalyx/LoopScheduleToCalyx.cpp`
- `lib/Conversion/SCFToCalyx/SCFToCalyx.cpp`
- `lib/Dialect/AIG/Transforms/LowerWordToBits.cpp`
- `lib/Dialect/Arc/Transforms/ArcCanonicalizer.cpp`
- `lib/Dialect/Calyx/Transforms/AffinePloopUnparallelize.cpp`
- `lib/Dialect/Handshake/Transforms/LowerExtmemToHW.cpp`
- `lib/Dialect/Kanagawa/Transforms/KanagawaPassPipelines.cpp`
- `lib/Reduce/GenericReductions.cpp`
- `lib/Support/Passes.cpp`
- `lib/Transforms/MemoryBanking.cpp`
- `llvm`
- `tools/hlstool/hlstool.cpp`
- `tools/kanagawatool/kanagawatool.cpp`

### llvm__circt-06c3902a6542 (pass)

修改了 6 个文件：

- `lib/Conversion/ArcToLLVM/LowerArcToLLVM.cpp`
- `lib/Conversion/SMTToZ3LLVM/LowerSMTToZ3LLVM.cpp`
- `lib/Dialect/ESI/Passes/ESILowerTypes.cpp`
- `lib/Tools/circt-bmc/LowerToBMC.cpp`
- `lib/Tools/circt-lec/ConstructLEC.cpp`
- `llvm`

### llvm__circt-d07c799f6022 (pass)

修改了 1 个文件：

- `llvm`
