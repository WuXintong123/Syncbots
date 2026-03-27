#!/usr/bin/env python3
"""
对比工具生成的改动与原始人类开发者的改动，评估升级质量。

对比指标:
  1. 文件级: Jaccard 相似度（改了哪些文件）
  2. 行级 (per-file): 对共同文件，用编辑距离 (Levenshtein) 和 LCS 对比最终文件内容
  3. Diff 级: 对共同文件的 diff 行序列，用 LCS 衡量改动的重合度

原始改动: git show commit_hash:<file>  (人类开发者的最终版本)
工具改动: git show parent_commit:<file> + 工具 diff 应用后的版本
         → 实际用 git diff parent_commit..commit_hash 获取原始 diff 行
         → 用 results_custom.jsonl 中的 changed_files 获取工具改了哪些文件

用法:
  python scripts/compare_diffs.py
  python scripts/compare_diffs.py --ids llvm__torch-mlir-22a68fd1f521
  python scripts/compare_diffs.py --verbose
"""

import argparse
import json
import os
import subprocess
import sys
from collections import defaultdict
from datetime import datetime, timezone, timedelta

_CST = timezone(timedelta(hours=8))

LLVM_DEP_PATHS = {
    "third_party/llvm-project", "llvm", "externals/llvm-project",
    "build_tools/llvm_version.txt", "cmake/llvm-hash.txt",
}

FILTER_PROFILES = {
    "baseline",
    "fair",
}

NORMALIZATION_DENOMINATORS = {
    "max",
    "tool",
}

REPO_PATHS = {
    "iree-org/iree": "/home/wuxintong/SyncBots/iree",
    "llvm/circt": "/home/wuxintong/SyncBots/circt",
    "llvm/torch-mlir": "/home/wuxintong/SyncBots/torch-mlir",
    "openxla/stablehlo": "/home/wuxintong/SyncBots/stablehlo",
    "triton-lang/triton": "/home/wuxintong/SyncBots/triton",
}


# ── Helpers ──────────────────────────────────────────────────────────────────

def run_git(cmd: str, cwd: str, timeout: int = 60) -> str:
    try:
        r = subprocess.run(
            cmd, shell=True, capture_output=True, text=True,
            cwd=cwd, timeout=timeout, encoding="utf-8", errors="replace",
        )
        return r.stdout if r.returncode == 0 else ""
    except Exception:
        return ""


def is_dep_path(fpath: str) -> bool:
    return fpath in LLVM_DEP_PATHS or fpath.endswith("llvm-project")


def is_build_ci_docs_path(fpath: str) -> bool:
    base = os.path.basename(fpath)
    if fpath.startswith(".github/") or fpath.startswith("docs/generated/"):
        return True
    if fpath in {"WORKSPACE.bazel", "BUILD.bazel", "MODULE.bazel", "MODULE.bazel.lock", ".gitignore"}:
        return True
    if base == "CMakeLists.txt" or fpath.endswith(".cmake") or fpath.endswith(".bzl"):
        return True
    return False


def is_torch_aux_path(fpath: str) -> bool:
    return (
        fpath == "projects/pt1/e2e_testing/xfail_sets.py"
        or fpath.startswith("projects/pt1/python/")
        or fpath.startswith("python/")
        or fpath.startswith("test/python/")
    )


def should_ignore_path(repo: str, fpath: str, filter_profile: str) -> bool:
    if is_dep_path(fpath):
        return True
    if filter_profile == "baseline":
        return False
    if fpath.startswith("third_party/"):
        return True
    if fpath.startswith("externals/"):
        return True
    if is_build_ci_docs_path(fpath):
        return True
    if repo == "llvm/torch-mlir" and is_torch_aux_path(fpath):
        return True
    return False


def get_name_status(repo_path: str, base: str, target: str) -> dict[str, str]:
    out = run_git(f"git diff --name-status {base}..{target}", repo_path)
    status = {}
    for line in out.strip().split("\n"):
        if not line.strip():
            continue
        parts = line.split("\t")
        if len(parts) >= 2:
            status[parts[-1]] = parts[0]
    return status


def get_changed_files(repo_path: str, base: str, target: str) -> set[str]:
    """获取 base..target 之间改动的非 LLVM-dep 文件。"""
    out = run_git(f"git diff {base}..{target} --ignore-submodules=all --name-only", repo_path)
    return {f.strip() for f in out.strip().split("\n") if f.strip() and not is_dep_path(f.strip())}


