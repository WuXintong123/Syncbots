#!/usr/bin/env python3
"""
从 results/results.jsonl 中筛选出 56 条"非 trivial pass"实例，
重新运行并记录详细的 diff 信息（upgrade.diff + diff_stat）。

结果写入 results/results_rerun.jsonl（不影响原始 results.jsonl）。

用法:
  # 列出将要重跑的实例（不实际运行）
  python scripts/rerun_with_diff.py --list

  # 全部重跑
  python scripts/rerun_with_diff.py --test-category category1

  # 只跑前 5 条（调试用）
  python scripts/rerun_with_diff.py --test-category category2 --limit 5

  # 指定某些 instance_id
  python scripts/rerun_with_diff.py --ids llvm__torch-mlir-22a68fd1f521,llvm__circt-4b301e0eb4bc
"""

import argparse
import json
import os
import subprocess
import sys
import time
from datetime import datetime, timezone, timedelta
from pathlib import Path

_PLATFORM_ROOT = Path(__file__).resolve().parents[1]
if str(_PLATFORM_ROOT) not in sys.path:
    sys.path.insert(0, str(_PLATFORM_ROOT))

from codex_kb_runner import EVALUATION_PROTOCOL

_CST = timezone(timedelta(hours=8))

# 这些文件路径被视为 trivial（仅更新 LLVM 版本指针，无实质代码改动）
TRIVIAL_PATTERNS = {
    "third_party/llvm-project",
    "llvm",
    "build_tools/llvm_version.txt",
    "externals/llvm-project",
    "cmake/llvm-hash.txt",
}


def is_trivial(changed_files: list[str]) -> bool:
    """判断改动是否全部是 trivial 的（只更新了 LLVM submodule/version 文件）。"""
    non_trivial = [
        f for f in changed_files
        if f not in TRIVIAL_PATTERNS and not f.endswith("llvm-project")
    ]
    return len(non_trivial) == 0


def load_nontrivial_pass(
    results_path: str,
    test_category: str,
) -> list[dict]:
    """加载当前三类协议中指定类别的 non-trivial pass 实例。"""
    instances = []
    with open(results_path) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            obj = json.loads(line)
            if obj.get("status") != "pass":
                continue
            if obj.get("evaluation_protocol") != EVALUATION_PROTOCOL:
                continue
            if obj.get("test_category") != test_category:
                continue
            if is_trivial(obj.get("changed_files", [])):
                continue
            instances.append(obj)
    return instances


def fmt_duration(seconds: float) -> str:
    s = int(seconds)
    h, m, sec = s // 3600, (s % 3600) // 60, s % 60
    if h > 0:
        return f"{h}h{m:02d}m{sec:02d}s"
    if m > 0:
        return f"{m}m{sec:02d}s"
    return f"{sec}s"


