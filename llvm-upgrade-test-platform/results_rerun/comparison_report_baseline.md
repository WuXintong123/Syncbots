# 工具改动 vs 原始改动 对比报告 (ED & LCS)

**生成时间:** 2026-03-26 20:38 CST
**过滤规则:** baseline
**实例数:** 45

## 指标说明

- **File Jaccard**: |共同文件| / |所有文件|，衡量文件集合重合度
- **Diff LCS**: 对每个文件的 diff 行序列计算 LCS / max(len)，衡量改动内容重合度
- **Diff ED**: 1 - EditDistance / max(len)，衡量改动行序列的编辑相似度
- **Global**: 将所有共同文件的 diff 行拼接后整体计算

## 汇总

| 指标 | 值 |
|------|-----|
| 总实例数 | 45 |
| 有 diff 可比 | 45 |
| 平均 File Jaccard | 0.4854 |
| 平均 Diff LCS (per-file) | 0.3432 |
| 平均 Diff ED (per-file) | 0.3368 |
| 平均 Global Diff LCS | 0.5760 |
| 平均 Global Diff ED | 0.5437 |

### 质量分桶

| 等级 | 条件 | 数量 | 占比 |
|------|------|------|------|
| exact | Jaccard=1.0 且 DiffLCS≥0.9 | 4 | 9% |
| high | Jaccard≥0.5 且 DiffLCS≥0.5 | 10 | 22% |
| medium | Jaccard≥0.3 或 DiffLCS≥0.3 | 15 | 33% |
| low | 其余 | 16 | 36% |
| no_diff | 无 diff 文件可比 | 0 | 0% |

## 详细对比