def get_diff_lines(repo_path: str, base: str, target: str, fpath: str) -> list[str]:
    """获取某个文件在 base..target 之间的 diff 行（+/- 行，不含 header）。"""
    out = run_git(
        f"git diff {base}..{target} --ignore-submodules=all -- {fpath}",
        repo_path,
    )
    lines = []
    for line in out.split("\n"):
        if line.startswith("+") and not line.startswith("+++"):
            lines.append(line)
        elif line.startswith("-") and not line.startswith("---"):
            lines.append(line)
    return lines


# ── LCS & Edit Distance ─────────────────────────────────────────────────────

def lcs_length(a: list[str], b: list[str]) -> int:
    """O(n*m) LCS 长度。对大序列做截断保护。"""
    MAX = 5000
    if len(a) > MAX:
        a = a[:MAX]
    if len(b) > MAX:
        b = b[:MAX]
    m, n = len(a), len(b)
    if m == 0 or n == 0:
        return 0
    prev = [0] * (n + 1)
    for i in range(1, m + 1):
        curr = [0] * (n + 1)
        for j in range(1, n + 1):
            if a[i - 1] == b[j - 1]:
                curr[j] = prev[j - 1] + 1
            else:
                curr[j] = max(prev[j], curr[j - 1])
        prev = curr
    return prev[n]


def edit_distance(a: list[str], b: list[str]) -> int:
    """O(n*m) Levenshtein 编辑距离（行级）。对大序列做截断保护。"""
    MAX = 5000
    if len(a) > MAX:
        a = a[:MAX]
    if len(b) > MAX:
        b = b[:MAX]
    m, n = len(a), len(b)
    prev = list(range(n + 1))
    for i in range(1, m + 1):
        curr = [i] + [0] * n
        for j in range(1, n + 1):
            if a[i - 1] == b[j - 1]:
                curr[j] = prev[j - 1]
            else:
                curr[j] = 1 + min(prev[j], curr[j - 1], prev[j - 1])
        prev = curr
    return prev[n]


def _normalization_base(a: list[str], b: list[str], denominator: str) -> int:
    if denominator == "tool":
        return len(b)
    return max(len(a), len(b))


def normalized_lcs(a: list[str], b: list[str], denominator: str = "max") -> float:
    """LCS / denom，范围通常在 [0, 1]。denom 可取 max 或 tool。"""
    if not a and not b:
        return 1.0
    base = _normalization_base(a, b, denominator)
    if base == 0:
        return 0.0
    L = lcs_length(a, b)
    return L / base


def normalized_edit_distance(a: list[str], b: list[str], denominator: str = "max") -> float:
    """1 - edit_distance / denom。denom 可取 max 或 tool。"""
    if not a and not b:
        return 1.0
    base = _normalization_base(a, b, denominator)
    if base == 0:
        return 0.0
    d = edit_distance(a, b)
    return 1.0 - d / base


# ── Per-file comparison ──────────────────────────────────────────────────────

def _extract_tool_diff_lines(instance_dir: str, fpath: str) -> list[str] | None:
    """从 upgrade.diff 中提取指定文件的 +/- 行。"""
    diff_path = os.path.join(instance_dir, "upgrade.diff")
    if not os.path.isfile(diff_path):
        return None
    in_file = False
    lines = []
    with open(diff_path, "r", encoding="utf-8", errors="replace") as f:
        for line in f:
            line = line.rstrip("\n")
            if line.startswith("diff --git"):
                in_file = (f" b/{fpath}" in line)
            elif in_file:
                if line.startswith("+") and not line.startswith("+++"):
                    lines.append(line)
                elif line.startswith("-") and not line.startswith("---"):
                    lines.append(line)
    return lines


def compare_file_diff_lines(
    repo_path: str,
    parent: str,
    orig_commit: str,
    tool_files: set[str],
    fpath: str,
    instance_dir: str,
    denominator: str,
) -> dict:
    """对比单个文件的 diff 行序列。"""
    orig_diff = get_diff_lines(repo_path, parent, orig_commit, fpath)
    tool_diff = _extract_tool_diff_lines(instance_dir, fpath)

    result = {
        "file": fpath,
        "in_orig": len(orig_diff) > 0,
        "in_tool": fpath in tool_files,
        "orig_diff_lines": len(orig_diff),
        "tool_diff_lines": len(tool_diff) if tool_diff is not None else None,
    }

    if orig_diff and tool_diff is not None and tool_diff:
        result["diff_lcs"] = round(normalized_lcs(orig_diff, tool_diff, denominator), 4)
        result["diff_ed"] = round(normalized_edit_distance(orig_diff, tool_diff, denominator), 4)
    elif not orig_diff and (tool_diff is None or not tool_diff):
        result["diff_lcs"] = 1.0
        result["diff_ed"] = 1.0
    else:
        result["diff_lcs"] = 0.0
        result["diff_ed"] = 0.0

    return result


