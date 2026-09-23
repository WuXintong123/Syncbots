#!/usr/bin/env python3
"""
主流程编排：一条命令完成从原始提交收集到最终数据集的全流程。

完整流程：
  Step 1  collect_commits  →  {name}-raw-commits.jsonl
  Step 2  build_dataset    →  {name}-candidates.jsonl
  Step 3  validate         →  {name}-verified-dataset.jsonl（可选，严格故障案例）

用法示例：
  # GitHub 模式（推荐，元数据最丰富）
  python -m llvm_upgrade_collector.pipeline \\
      --mode github --repo llvm/llvm-project \\
      --output-dir ./output --token $GITHUB_TOKEN

  # 本地 git 模式（无需网络，速度快）
  python -m llvm_upgrade_collector.pipeline \\
      --mode local --repo-path /path/to/repo \\
      --output-dir ./output
"""

from __future__ import annotations

import argparse
import logging
import os
import traceback
from datetime import datetime, timedelta
from pathlib import Path
from typing import Optional

from llvm_upgrade_collector.collect_commits import main as collect_commits
from llvm_upgrade_collector.build_dataset import main as build_dataset
from llvm_upgrade_collector.validate_cases import validate_candidates

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


def _safe_repo_name(repo: str, repo_path: Optional[str]) -> str:
    """从 repo 或 repo_path 中推断一个安全的文件名前缀。"""
    if repo:
        return repo.replace("/", "__")
    if repo_path:
        return Path(repo_path).name
    return "unknown"


