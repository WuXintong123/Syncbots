# 工具改动 vs 原始改动 对比报告 (ED & LCS)

**生成时间:** 2026-03-26 21:20 CST
**过滤规则:** fair
**归一化分母:** tool
**实例数:** 38

## 指标说明

- **File Jaccard**: |共同文件| / |所有文件|，衡量文件集合重合度
- **Diff LCS**: 对每个文件的 diff 行序列计算 LCS / max(len)，衡量改动内容重合度
- **Diff ED**: 1 - EditDistance / max(len)，衡量改动行序列的编辑相似度
- **Global**: 将所有共同文件的 diff 行拼接后整体计算

## 汇总

| 指标 | 值 |
|------|-----|
| 总实例数 | 38 |
| 有 diff 可比 | 38 |
| 平均 File Jaccard | 0.7216 |
| 平均 Diff LCS (per-file) | 0.5333 |
| 平均 Diff ED (per-file) | 0.1303 |
| 平均 Global Diff LCS | 0.6743 |
| 平均 Global Diff ED | -0.0180 |

### 质量分桶

| 等级 | 条件 | 数量 | 占比 |
|------|------|------|------|
| exact | Jaccard=1.0 且 DiffLCS≥0.9 | 7 | 18% |
| high | Jaccard≥0.5 且 DiffLCS≥0.5 | 16 | 42% |
| medium | Jaccard≥0.3 或 DiffLCS≥0.3 | 9 | 24% |
| low | 其余 | 6 | 16% |
| no_diff | 无 diff 文件可比 | 0 | 0% |

## 详细对比