# ── Instance-level comparison ────────────────────────────────────────────────

def compare_instance(
    repo: str,
    repo_path: str,
    parent_commit: str,
    commit_hash: str,
    tool_changed_files: list[str],
    instance_output_dir: str,
    filter_profile: str,
    denominator: str,
    verbose: bool = False,
) -> dict:
    name_status = get_name_status(repo_path, parent_commit, commit_hash)
    orig_added_files = {f for f, st in name_status.items() if st.startswith("A")}

    orig_files = {
        f for f in get_changed_files(repo_path, parent_commit, commit_hash)
        if not should_ignore_path(repo, f, filter_profile)
        and not (filter_profile == "fair" and f in orig_added_files)
    }
    tool_files = {
        f for f in tool_changed_files
        if not should_ignore_path(repo, f, filter_profile)
        and not (filter_profile == "fair" and f in orig_added_files)
    }

    all_files = orig_files | tool_files
    common = orig_files & tool_files
    only_orig = orig_files - tool_files
    only_tool = tool_files - orig_files

    file_jaccard = len(common) / len(all_files) if all_files else 1.0

    # Per-file diff 行对比
    per_file = []
    for fpath in sorted(all_files):
        pf = compare_file_diff_lines(
            repo_path,
            parent_commit,
            commit_hash,
            tool_files,
            fpath,
            instance_output_dir,
            denominator,
        )
        per_file.append(pf)

    # 聚合 per-file 指标
    lcs_vals = [pf["diff_lcs"] for pf in per_file if pf["diff_lcs"] is not None]
    ed_vals = [pf["diff_ed"] for pf in per_file if pf["diff_ed"] is not None]
    avg_lcs = round(sum(lcs_vals) / len(lcs_vals), 4) if lcs_vals else None
    avg_ed = round(sum(ed_vals) / len(ed_vals), 4) if ed_vals else None

    # Global: 拼接所有共同文件的 diff 行
    all_orig_diff: list[str] = []
    all_tool_diff: list[str] = []
    for fpath in sorted(common):
        all_orig_diff.extend(get_diff_lines(repo_path, parent_commit, commit_hash, fpath))
        tdl = _extract_tool_diff_lines(instance_output_dir, fpath)
        if tdl is not None:
            all_tool_diff.extend(tdl)

    global_lcs = None
    global_ed = None
    if all_orig_diff and all_tool_diff:
        global_lcs = round(normalized_lcs(all_orig_diff, all_tool_diff, denominator), 4)
        global_ed = round(normalized_edit_distance(all_orig_diff, all_tool_diff, denominator), 4)

    result = {
        "orig_file_count": len(orig_files),
        "tool_file_count": len(tool_files),
        "common_file_count": len(common),
        "only_orig_count": len(only_orig),
        "only_tool_count": len(only_tool),
        "ignored_orig_added_count": len(orig_added_files) if filter_profile == "fair" else 0,
        "file_jaccard": round(file_jaccard, 4),
        "avg_diff_lcs": avg_lcs,
        "avg_diff_edit_sim": avg_ed,
        "global_diff_lcs": global_lcs,
        "global_diff_edit_sim": global_ed,
        "files_only_orig": sorted(only_orig),
        "files_only_tool": sorted(only_tool),
    }
    if verbose:
        result["per_file"] = per_file
    return result


# ── Main ─────────────────────────────────────────────────────────────────────

def fmt(v) -> str:
    return f"{v:.4f}" if v is not None else "N/A"

def rnd(v) -> float | None:
    return round(v, 4) if v is not None else None

def avg_list(vals: list[float]) -> float | None:
    return sum(vals) / len(vals) if vals else None