def run_pipeline(
    mode: str,
    output_dir: str,
    repo: Optional[str] = None,
    repo_path: Optional[str] = None,
    token: Optional[str] = None,
    branch: str = "HEAD",
    since: Optional[str] = None,
    until: Optional[str] = None,
    last_years: int = 2,
    max_commits: Optional[int] = None,
    diff_filter: bool = True,
    fetch_pr: bool = True,
    skip_collect: bool = False,
    skip_build: bool = False,
    validate: bool = False,
    platform_dir: Optional[str] = None,
    validation_results_dir: Optional[str] = None,
    validation_config: Optional[str] = None,
    build_timeout: int = 7200,
    test_timeout: int = 3600,
    validation_limit: Optional[int] = None,
):
    """
    执行完整的两阶段收集流程。

    Args:
        mode: "github" 或 "local"
        output_dir: 输出目录，Step 1/2 的文件都存放在这里
        repo: GitHub 仓库名（owner/repo），--mode github 时使用
        repo_path: 本地仓库路径，--mode local 时使用
        token: GitHub API token
        branch: 起始分支/SHA
        since: 时间过滤起点（ISO 8601 或 YYYY-MM-DD）；未指定时由 last_years 推算
        until: 时间过滤终点
        last_years: 仅收集最近 N 年的数据（默认 2）；为 0 表示不限制
        max_commits: 最多扫描多少条提交（None=全部）
        diff_filter: 兼容旧调用保留；Step 1 始终检查 LLVM 依赖 diff 和其他文件修改
        fetch_pr: Step 2 是否查询关联 PR
        skip_collect: 跳过 Step 1（用于仅重新执行 Step 2）
        skip_build: 跳过 Step 2（用于仅执行 Step 1）
    """
    if since is None and last_years > 0:
        since_date = datetime.utcnow() - timedelta(days=last_years * 365)
        since = since_date.strftime("%Y-%m-%d")
        logger.info(f"  时间范围    : 最近 {last_years} 年（since={since}）")

    os.makedirs(output_dir, exist_ok=True)
    name = _safe_repo_name(repo, repo_path)
    raw_file = os.path.join(output_dir, f"{name}-raw-commits.jsonl")
    dataset_file = os.path.join(output_dir, f"{name}-candidates.jsonl")
    verified_file = os.path.join(output_dir, f"{name}-verified-dataset.jsonl")

    logger.info("=" * 70)
    logger.info(f"LLVM 升级提交收集流程启动")
    logger.info(f"  模式        : {mode}")
    logger.info(f"  仓库        : {repo or repo_path}")
    logger.info(f"  输出目录    : {output_dir}")
    logger.info(f"  原始提交文件: {raw_file}")
    logger.info(f"  数据集文件  : {dataset_file}")
    logger.info("=" * 70)

    # ── Step 1: 收集原始提交 ──────────────────────────────────────────────────
    if not skip_collect:
        if os.path.exists(raw_file):
            logger.info(f"Step 1: 原始提交文件已存在（{raw_file}），追加模式运行...")
        else:
            logger.info(f"Step 1: 开始扫描提交...")
        try:
            collect_commits(
                mode=mode,
                output=raw_file,
                repo=repo,
                repo_path=repo_path,
                token=token,
                branch=branch,
                since=since,
                until=until,
                max_commits=max_commits,
                diff_filter=diff_filter,
            )
            logger.info(f"✅ Step 1 完成 → {raw_file}")
        except Exception as e:
            logger.error(f"Step 1 失败: {e}")
            traceback.print_exc()
            raise
    else:
        logger.info(f"Step 1: 跳过（--skip-collect）")
        if not os.path.exists(raw_file):
            raise FileNotFoundError(
                f"跳过 Step 1 但原始提交文件不存在：{raw_file}"
            )

    # ── Step 2: 构建数据集 ────────────────────────────────────────────────────
    if not skip_build:
        logger.info(f"Step 2: 开始构建数据集...")
        try:
            build_dataset(
                input_file=raw_file,
                output=dataset_file,
                token=token,
                fetch_pr=fetch_pr,
            )
            logger.info(f"✅ Step 2 完成 → {dataset_file}")
        except Exception as e:
            logger.error(f"Step 2 失败: {e}")
            traceback.print_exc()
            raise
    else:
        logger.info(f"Step 2: 跳过（--skip-build）")

    # ── Step 3: 动态验证基线与仅依赖升级状态 ─────────────────────────────────
    if validate:
        if not platform_dir:
            raise ValueError("--validate requires --platform-dir")
        validation_results_dir = validation_results_dir or os.path.join(
            output_dir, "validation-results"
        )
        logger.info("Step 3: 验证 before 构建测试通过且仅升级依赖后失败...")
        try:
            validate_candidates(
                input_file=dataset_file,
                output=verified_file,
                platform_dir=platform_dir,
                results_dir=validation_results_dir,
                config=validation_config,
                build_timeout=build_timeout,
                test_timeout=test_timeout,
                limit=validation_limit,
            )
            logger.info(f"✅ Step 3 完成 → {verified_file}")
        except Exception as e:
            logger.error(f"Step 3 失败: {e}")
            traceback.print_exc()
            raise
    else:
        logger.info("Step 3: 跳过（使用 --validate 启用动态验证）")

    logger.info("=" * 70)
    logger.info("🎉 流程完成！")
    logger.info(f"  原始提交 : {raw_file}")
    logger.info(f"  数据集   : {dataset_file}")
    if validate:
        logger.info(f"  已验证集 : {verified_file}")
    logger.info("=" * 70)