| Instance ID | Repo | 原始 | 工具 | 共同 | Jaccard | DiffLCS | DiffED | GlobLCS | GlobED |
|-------------|------|------|------|------|---------|---------|--------|---------|--------|
| iree-org__iree-26a89c30329b | iree-org/iree | 1 | 1 | 1 | 1.0000 | 0.6667 | 0.6667 | 0.6667 | 0.6667 |
| iree-org__iree-b3ef1d5708da | iree-org/iree | 5 | 4 | 4 | 0.8000 | 0.8000 | 0.8000 | 1.0000 | 1.0000 |
| iree-org__iree-ecfe2b07ed10 | iree-org/iree | 9 | 8 | 8 | 0.8889 | 0.7469 | 0.7006 | 0.6393 | 0.5738 |
| iree-org__iree-b5b943a2bf99 | iree-org/iree | 2 | 2 | 2 | 1.0000 | 0.7500 | 0.7500 | 0.6667 | 0.6667 |
| iree-org__iree-535c063a5445 | iree-org/iree | 1 | 1 | 1 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| iree-org__iree-32bb4783f730 | iree-org/iree | 6 | 4 | 4 | 0.6667 | 0.5500 | 0.5167 | 0.8485 | 0.8182 |
| llvm__circt-13840773fda7 | llvm/circt | 2 | 2 | 1 | 0.3333 | 0.3333 | 0.3333 | 1.0000 | 1.0000 |
| llvm__circt-d405610aa15f | llvm/circt | 10 | 9 | 9 | 0.9000 | 0.6185 | 0.3458 | 0.8466 | 0.7362 |
| llvm__torch-mlir-1b221cd8cc3f | llvm/torch-mlir | 2 | 2 | 2 | 1.0000 | 0.9310 | 0.9310 | 0.8919 | 0.8919 |
| llvm__torch-mlir-77d0c3e2fc54 | llvm/torch-mlir | 3 | 3 | 3 | 1.0000 | 0.2554 | 0.1909 | 0.2308 | 0.1538 |
| llvm__torch-mlir-22a68fd1f521 | llvm/torch-mlir | 1 | 2 | 1 | 0.5000 | 0.2778 | -0.1111 | 0.5556 | -0.2222 |
| llvm__torch-mlir-3497c24a745f | llvm/torch-mlir | 7 | 5 | 5 | 0.7143 | 0.5714 | 0.4643 | 0.8929 | 0.8214 |
| openxla__stablehlo-127d2f238010 | openxla/stablehlo | 1 | 2 | 1 | 0.5000 | 0.5000 | 0.5000 | 1.0000 | 1.0000 |
| openxla__stablehlo-4227a87e42cd | openxla/stablehlo | 14 | 1 | 1 | 0.0714 | 0.0238 | 0.0238 | 0.3333 | 0.3333 |
| openxla__stablehlo-0a4440a5c8de | openxla/stablehlo | 13 | 2 | 2 | 0.1538 | 0.0923 | -0.5923 | 0.3333 | -7.0833 |
| llvm__torch-mlir-9f2ba5abaa85 | llvm/torch-mlir | 6 | 5 | 5 | 0.8333 | 0.4691 | 0.0512 | 0.3571 | -0.5536 |
| llvm__torch-mlir-1ea12dedec9f | llvm/torch-mlir | 4 | 4 | 4 | 1.0000 | 0.5851 | 0.4446 | 0.9112 | 0.8812 |
| llvm__torch-mlir-0bb263e99415 | llvm/torch-mlir | 2 | 2 | 2 | 1.0000 | 0.3818 | -2.7872 | 0.2917 | -0.1786 |
| llvm__torch-mlir-0eba539ef759 | llvm/torch-mlir | 1 | 6 | 1 | 0.1667 | 0.0185 | 0.0185 | 0.1111 | 0.1111 |
| llvm__torch-mlir-8b0bf2e2930c | llvm/torch-mlir | 1 | 1 | 1 | 1.0000 | 0.5000 | -3.2778 | 0.5000 | -3.2778 |
| llvm__circt-5ee54acb0538 | llvm/circt | 2 | 54 | 1 | 0.0182 | 0.0145 | 0.0109 | 0.8000 | 0.6000 |
| llvm__circt-2b1b9fe24020 | llvm/circt | 3 | 1 | 1 | 0.3333 | 0.3333 | 0.3333 | 1.0000 | 1.0000 |
| llvm__circt-0ab5e06471c9 | llvm/circt | 3 | 8 | 3 | 0.3750 | 0.0917 | -0.2000 | 0.2308 | -0.1538 |
| llvm__circt-6e3cbf1a159a | llvm/circt | 11 | 12 | 11 | 0.9167 | 0.7875 | 0.6750 | 0.8333 | 0.7083 |
| llvm__circt-06c3902a6542 | llvm/circt | 7 | 5 | 5 | 0.7143 | 0.6190 | 0.4524 | 0.8462 | 0.6154 |
| openxla__stablehlo-69d6dae46e1c | openxla/stablehlo | 5 | 3 | 3 | 0.6000 | 0.3200 | -0.8200 | 0.5000 | -1.1429 |
| openxla__stablehlo-9df3b5564c21 | openxla/stablehlo | 4 | 3 | 1 | 0.1667 | 0.0000 | -1.0833 | 0.0000 | -6.5000 |
| openxla__stablehlo-ba4ab03e44cb | openxla/stablehlo | 6 | 1 | 1 | 0.1667 | 0.0278 | 0.0278 | 0.1667 | 0.1667 |
| openxla__stablehlo-630c315b1d28 | openxla/stablehlo | 10 | 8 | 8 | 0.8000 | 0.6726 | 0.6583 | 0.7174 | 0.6739 |
| openxla__stablehlo-63246aea4a03 | openxla/stablehlo | 5 | 4 | 4 | 0.8000 | 0.8000 | 0.8000 | 1.0000 | 1.0000 |
| iree-org__iree-d22422077642 | iree-org/iree | 2 | 2 | 2 | 1.0000 | 0.5000 | 0.5000 | 0.5000 | 0.5000 |
| iree-org__iree-1684c5647dca | iree-org/iree | 2 | 2 | 2 | 1.0000 | 0.8000 | 0.6500 | 0.7143 | 0.5000 |
| iree-org__iree-d3eef09090d8 | iree-org/iree | 3 | 3 | 3 | 1.0000 | 1.0000 | -0.0269 | 1.0000 | 0.0000 |
| iree-org__iree-8cf207726908 | iree-org/iree | 15 | 15 | 15 | 1.0000 | 0.9667 | 0.9333 | 0.9821 | 0.9643 |
| iree-org__iree-53e960146727 | iree-org/iree | 3 | 3 | 3 | 1.0000 | 0.9815 | 0.9352 | 0.9773 | 0.9091 |
| iree-org__iree-41dcee93c715 | iree-org/iree | 27 | 27 | 27 | 1.0000 | 0.9922 | 0.9922 | 0.9939 | 0.9939 |
| triton-lang__triton-2446c2f91a87 | triton-lang/triton | 1 | 1 | 1 | 1.0000 | 1.0000 | -1.0000 | 1.0000 | -1.0000 |
| triton-lang__triton-28e7587c5f67 | triton-lang/triton | 1 | 1 | 1 | 1.0000 | 0.2857 | 0.1429 | 0.2857 | 0.1429 |

## 按仓库汇总

| Repo | 数量 | Jaccard | DiffLCS | DiffED |
|------|------|---------|---------|--------|
| iree-org/iree | 12 | 0.9463 | 0.8128 | 0.7015 |
| llvm/circt | 7 | 0.5130 | 0.3997 | 0.2787 |
| llvm/torch-mlir | 9 | 0.8016 | 0.4433 | -0.4528 |
| openxla/stablehlo | 8 | 0.4073 | 0.3046 | -0.0607 |
| triton-lang/triton | 2 | 1.0000 | 0.6429 | -0.4285 |