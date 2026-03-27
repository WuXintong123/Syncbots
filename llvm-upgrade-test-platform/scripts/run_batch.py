#!/usr/bin/env python3
"""
批量运行 LLVM 升级测试：从 data/results.jsonl 中随机抽样，
支持 claudecode / codex / custom 三种升级工具。

用法:
  # 从 results.jsonl 随机抽取 20 条，用 Claude Code 测试
  python run_batch.py --tool claudecode --sample-size 20 --seed 42

  # 只测试 stablehlo 仓库，最多 5 条
  python run_batch.py --tool codex --repo-filter openxla/stablehlo --sample-size 5

  # 用自定义工具跑全部（不抽样）
  python run_batch.py --tool custom --sample-size 0

流程:
  1. 从 data/results.jsonl 加载全部实例，按需随机抽样
  2. 逐条调用 run_instance.py（串行，仓库共享不可并行）
  3. 生成 results/summary.json + results/test_report.md
"""

import argparse
import json
import os
import random
import subprocess
import sys
import time
from datetime import datetime, timezone, timedelta

_CST = timezone(timedelta(hours=8))


def load_pool(data_dir: str, repo_filter: list[str] | None = None) -> list[dict]:
    """从 data/results.jsonl 加载全部候选实例。"""
    path = os.path.join(data_dir, "results.jsonl")
    if not os.path.isfile(path):
        return []
    pool = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                obj = json.loads(line)
            except json.JSONDecodeError:
                continue
            if repo_filter and obj.get("repo") not in repo_filter:
                continue
            if not obj.get("instance_id"):
                repo = obj.get("repo", "")
                commit = obj.get("commit_hash", "")
                obj["instance_id"] = f"{repo.replace('/', '__')}-{commit[:12]}"
            pool.append(obj)
    return pool


def sample_instances(
    pool: list[dict],
    sample_size: int,
    seed: int | None = None,
) -> list[dict]:
    """从候选池中随机抽样。sample_size=0 表示全部。"""
    if sample_size <= 0 or sample_size >= len(pool):
        return list(pool)
    rng = random.Random(seed)
    return rng.sample(pool, sample_size)


def load_existing_ids(results_dir: str, tool: str) -> set[str]:
    """加载已有结果中属于指定 tool 的 instance_id。"""
    path = os.path.join(results_dir, "results.jsonl")
    if not os.path.isfile(path):
        return set()
    seen: set[str] = set()
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                obj = json.loads(line)
                if obj.get("tool", "custom") == tool:
                    seen.add(obj.get("instance_id", ""))
            except json.JSONDecodeError:
                continue
    return seen


def run_one(
    script_dir: str,
    data_dir: str,
    results_dir: str,
    instance_id: str,
    tool: str,
    max_attempts: int,
    timeout: int,
    config: str | None,
    llm_config: str | None,
    model: str | None,
) -> int:
    cmd = [
        sys.executable, "-u",
        os.path.join(script_dir, "run_instance.py"),
        "--data-dir", data_dir,
        "--results-dir", results_dir,
        "--instance-id", instance_id,
        "--tool", tool,
        "--max-attempts", str(max_attempts),
        "--timeout", str(timeout),
    ]
    if config:
        cmd.extend(["--config", config])
    if llm_config:
        cmd.extend(["--llm-config", llm_config])
    if model:
        cmd.extend(["--model", model])

    try:
        r = subprocess.run(cmd, timeout=timeout + 600)
        return r.returncode
    except subprocess.TimeoutExpired:
        print(f"  TIMEOUT: {instance_id} exceeded {timeout+600}s", flush=True)
        return -1
    except Exception as e:
        print(f"  ERROR: {instance_id}: {e}", flush=True)
        return -1


# ── Results & Report ─────────────────────────────────────────────────────────

def load_all_results(results_dir: str, tool_filter: str | None = None) -> list[dict]:
    path = os.path.join(results_dir, "results.jsonl")
    if not os.path.isfile(path):
        return []
    results = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                obj = json.loads(line)
                if tool_filter and obj.get("tool", "custom") != tool_filter:
                    continue
                results.append(obj)
            except json.JSONDecodeError:
                continue
    return results