def main():
    ap = argparse.ArgumentParser(description="Rerun non-trivial pass instances with full diff capture.")
    ap.add_argument("--results-file", default="./results/results.jsonl",
                    help="Path to original results.jsonl")
    ap.add_argument("--output-file", default="./results/results_rerun.jsonl",
                    help="Path to output rerun results (default: results/results_rerun.jsonl)")
    ap.add_argument("--results-dir", default="./results",
                    help="Results directory for per-instance output")
    ap.add_argument("--data-dir", default="./data/qualified-dataset",
                    help="Qualified data directory")
    ap.add_argument("--config", default=None, help="repos.yaml path")
    ap.add_argument("--tool", default="codex", choices=("codex",),
                    help="Upgrade tool (Codex only)")
    ap.add_argument("--test-category", choices=("category1", "category2", "syncbots"),
                    default="category1")
    ap.add_argument("--timeout", type=int, default=10800,
                    help="Single Codex session timeout in seconds")
    ap.add_argument("--list", action="store_true", help="List instances and exit")
    ap.add_argument("--limit", type=int, default=None, help="Only run first N instances")
    ap.add_argument("--ids", type=str, default=None,
                    help="Comma-separated instance IDs to run (subset of non-trivial pass)")
    ap.add_argument("--skip-existing", action="store_true", default=True,
                    help="Skip instances already in output file")
    ap.add_argument("--no-skip-existing", action="store_true", default=False)
    args = ap.parse_args()

    results_path = os.path.abspath(args.results_file)
    if not os.path.isfile(results_path):
        print(f"Results file not found: {results_path}", file=sys.stderr)
        sys.exit(1)

    instances = load_nontrivial_pass(results_path, args.test_category)
    print(f"Found {len(instances)} non-trivial pass instances")

    # Filter by IDs if specified
    if args.ids:
        target_ids = set(s.strip() for s in args.ids.split(",") if s.strip())
        instances = [i for i in instances if i.get("instance_id") in target_ids]
        missing = target_ids - {i.get("instance_id") for i in instances}
        if missing:
            print(f"WARNING: IDs not found in non-trivial pass set: {missing}", file=sys.stderr)
        print(f"Filtered to {len(instances)} by --ids")

    if args.limit:
        instances = instances[:args.limit]
        print(f"Limited to first {args.limit}")

    if args.list:
        print(f"\n{'Idx':>4}  {'Instance ID':<50} {'Repo':<25} {'Files'}")
        print("-" * 100)
        for i, inst in enumerate(instances):
            iid = inst.get("instance_id", "?")
            repo = inst.get("repo", "?")
            cf = inst.get("changed_files", [])
            non_t = [f for f in cf if f not in TRIVIAL_PATTERNS and not f.endswith("llvm-project")]
            print(f"{i:>4}  {iid:<50} {repo:<25} {len(non_t)} non-trivial files")
        sys.exit(0)

    # Skip existing
    output_file = os.path.abspath(args.output_file)
    skip_existing = args.skip_existing and not args.no_skip_existing
    existing_ids: set[str] = set()
    if skip_existing and os.path.isfile(output_file):
        with open(output_file) as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    obj = json.loads(line)
                    if (obj.get("test_category") == args.test_category
                            and obj.get("evaluation_protocol") == EVALUATION_PROTOCOL):
                        existing_ids.add(obj.get("instance_id", ""))
                except json.JSONDecodeError:
                    continue
        if existing_ids:
            before = len(instances)
            instances = [i for i in instances if i.get("instance_id") not in existing_ids]
            print(f"Skipping {before - len(instances)} already in {output_file}, {len(instances)} remaining")

    if not instances:
        print("Nothing to run.")
        sys.exit(0)

    script_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.abspath(args.data_dir)
    results_dir = os.path.abspath(args.results_dir)

    passed = 0
    failed = 0
    batch_start = time.time()

    for idx, inst in enumerate(instances):
        iid = inst["instance_id"]
        repo = inst.get("repo", "?")
        inst_start = time.time()

        print(f"\n{'='*60}")
        print(f"[{idx+1}/{len(instances)}] {iid} ({repo}) — tool={args.tool}")
        print(f"{'='*60}")

        cmd = [
            sys.executable, "-u",
            os.path.join(script_dir, "run_instance.py"),
            "--data-dir", data_dir,
            "--results-dir", results_dir,
            "--instance-id", iid,
            "--tool", args.tool,
            "--test-category", args.test_category,
            "--tool-timeout", str(args.timeout),
        ]
        if args.config:
            cmd.extend(["--config", args.config])

        try:
            r = subprocess.run(cmd, timeout=args.timeout + 11400)
            code = r.returncode
        except subprocess.TimeoutExpired:
            print(f"  TIMEOUT: {iid}", flush=True)
            code = -1
        except Exception as e:
            print(f"  ERROR: {iid}: {e}", flush=True)
            code = -1

        inst_elapsed = time.time() - inst_start
        if code == 0:
            passed += 1
        else:
            failed += 1

        batch_elapsed = time.time() - batch_start
        avg_per = batch_elapsed / (idx + 1)
        remaining = len(instances) - (idx + 1)
        eta = avg_per * remaining

        print(f"  => {iid}: {'PASS' if code == 0 else 'FAIL'} ({inst_elapsed:.0f}s)")
        print(f"  Progress: {idx+1}/{len(instances)} | pass={passed} fail={failed} | "
              f"elapsed={fmt_duration(batch_elapsed)} | ETA={fmt_duration(eta)}")

    # After all runs, extract the rerun results from results.jsonl and copy to output file
    # (run_instance.py appends to results/results.jsonl, we extract the relevant ones)
    rerun_ids = {i["instance_id"] for i in instances}
    results_jsonl = os.path.join(results_dir, "results.jsonl")
    rerun_results = []
    if os.path.isfile(results_jsonl):
        with open(results_jsonl) as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    obj = json.loads(line)
                    if (obj.get("instance_id") in rerun_ids
                            and obj.get("test_category") == args.test_category
                            and obj.get("evaluation_protocol") == EVALUATION_PROTOCOL):
                        rerun_results.append(obj)
                except json.JSONDecodeError:
                    continue

    # Keep only the latest result per instance_id
    latest: dict[str, dict] = {}
    for r in rerun_results:
        latest[r["instance_id"]] = r  # last one wins (append-only)

    os.makedirs(os.path.dirname(output_file) or ".", exist_ok=True)
    # Append to output file (merge with existing)
    with open(output_file, "a") as f:
        for iid in rerun_ids:
            if iid in latest and iid not in existing_ids:
                f.write(json.dumps(latest[iid], ensure_ascii=False) + "\n")

    print(f"\n{'='*60}")
    print(f"Rerun complete: {passed} pass, {failed} fail out of {len(instances)}")
    print(f"Results appended to: {output_file}")
    print(
        "Per-instance diffs saved to: "
        f"{results_dir}/{EVALUATION_PROTOCOL}/{args.test_category}/"
        "<instance_id>/upgrade.diff"
    )


if __name__ == "__main__":
    main()
