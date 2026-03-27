# 工具改动 vs 原始改动 对比报告 (ED & LCS)

**生成时间:** 2026-03-25 22:08 CST
**实例数:** 1

## 指标说明

- **File Jaccard**: |共同文件| / |所有文件|，衡量文件集合重合度
- **Diff LCS**: 对每个文件的 diff 行序列计算 LCS / max(len)，衡量改动内容重合度
- **Diff ED**: 1 - EditDistance / max(len)，衡量改动行序列的编辑相似度
- **Global**: 将所有共同文件的 diff 行拼接后整体计算

## 汇总

| 指标 | 值 |
|------|-----|
| 总实例数 | 1 |
| 有 diff 可比 | 1 |
| 平均 File Jaccard | 0.2000 |
| 平均 Diff LCS (per-file) | 0.6000 |
| 平均 Diff ED (per-file) | 0.6000 |
| 平均 Global Diff LCS | N/A |
| 平均 Global Diff ED | N/A |

### 质量分桶

| 等级 | 条件 | 数量 | 占比 |
|------|------|------|------|
| exact | Jaccard=1.0 且 DiffLCS≥0.9 | 0 | 0% |
| high | Jaccard≥0.5 且 DiffLCS≥0.5 | 0 | 0% |
| medium | Jaccard≥0.3 或 DiffLCS≥0.3 | 1 | 100% |
| low | 其余 | 0 | 0% |
| no_diff | 无 diff 文件可比 | 0 | 0% |

## 详细对比

| Instance ID | Repo | 原始 | 工具 | 共同 | Jaccard | DiffLCS | DiffED | GlobLCS | GlobED |
|-------------|------|------|------|------|---------|---------|--------|---------|--------|
| llvm__torch-mlir-22a68fd1f521 | llvm/torch-mlir | 2 | 4 | 1 | 0.2000 | 0.6000 | 0.6000 | N/A | N/A |

## 按仓库汇总

| Repo | 数量 | Jaccard | DiffLCS | DiffED |
|------|------|---------|---------|--------|
| llvm/torch-mlir | 1 | 0.2000 | 0.6000 | 0.6000 |