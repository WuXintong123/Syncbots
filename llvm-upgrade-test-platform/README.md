# LLVM 升级测试平台

评测三种 LLVM 升级工具在各下游仓库上的**升级成功率**、**构建成功率**与**测试通过率**。

## 支持的升级工具

| 工具 | 说明 | 调用方式 |
|------|------|----------|
| `claudecode` | Claude Code (claude CLI) | `claude -p "prompt" --dangerously-skip-permissions` |
| `codex` | Codex CLI | `codex exec --dangerously-bypass-approvals-and-sandbox "prompt"` |
| `custom` | llvm-upgrader (LangGraph Agent) | `python -m llvm_upgrader upgrade-single` |

## 工作流程

```
data/results.jsonl (候选池，535 条实例)
    │  随机抽样 --sample-size N
    ▼
┌──────────────────────────────────┐
│ Step 1: 准备仓库                  │
│  • 清理构建产物                    │
│  • git checkout parent_commit    │
│  • git submodule update --init   │
│  • 将 LLVM 切换至 llvm_hash_after │
└──────────────┬───────────────────┘
               ▼
┌──────────────────────────────────┐
│ Step 2: 调用升级工具 (最多 3 次)    │
│                                  │
│  claudecode / codex:             │
│    AI 工具修改代码 → 构建 → 测试    │
│    → 若失败带错误信息重试           │
│                                  │
│  custom (llvm-upgrader):         │
│    upgrade-single 内部自含         │
│    coder → builder → retry 循环   │
└──────────────┬───────────────────┘
               ▼
┌──────────────────────────────────┐
│ Step 3: 记录结果                   │
│  • results/results.jsonl         │
│  • results/summary_{tool}.json   │
│  • results/test_report_{tool}.md │
└──────────────────────────────────┘
```

## 目录结构

```
llvm-upgrade-test-platform/
├── config/
│   └── repos.yaml            # 仓库路径、LLVM 依赖信息、清理命令
├── data/
│   └── results.jsonl         # 候选实例池（来自 llvm-upgrade-collector）
├── results/                  # 运行结果
│   ├── results.jsonl         # 所有工具的逐条结果
│   ├── summary_{tool}.json   # 按工具分类的汇总
│   ├── test_report_{tool}.md # 按工具分类的 Markdown 报告
│   └── <instance_id>/        # 各 instance 的详细日志
└── scripts/
    ├── run_instance.py       # 单条测试
    ├── run_batch.py          # 批量测试（随机抽样）
    └── setup_data.sh         # 软链 data → collector/out
```

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt   # PyYAML
```

### 2. 准备数据

```bash
bash scripts/setup_data.sh
# 或: ln -snf /home/wuxintong/llvm-upgrade-collector/out ./data
```

### 3. 批量测试

```bash
# Claude Code — 随机抽 20 条，seed=42 可复现
python scripts/run_batch.py --tool claudecode --sample-size 20 --seed 42

# Codex — 只测 stablehlo，抽 10 条
python scripts/run_batch.py --tool codex --sample-size 10 \
    --repo-filter openxla/stablehlo

# 自定义工具（llvm-upgrader）— 抽 5 条
python scripts/run_batch.py --tool custom --sample-size 5 --seed 42

# 全部跑完（不抽样）
python scripts/run_batch.py --tool claudecode --sample-size 0
```

### 4. 单条调试

```bash
python scripts/run_instance.py \
  --instance-id llvm__torch-mlir-1b221cd8cc3f \
  --tool claudecode --max-attempts 3
```

### 5. 查看结果

```bash
cat results/summary_claudecode.json
cat results/test_report_claudecode.md
```

## 命令行参数

### run_batch.py

| 参数 | 默认值 | 说明 |
|------|--------|------|
| `--tool` | `custom` | 升级工具: `claudecode` / `codex` / `custom` |
| `--sample-size` | `20` | 随机抽样数量（0 = 全部） |
| `--seed` | 无 | 随机种子（可复现） |
| `--repo-filter` | 全部 | 只测指定仓库（可多个） |
| `--max-attempts` | `3` | 每条最多升级次数 |
| `--timeout` | `14400` | 每条超时（秒） |
| `--skip-existing` | `True` | 跳过该工具已测过的实例 |
| `--llm-config` | - | LLM 配置（custom 工具） |
| `--model` | - | 覆盖 LLM 模型 |

### run_instance.py

| 参数 | 默认值 | 说明 |
|------|--------|------|
| `--instance-id` | (必填) | 实例 ID |
| `--tool` | `custom` | 升级工具 |
| `--max-attempts` | `3` | 最多升级次数 |
| `--timeout` | `14400` | 总超时（秒） |
| `--tool-timeout` | `1800` | AI 工具单次超时 |
| `--build-timeout` | `7200` | 构建超时 |
| `--test-timeout` | `3600` | 测试超时 |

## 输出格式

### results.jsonl

```json
{
  "instance_id": "llvm__torch-mlir-1b221cd8cc3f",
  "repo": "llvm/torch-mlir",
  "tool": "claudecode",
  "status": "pass",
  "upgrade_attempts": 2,
  "build_ok": true,
  "test_ok": true,
  "start_time": "2026-03-11T10:00:00+00:00",
  "end_time": "2026-03-11T10:30:00+00:00",
  "duration_sec": 1800.0
}
```

### test_report_{tool}.md

包含：汇总表格、按仓库统计、逐条详细结果（含开始/结束时间）、失败详情。

## 构建与测试命令

构建/测试命令来自 `SyncBots/llvm_upgrader/config.py`（三种工具共用）：

- **claudecode / codex**: 测试平台在 AI 工具修改代码后自动执行构建+测试
- **custom**: llvm-upgrader 内部自动调用构建+测试

如果 `llvm_upgrader` 无法导入，测试平台会使用内置的 fallback 命令。