def compute_summary(results: list[dict], tool: str) -> dict:
    total = len(results)
    if total == 0:
        return {
            "tool": tool, "total": 0, "passed": 0, "failed": 0,
            "build_success": 0, "test_success": 0, "test_ran": 0,
            "pass_rate": 0, "build_success_rate": 0, "test_pass_rate": 0,
            "avg_attempts": 0, "total_duration_sec": 0, "avg_duration_sec": 0,
        }

    passed = sum(1 for r in results if r.get("status") == "pass")
    build_ok = sum(1 for r in results if r.get("build_ok") is True)
    test_ok = sum(1 for r in results if r.get("test_ok") is True)
    test_ran = sum(1 for r in results if r.get("test_ok") is not None)
    total_attempts = sum(r.get("upgrade_attempts", 0) for r in results)
    total_dur = sum(r.get("duration_sec", 0) for r in results)

    return {
        "tool": tool,
        "total": total,
        "passed": passed,
        "failed": total - passed,
        "build_success": build_ok,
        "test_success": test_ok,
        "test_ran": test_ran,
        "pass_rate": round(passed / total, 4),
        "build_success_rate": round(build_ok / total, 4),
        "test_pass_rate": round(test_ok / test_ran, 4) if test_ran else 0,
        "avg_attempts": round(total_attempts / total, 2),
        "total_duration_sec": round(total_dur, 2),
        "avg_duration_sec": round(total_dur / total, 2),
    }


def generate_report(results: list[dict], summary: dict, tool: str) -> str:
    now = datetime.now(_CST).strftime("%Y-%m-%d %H:%M CST")
    tool_label = {"claudecode": "Claude Code", "codex": "Codex", "custom": "llvm-upgrader (custom)"}.get(tool, tool)

    lines = [
        "# LLVM 升级测试报告",
        "",
        f"**升级工具:** {tool_label}",
        f"**生成时间:** {now}",
        "",
        "## 汇总",
        "",
        "| 指标 | 值 |",
        "|------|-----|",
        f"| 总实例数 | {summary['total']} |",
        f"| 通过 | {summary['passed']} |",
        f"| 失败 | {summary['failed']} |",
        f"| 通过率 | {summary['pass_rate']:.2%} |",
        f"| 构建成功率 | {summary['build_success_rate']:.2%} |",
        f"| 测试通过率 | {summary['test_pass_rate']:.2%} |",
        f"| 平均升级次数 | {summary['avg_attempts']:.1f} |",
        f"| 平均耗时 (秒) | {summary['avg_duration_sec']:.0f} |",
        f"| 总耗时 (秒) | {summary['total_duration_sec']:.0f} |",
        "",
        "## 按仓库统计",
        "",
    ]

    repo_stats: dict[str, dict] = {}
    for r in results:
        repo = r.get("repo", "?")
        if repo not in repo_stats:
            repo_stats[repo] = {"total": 0, "passed": 0}
        repo_stats[repo]["total"] += 1
        if r.get("status") == "pass":
            repo_stats[repo]["passed"] += 1

    lines.append("| 仓库 | 总数 | 通过 | 通过率 |")
    lines.append("|------|------|------|--------|")
    for repo, st in sorted(repo_stats.items()):
        rate = st["passed"] / st["total"] if st["total"] else 0
        lines.append(f"| {repo} | {st['total']} | {st['passed']} | {rate:.2%} |")

    lines.extend([
        "",
        "## 详细结果",
        "",
        "| Instance ID | 仓库 | 状态 | 升级次数 | 构建 | 测试 | 耗时 | 开始时间 | 结束时间 |",
        "|-------------|------|------|----------|------|------|------|----------|----------|",
    ])

    for r in results:
        iid = r.get("instance_id", "?")
        repo = r.get("repo", "?")
        status = r.get("status", "?")
        attempts = r.get("upgrade_attempts", "?")
        build = _status_icon(r.get("build_ok"))
        test = _status_icon(r.get("test_ok"))
        dur = f"{r.get('duration_sec', 0):.0f}s"
        start = _fmt_time(r.get("start_time", ""))
        end = _fmt_time(r.get("end_time", ""))
        lines.append(
            f"| {iid} | {repo} | {status} | {attempts} "
            f"| {build} | {test} | {dur} | {start} | {end} |"
        )

    lines.extend(["", "## 修改文件详情", ""])
    for r in results:
        iid = r.get("instance_id", "?")
        status = r.get("status", "?")
        changed = r.get("changed_files", [])
        lines.append(f"### {iid} ({status})")
        if changed:
            lines.append("")
            lines.append(f"修改了 {len(changed)} 个文件：")
            lines.append("")
            for f in changed:
                lines.append(f"- `{f}`")
        else:
            lines.append("")
            lines.append("无文件修改")
        lines.append("")

    failed_results = [r for r in results if r.get("status") != "pass" and r.get("error_message")]
    if failed_results:
        lines.extend(["## 失败详情", ""])
        for r in failed_results[:20]:
            iid = r.get("instance_id", "?")
            err = r.get("error_message", "")[:500]
            lines.append(f"### {iid}")
            lines.append(f"```\n{err}\n```")
            lines.append("")

    return "\n".join(lines)