| Instance ID | Repo | 原始 | 工具 | 共同 | Jaccard | DiffLCS | DiffED | GlobLCS | GlobED |
|-------------|------|------|------|------|---------|---------|--------|---------|--------|
| iree-org__iree-26a89c30329b | iree-org/iree | 1 | 1 | 1 | 1.0000 | 0.6667 | 0.6667 | 0.6667 | 0.6667 |
| iree-org__iree-b3ef1d5708da | iree-org/iree | 7 | 6 | 6 | 0.8571 | 0.8571 | 0.8571 | 1.0000 | 1.0000 |
| iree-org__iree-ecfe2b07ed10 | iree-org/iree | 10 | 8 | 8 | 0.8000 | 0.6572 | 0.6422 | 0.6393 | 0.5738 |
| iree-org__iree-b5b943a2bf99 | iree-org/iree | 2 | 2 | 2 | 1.0000 | 0.7500 | 0.7500 | 0.6667 | 0.6667 |
| iree-org__iree-535c063a5445 | iree-org/iree | 1 | 1 | 1 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| iree-org__iree-32bb4783f730 | iree-org/iree | 6 | 4 | 4 | 0.6667 | 0.5500 | 0.5167 | 0.8485 | 0.8182 |
| llvm__circt-13840773fda7 | llvm/circt | 2 | 2 | 1 | 0.3333 | 0.3333 | 0.3333 | 1.0000 | 1.0000 |
| llvm__circt-d405610aa15f | llvm/circt | 10 | 12 | 9 | 0.6923 | 0.4195 | 0.4186 | 0.8023 | 0.7500 |
| llvm__torch-mlir-1b221cd8cc3f | llvm/torch-mlir | 2 | 6 | 2 | 0.3333 | 0.3103 | 0.3103 | 0.8919 | 0.8919 |
| llvm__torch-mlir-ac33bab4f3c1 | llvm/torch-mlir | 5 | 2 | 0 | 0.0000 | 0.0000 | 0.0000 | N/A | N/A |
| llvm__torch-mlir-77d0c3e2fc54 | llvm/torch-mlir | 4 | 5 | 3 | 0.5000 | 0.1225 | 0.1023 | 0.2308 | 0.1538 |
| llvm__torch-mlir-d7e34845a7bb | llvm/torch-mlir | 1 | 3 | 0 | 0.0000 | 0.2500 | 0.2500 | N/A | N/A |
| llvm__torch-mlir-867eb3904bed | llvm/torch-mlir | 0 | 2 | 0 | 0.0000 | 0.0000 | 0.0000 | N/A | N/A |
| llvm__torch-mlir-55c638e8a9b8 | llvm/torch-mlir | 1 | 2 | 1 | 0.5000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| llvm__torch-mlir-22a68fd1f521 | llvm/torch-mlir | 2 | 4 | 1 | 0.2000 | 0.0714 | 0.0429 | 0.3571 | 0.2143 |
| llvm__torch-mlir-3497c24a745f | llvm/torch-mlir | 9 | 7 | 5 | 0.4545 | 0.3394 | 0.3394 | 0.8333 | 0.8333 |
| llvm__torch-mlir-389541fb9ddd | llvm/torch-mlir | 0 | 2 | 0 | 0.0000 | 0.0000 | 0.0000 | N/A | N/A |
| openxla__stablehlo-127d2f238010 | openxla/stablehlo | 2 | 3 | 1 | 0.2500 | 0.2500 | 0.2500 | 1.0000 | 1.0000 |
| openxla__stablehlo-4227a87e42cd | openxla/stablehlo | 17 | 1 | 1 | 0.0588 | 0.0196 | 0.0196 | 0.3333 | 0.3333 |
| openxla__stablehlo-0a4440a5c8de | openxla/stablehlo | 20 | 10 | 2 | 0.0714 | 0.0364 | 0.0361 | 0.0400 | 0.0300 |
| llvm__torch-mlir-9f2ba5abaa85 | llvm/torch-mlir | 7 | 7 | 5 | 0.5556 | 0.2619 | 0.2532 | 0.1887 | 0.1792 |
| llvm__torch-mlir-1ea12dedec9f | llvm/torch-mlir | 5 | 6 | 4 | 0.5714 | 0.3250 | 0.3145 | 0.8891 | 0.8841 |
| llvm__torch-mlir-0bb263e99415 | llvm/torch-mlir | 5 | 4 | 2 | 0.2857 | 0.0475 | 0.0350 | 0.2402 | 0.0294 |
| llvm__torch-mlir-0eba539ef759 | llvm/torch-mlir | 1 | 8 | 1 | 0.1250 | 0.0139 | 0.0139 | 0.1111 | 0.1111 |
| llvm__torch-mlir-8b0bf2e2930c | llvm/torch-mlir | 1 | 5 | 1 | 0.2000 | 0.2209 | 0.2209 | 0.1047 | 0.1047 |
| llvm__torch-mlir-f5d15ab20e02 | llvm/torch-mlir | 0 | 2 | 0 | 0.0000 | 0.0000 | 0.0000 | N/A | N/A |
| llvm__circt-2979ab2a97ec | llvm/circt | 1 | 1 | 0 | 0.0000 | 0.0000 | 0.0000 | N/A | N/A |
| llvm__circt-5ee54acb0538 | llvm/circt | 2 | 54 | 1 | 0.0182 | 0.0145 | 0.0109 | 0.8000 | 0.6000 |
| llvm__circt-2b1b9fe24020 | llvm/circt | 3 | 1 | 1 | 0.3333 | 0.3333 | 0.3333 | 1.0000 | 1.0000 |
| llvm__circt-0ab5e06471c9 | llvm/circt | 3 | 8 | 3 | 0.3750 | 0.0625 | 0.0625 | 0.1875 | 0.0625 |
| llvm__circt-6e3cbf1a159a | llvm/circt | 11 | 12 | 11 | 0.9167 | 0.7250 | 0.7167 | 0.7692 | 0.7308 |
| llvm__circt-06c3902a6542 | llvm/circt | 8 | 5 | 5 | 0.6250 | 0.4955 | 0.4955 | 0.6875 | 0.6875 |
| openxla__stablehlo-69d6dae46e1c | openxla/stablehlo | 6 | 3 | 3 | 0.5000 | 0.1256 | 0.0923 | 0.2059 | 0.1176 |
| openxla__stablehlo-9df3b5564c21 | openxla/stablehlo | 5 | 3 | 1 | 0.1429 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| openxla__stablehlo-ba4ab03e44cb | openxla/stablehlo | 7 | 1 | 1 | 0.1429 | 0.0238 | 0.0238 | 0.1667 | 0.1667 |
| openxla__stablehlo-630c315b1d28 | openxla/stablehlo | 11 | 9 | 8 | 0.6667 | 0.5538 | 0.5538 | 0.6875 | 0.6875 |
| openxla__stablehlo-63246aea4a03 | openxla/stablehlo | 6 | 4 | 4 | 0.6667 | 0.6667 | 0.6667 | 1.0000 | 1.0000 |
| iree-org__iree-d22422077642 | iree-org/iree | 2 | 2 | 2 | 1.0000 | 0.5000 | 0.5000 | 0.5000 | 0.5000 |
| iree-org__iree-1684c5647dca | iree-org/iree | 2 | 2 | 2 | 1.0000 | 0.7500 | 0.7084 | 0.6250 | 0.5625 |
| iree-org__iree-d3eef09090d8 | iree-org/iree | 3 | 3 | 3 | 1.0000 | 0.4946 | 0.4946 | 0.5000 | 0.5000 |
| iree-org__iree-8cf207726908 | iree-org/iree | 15 | 15 | 15 | 1.0000 | 0.9556 | 0.9556 | 0.9649 | 0.9649 |
| iree-org__iree-53e960146727 | iree-org/iree | 3 | 3 | 3 | 1.0000 | 0.9393 | 0.9393 | 0.9149 | 0.9149 |
| iree-org__iree-41dcee93c715 | iree-org/iree | 27 | 27 | 27 | 1.0000 | 0.9922 | 0.9922 | 0.9939 | 0.9939 |
| triton-lang__triton-2446c2f91a87 | triton-lang/triton | 2 | 1 | 1 | 0.5000 | 0.1666 | 0.1666 | 0.3333 | 0.3333 |
| triton-lang__triton-28e7587c5f67 | triton-lang/triton | 2 | 1 | 1 | 0.5000 | 0.1429 | 0.0714 | 0.2857 | 0.1429 |

## 按仓库汇总

| Repo | 数量 | Jaccard | DiffLCS | DiffED |
|------|------|---------|---------|--------|
| iree-org/iree | 12 | 0.9436 | 0.7594 | 0.7519 |
| llvm/circt | 8 | 0.4117 | 0.2979 | 0.2964 |
| llvm/torch-mlir | 15 | 0.2484 | 0.1309 | 0.1255 |
| openxla/stablehlo | 8 | 0.3124 | 0.2095 | 0.2053 |
| triton-lang/triton | 2 | 0.5000 | 0.1547 | 0.1190 |