def main():
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )

    # 基础参数
    parser.add_argument(
        "--mode",
        choices=["github", "local"],
        required=True,
        help="收集模式：github（GitHub API）或 local（本地 git）",
    )
    parser.add_argument(
        "--output-dir",
        dest="output_dir",
        type=str,
        required=True,
        help="输出目录（Step 1/2 的文件都保存在此）",
    )

    # 仓库来源
    parser.add_argument(
        "--repo",
        type=str,
        default=None,
        help="GitHub 仓库名（owner/repo），--mode github 时使用",
    )
    parser.add_argument(
        "--repo-path",
        dest="repo_path",
        type=str,
        default=None,
        help="本地 git 仓库路径，--mode local 时使用",
    )

    # GitHub 认证
    parser.add_argument(
        "--token",
        type=str,
        default=None,
        help="GitHub API token（也可通过 GITHUB_TOKEN 环境变量传入）",
    )

    # 提交过滤
    parser.add_argument(
        "--branch",
        type=str,
        default="HEAD",
        help="起始分支或 SHA（默认 HEAD）",
    )
    parser.add_argument(
        "--since",
        type=str,
        default=None,
        help="仅收集此时间之后的提交（YYYY-MM-DD 或 ISO 8601）",
    )
    parser.add_argument(
        "--until",
        type=str,
        default=None,
        help="仅收集此时间之前的提交（YYYY-MM-DD 或 ISO 8601）",
    )
    parser.add_argument(
        "--last-years",
        type=int,
        default=2,
        help="未指定 --since 时仅扫描最近 N 年；0 表示不限制",
    )
    parser.add_argument(
        "--max-commits",
        dest="max_commits",
        type=int,
        default=None,
        help="最多扫描多少条提交（不指定则扫描全部）",
    )

    # 行为控制
    parser.add_argument(
        "--no-diff-filter",
        dest="diff_filter",
        action="store_false",
        help="已弃用；Step 1 始终要求 LLVM 依赖变更和其他文件修改",
    )
    parser.add_argument(
        "--no-pr",
        dest="fetch_pr",
        action="store_false",
        help="Step 2 不查询关联 PR 信息（节省 API 配额）",
    )
    parser.add_argument(
        "--skip-collect",
        dest="skip_collect",
        action="store_true",
        help="跳过 Step 1（仅重新执行 Step 2，要求原始文件已存在）",
    )
    parser.add_argument(
        "--skip-build",
        dest="skip_build",
        action="store_true",
        help="跳过 Step 2（仅执行 Step 1）",
    )

    parser.add_argument(
        "--validate",
        action="store_true",
        help="运行基线/仅依赖升级动态验证，并只输出满足故障条件的 verified dataset",
    )
    parser.add_argument(
        "--platform-dir",
        default=None,
        help="llvm-upgrade-test-platform 根目录（--validate 时必填）",
    )
    parser.add_argument(
        "--validation-results-dir",
        default=None,
        help="动态验证日志与中间结果目录",
    )
    parser.add_argument(
        "--validation-config",
        default=None,
        help="测试平台 repos.yaml；默认使用测试平台自身配置",
    )
    parser.add_argument(
        "--validation-build-timeout",
        dest="build_timeout",
        type=int,
        default=7200,
        help="每个构建阶段的超时秒数",
    )
    parser.add_argument(
        "--validation-test-timeout",
        dest="test_timeout",
        type=int,
        default=3600,
        help="每个测试阶段的超时秒数",
    )
    parser.add_argument(
        "--validation-limit",
        type=int,
        default=None,
        help="最多动态验证多少条候选（调试用）",
    )

    args = parser.parse_args()

    # 环境变量兜底
    if args.token is None:
        args.token = os.environ.get("GITHUB_TOKEN")

    run_pipeline(
        mode=args.mode,
        output_dir=args.output_dir,
        repo=args.repo,
        repo_path=args.repo_path,
        token=args.token,
        branch=args.branch,
        since=args.since,
        until=args.until,
        last_years=args.last_years,
        max_commits=args.max_commits,
        diff_filter=args.diff_filter,
        fetch_pr=args.fetch_pr,
        skip_collect=args.skip_collect,
        skip_build=args.skip_build,
        validate=args.validate,
        platform_dir=args.platform_dir,
        validation_results_dir=args.validation_results_dir,
        validation_config=args.validation_config,
        build_timeout=args.build_timeout,
        test_timeout=args.test_timeout,
        validation_limit=args.validation_limit,
    )


if __name__ == "__main__":
    main()