def _status_icon(val) -> str:
    if val is True:
        return "PASS"
    if val is False:
        return "FAIL"
    return "N/A"


def _fmt_time(iso: str) -> str:
    if not iso:
        return ""
    return iso[:19].replace("T", " ")


def _fmt_duration(seconds: float) -> str:
    """格式化秒数为 HH:MM:SS 或 MM:SS。"""
    s = int(seconds)
    if s < 0:
        return "0s"
    h, m, sec = s // 3600, (s % 3600) // 60, s % 60
    if h > 0:
        return f"{h}h{m:02d}m{sec:02d}s"
    if m > 0:
        return f"{m}m{sec:02d}s"
    return f"{sec}s"


# ── Main ─────────────────────────────────────────────────────────────────────

def main():
    ap = argparse.ArgumentParser(
        description="Batch run LLVM upgrade tests with random sampling from data/results.jsonl.",
    )
    ap.add_argument("--data-dir", default="./data",
                    help="Directory containing results.jsonl (default ./data)")
    ap.add_argument("--results-dir", default="./results",
                    help="Output directory for results and report")
    ap.add_argument("--config", default=None,
                    help="repos.yaml path")
    ap.add_argument("--tool", choices=("claudecode", "codex", "custom"), default="custom",
                    help="Upgrade tool to use (default: custom)")
    ap.add_argument("--sample-size", type=int, default=20,
                    help="Number of instances to randomly sample (0 = all, default 20)")
    ap.add_argument("--seed", type=int, default=None,
                    help="Random seed for reproducible sampling")
    ap.add_argument("--repo-filter", nargs="+", default=None,
                    help="Only include instances from these repos")
    ap.add_argument("--instance-ids", type=str, default=None,
                    help="Comma-separated instance IDs to run (skip sampling)")
    ap.add_argument("--indices", type=str, default=None,
                    help="Comma-separated indices (0-based) to pick from pool after repo-filter (skip sampling)")
    ap.add_argument("--pick", type=int, default=None,
                    help="Pick first N instances from pool (after repo-filter), no random sampling")
    ap.add_argument("--max-attempts", type=int, default=3,
                    help="Max upgrade attempts per instance (default 3)")
    ap.add_argument("--timeout", type=int, default=14400,
                    help="Timeout per instance in seconds (default 14400)")
    ap.add_argument("--list", action="store_true", default=False,
                    help="List available instances (with indices) and exit without running")
    ap.add_argument("--skip-existing", action=argparse.BooleanOptionalAction, default=True,
                    help="Skip instance_id already tested with this tool (default True, use --no-skip-existing to re-run)")
    ap.add_argument("--llm-config", default=None,
                    help="Path to llm_config.yaml (custom tool only)")
    ap.add_argument("--model", default=None,
                    help="Override LLM model (custom tool only)")
    args = ap.parse_args()

    script_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.abspath(args.data_dir)
    results_dir = os.path.abspath(args.results_dir)
    os.makedirs(results_dir, exist_ok=True)

    pool = load_pool(data_dir, repo_filter=args.repo_filter)
    if not pool:
        print(f"No instances found in {data_dir}/results.jsonl", file=sys.stderr)
        sys.exit(1)

    if args.list:
        print(f"Pool: {len(pool)} instances" + (f" (repo-filter: {args.repo_filter})" if args.repo_filter else ""))
        print(f"{'Idx':>5}  {'Instance ID':<45} {'Repo':<25} {'Commit'}")
        print("-" * 100)
        for i, inst in enumerate(pool):
            iid = inst.get("instance_id", "?")
            repo = inst.get("repo", "?")
            commit = inst.get("commit_hash", "?")[:12]
            print(f"{i:>5}  {iid:<45} {repo:<25} {commit}")
        sys.exit(0)

    if args.instance_ids:
        target_ids = [s.strip() for s in args.instance_ids.split(",") if s.strip()]
        id_set = set(target_ids)
        sampled = [i for i in pool if i.get("instance_id") in id_set]
        missing = id_set - {i.get("instance_id") for i in sampled}
        if missing:
            print(f"WARNING: instance IDs not found in pool: {missing}", file=sys.stderr)
        print(f"Pool: {len(pool)} instances, selected by ID: {len(sampled)}, tool: {args.tool}")
    elif args.indices:
        idx_list = [int(s.strip()) for s in args.indices.split(",") if s.strip()]
        sampled = []
        for i in idx_list:
            if 0 <= i < len(pool):
                sampled.append(pool[i])
            else:
                print(f"WARNING: index {i} out of range (pool size={len(pool)})", file=sys.stderr)
        print(f"Pool: {len(pool)} instances, selected by index: {len(sampled)}, tool: {args.tool}")
    elif args.pick is not None:
        n = min(args.pick, len(pool))
        sampled = pool[:n]
        print(f"Pool: {len(pool)} instances, picked first {n}, tool: {args.tool}")
    else:
        sampled = sample_instances(pool, args.sample_size, seed=args.seed)
        print(f"Pool: {len(pool)} instances, sampled: {len(sampled)}, tool: {args.tool}")

    if args.skip_existing:
        existing = load_existing_ids(results_dir, args.tool)
        todo = [i for i in sampled if i.get("instance_id") not in existing]
        print(f"Already tested (this tool): {len(sampled) - len(todo)}, to run: {len(todo)}")
    else:
        todo = sampled

    run_ids: set[str] = set()

    if not todo:
        print("Nothing to run.")
    else:
        passed = 0
        failed = 0
        batch_start = time.time()
        for idx, inst in enumerate(todo):
            iid = inst["instance_id"]
            run_ids.add(iid)
            repo = inst.get("repo", "?")
            inst_start = time.time()
            print(f"\n{'='*60}")
            print(f"[{idx+1}/{len(todo)}] {iid} ({repo}) — tool={args.tool}")
            print(f"{'='*60}")

            code = run_one(
                script_dir, data_dir, results_dir, iid,
                args.tool, args.max_attempts, args.timeout,
                args.config, args.llm_config, args.model,
            )
            inst_elapsed = time.time() - inst_start
            status = "PASS" if code == 0 else "FAIL"
            if code == 0:
                passed += 1
            else:
                failed += 1

            batch_elapsed = time.time() - batch_start
            avg_per_inst = batch_elapsed / (idx + 1)
            remaining = len(todo) - (idx + 1)
            eta_sec = avg_per_inst * remaining

            print(f"  => {iid}: {status} ({inst_elapsed:.0f}s)")
            print(
                f"  Progress: {idx+1}/{len(todo)} done | "
                f"pass={passed} fail={failed} | "
                f"elapsed={_fmt_duration(batch_elapsed)} | "
                f"ETA={_fmt_duration(eta_sec)}"
            )

    all_tool_results = load_all_results(results_dir, tool_filter=args.tool)
    if run_ids:
        tool_results = [r for r in all_tool_results if r.get("instance_id") in run_ids]
    else:
        tool_results = all_tool_results
    summary = compute_summary(tool_results, args.tool)

    ts = datetime.now(_CST).strftime("%Y%m%d_%H%M%S")

    summary_path = os.path.join(results_dir, f"summary_{args.tool}_{ts}.json")
    with open(summary_path, "w") as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)

    report = generate_report(tool_results, summary, args.tool)
    report_path = os.path.join(results_dir, f"test_report_{args.tool}_{ts}.md")
    with open(report_path, "w") as f:
        f.write(report)

    print(f"\n{'='*60}")
    print(f"Tool: {args.tool}")
    print(f"Summary: {json.dumps(summary, ensure_ascii=False, indent=2)}")
    print(f"Report: {report_path}")
    sys.exit(0)


if __name__ == "__main__":
    main()