def main():
    ap = argparse.ArgumentParser(description="Compare tool diffs vs original diffs using ED & LCS.")
    ap.add_argument("--results-file", default="./results/results_custom.jsonl")
    ap.add_argument("--results-dir", default="./results")
    ap.add_argument("--output", default="./results/comparison_report.json")
    ap.add_argument("--report-md", default="./results/comparison_report.md")
    ap.add_argument("--ids", type=str, default=None)
    ap.add_argument("--filter-profile", choices=sorted(FILTER_PROFILES), default="baseline")
    ap.add_argument("--denominator", choices=sorted(NORMALIZATION_DENOMINATORS), default="max")
    ap.add_argument("--verbose", action="store_true", default=False)
    args = ap.parse_args()

    results_path = os.path.abspath(args.results_file)
    results_dir = os.path.abspath(args.results_dir)

    instances = []
    with open(results_path) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            obj = json.loads(line)
            if obj.get("status") != "pass":
                continue
            changed = obj.get("changed_files", [])
            if not any(not should_ignore_path(obj.get("repo", ""), fp, args.filter_profile) for fp in changed):
                continue
            instances.append(obj)

    if args.ids:
        target_ids = set(s.strip() for s in args.ids.split(",") if s.strip())
        instances = [i for i in instances if i.get("instance_id") in target_ids]

    print(f"Comparing {len(instances)} pass instances with filter_profile={args.filter_profile}, denominator={args.denominator}...\n")

    comparisons = []
    for idx, inst in enumerate(instances):
        iid = inst["instance_id"]
        repo = inst["repo"]
        repo_path = REPO_PATHS.get(repo)
        if not repo_path:
            print(f"  SKIP {iid}: unknown repo {repo}")
            continue

        instance_dir = os.path.join(results_dir, iid)
        print(f"  [{idx+1}/{len(instances)}] {iid}...", end=" ", flush=True)

        cmp = compare_instance(
            repo=repo,
            repo_path=repo_path,
            parent_commit=inst["parent_commit"],
            commit_hash=inst["commit_hash"],
            tool_changed_files=inst.get("changed_files", []),
            instance_output_dir=instance_dir,
            filter_profile=args.filter_profile,
            denominator=args.denominator,
            verbose=args.verbose,
        )
        cmp["instance_id"] = iid
        cmp["repo"] = repo
        comparisons.append(cmp)

        print(f"Jaccard={cmp['file_jaccard']:.2f}  "
              f"DiffLCS={fmt(cmp['avg_diff_lcs'])}  "
              f"DiffED={fmt(cmp['avg_diff_edit_sim'])}  "
              f"files={cmp['orig_file_count']}→{cmp['tool_file_count']}")

    total = len(comparisons)
    if total == 0:
        print("No instances to compare.")
        return

    # Aggregate
    a_jaccard = avg_list([c["file_jaccard"] for c in comparisons])
    a_dlcs = avg_list([c["avg_diff_lcs"] for c in comparisons if c["avg_diff_lcs"] is not None])
    a_ded = avg_list([c["avg_diff_edit_sim"] for c in comparisons if c["avg_diff_edit_sim"] is not None])
    a_glcs = avg_list([c["global_diff_lcs"] for c in comparisons if c["global_diff_lcs"] is not None])
    a_ged = avg_list([c["global_diff_edit_sim"] for c in comparisons if c["global_diff_edit_sim"] is not None])
    n_has_diff = sum(1 for c in comparisons if c["avg_diff_lcs"] is not None)

    summary = {
        "filter_profile": args.filter_profile,
        "denominator": args.denominator,
        "total_instances": total,
        "instances_with_diff_comparison": n_has_diff,
        "avg_file_jaccard": rnd(a_jaccard),
        "avg_diff_lcs_similarity": rnd(a_dlcs),
        "avg_diff_edit_similarity": rnd(a_ded),
        "avg_global_diff_lcs": rnd(a_glcs),
        "avg_global_diff_edit_sim": rnd(a_ged),
    }

    buckets = {"exact": 0, "high": 0, "medium": 0, "low": 0, "no_diff": 0}
    for c in comparisons:
        j = c["file_jaccard"]
        dl = c["avg_diff_lcs"]
        if j == 1.0 and dl is not None and dl >= 0.9:
            buckets["exact"] += 1
        elif j >= 0.5 and dl is not None and dl >= 0.5:
            buckets["high"] += 1
        elif j >= 0.3 or (dl is not None and dl >= 0.3):
            buckets["medium"] += 1
        elif dl is None:
            buckets["no_diff"] += 1
        else:
            buckets["low"] += 1
    summary["quality_buckets"] = buckets

    report = {
        "generated_at": datetime.now(_CST).isoformat(),
        "summary": summary,
        "comparisons": comparisons,
    }

    output_path = os.path.abspath(args.output)
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    print(f"\nJSON report: {output_path}")

    # Markdown
    md = []
    md.append("# 工具改动 vs 原始改动 对比报告 (ED & LCS)")
    md.append("")
    md.append(f"**生成时间:** {datetime.now(_CST).strftime('%Y-%m-%d %H:%M CST')}")
    md.append(f"**过滤规则:** {args.filter_profile}")
    md.append(f"**归一化分母:** {args.denominator}")
    md.append(f"**实例数:** {total}")
    md.append("")
    md.append("## 指标说明")
    md.append("")
    md.append("- **File Jaccard**: |共同文件| / |所有文件|，衡量文件集合重合度")
    md.append("- **Diff LCS**: 对每个文件的 diff 行序列计算 LCS / max(len)，衡量改动内容重合度")
    md.append("- **Diff ED**: 1 - EditDistance / max(len)，衡量改动行序列的编辑相似度")
    md.append("- **Global**: 将所有共同文件的 diff 行拼接后整体计算")
    md.append("")
    md.append("## 汇总")
    md.append("")
    md.append("| 指标 | 值 |")
    md.append("|------|-----|")
    md.append(f"| 总实例数 | {total} |")
    md.append(f"| 有 diff 可比 | {n_has_diff} |")
    md.append(f"| 平均 File Jaccard | {fmt(a_jaccard)} |")
    md.append(f"| 平均 Diff LCS (per-file) | {fmt(a_dlcs)} |")
    md.append(f"| 平均 Diff ED (per-file) | {fmt(a_ded)} |")
    md.append(f"| 平均 Global Diff LCS | {fmt(a_glcs)} |")
    md.append(f"| 平均 Global Diff ED | {fmt(a_ged)} |")
    md.append("")
    md.append("### 质量分桶")
    md.append("")
    md.append("| 等级 | 条件 | 数量 | 占比 |")
    md.append("|------|------|------|------|")
    md.append(f"| exact | Jaccard=1.0 且 DiffLCS≥0.9 | {buckets['exact']} | {buckets['exact']/total:.0%} |")
    md.append(f"| high | Jaccard≥0.5 且 DiffLCS≥0.5 | {buckets['high']} | {buckets['high']/total:.0%} |")
    md.append(f"| medium | Jaccard≥0.3 或 DiffLCS≥0.3 | {buckets['medium']} | {buckets['medium']/total:.0%} |")
    md.append(f"| low | 其余 | {buckets['low']} | {buckets['low']/total:.0%} |")
    md.append(f"| no_diff | 无 diff 文件可比 | {buckets['no_diff']} | {buckets['no_diff']/total:.0%} |")
    md.append("")
    md.append("## 详细对比")
    md.append("")
    md.append("| Instance ID | Repo | 原始 | 工具 | 共同 | Jaccard | DiffLCS | DiffED | GlobLCS | GlobED |")
    md.append("|-------------|------|------|------|------|---------|---------|--------|---------|--------|")
    for c in comparisons:
        md.append(
            f"| {c['instance_id']} | {c['repo']} "
            f"| {c['orig_file_count']} | {c['tool_file_count']} | {c['common_file_count']} "
            f"| {fmt(c['file_jaccard'])} | {fmt(c['avg_diff_lcs'])} | {fmt(c['avg_diff_edit_sim'])} "
            f"| {fmt(c['global_diff_lcs'])} | {fmt(c['global_diff_edit_sim'])} |"
        )

    md.append("")
    md.append("## 按仓库汇总")
    md.append("")
    repos: dict[str, list[dict]] = defaultdict(list)
    for c in comparisons:
        repos[c["repo"]].append(c)
    md.append("| Repo | 数量 | Jaccard | DiffLCS | DiffED |")
    md.append("|------|------|---------|---------|--------|")
    for repo, cs in sorted(repos.items()):
        rj = avg_list([c["file_jaccard"] for c in cs])
        rl = avg_list([c["avg_diff_lcs"] for c in cs if c["avg_diff_lcs"] is not None])
        re = avg_list([c["avg_diff_edit_sim"] for c in cs if c["avg_diff_edit_sim"] is not None])
        md.append(f"| {repo} | {len(cs)} | {fmt(rj)} | {fmt(rl)} | {fmt(re)} |")

    md_text = "\n".join(md)
    md_path = os.path.abspath(args.report_md)
    with open(md_path, "w") as f:
        f.write(md_text)
    print(f"Markdown report: {md_path}")

    print(f"\n{'='*60}")
    print(f"总实例: {total} (有 diff 可比: {n_has_diff})")
    print(f"平均 File Jaccard:         {fmt(a_jaccard)}")
    print(f"平均 Diff LCS (per-file):  {fmt(a_dlcs)}")
    print(f"平均 Diff ED  (per-file):  {fmt(a_ded)}")
    print(f"平均 Global Diff LCS:      {fmt(a_glcs)}")
    print(f"平均 Global Diff ED:       {fmt(a_ged)}")
    print(f"质量分桶: {buckets}")


if __name__ == "__main__":
    main()
