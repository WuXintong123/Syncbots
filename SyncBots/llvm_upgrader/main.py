"""CLI entry point for the LLVM multi-agent upgrader.

Subcommands:
  upgrade        Full auto-upgrade pipeline for repos in a directory
  upgrade-single Single-repo upgrade (compatible with llvm-upgrade-eval --upgrade-cmd)
  analyze        Scan and analyze only (no code modification)
"""

from __future__ import annotations

import argparse
import logging
import os
import sys

from rich.console import Console
from rich.logging import RichHandler

console = Console()


def setup_logging(verbose: bool = False) -> None:
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(
        level=level,
        format="%(message)s",
        datefmt="[%X]",
        handlers=[RichHandler(console=console, rich_tracebacks=True, show_path=False)],
    )


def cmd_upgrade(args: argparse.Namespace) -> int:
    """Full multi-repo upgrade pipeline."""
    from .config import load_configs
    from .graph import build_graph, create_initial_state

    repos = load_configs(
        repos_dir=args.repos_dir,
        config_file=args.config,
        repo_filter=args.repos,
    )

    if not repos:
        console.print("[red]No repositories found to upgrade.[/red]")
        return 1

    if args.base_ref:
        for r in repos:
            if not r.base_ref:
                r.base_ref = args.base_ref
    if args.base_llvm:
        for r in repos:
            if not r.base_llvm:
                r.base_llvm = args.base_llvm

    console.print(f"[bold]LLVM Upgrader[/bold] - {len(repos)} repo(s) to process")
    for r in repos:
        suffix = f" @ {r.base_ref}" if r.base_ref else ""
        if r.base_llvm:
            suffix += f" (LLVM: {r.base_llvm[:12]})"
        console.print(f"  - {r.repo_name} ({r.local_path}{suffix})")

    override_model = args.model if args.model != "auto" else None

    initial_state = create_initial_state(
        repos=repos,
        target_llvm_hash=args.target_hash or "",
        target_llvm_version=args.target_version or "",
        max_iterations=args.max_iterations,
    )

    graph = build_graph(
        output_dir=args.output_dir,
        analyze=not args.skip_analysis,
        llm_config_path=args.llm_config,
        override_model=override_model,
    )
    app = graph.compile()

    console.print("\n[bold green]Starting upgrade pipeline...[/bold green]\n")

    final_state = app.invoke(initial_state)

    console.print("\n[bold green]Pipeline complete.[/bold green]")
    console.print(f"Results saved to: {args.output_dir}")

    _print_final_summary(final_state)
    return 0


def cmd_upgrade_single(args: argparse.Namespace) -> int:
    """Single-repo upgrade (eval framework compatible).

    This mode directly upgrades one repo without scanning or reporting.
    It exits with 0 on success, non-zero on failure.
    """
    from .config import load_configs
    from .graph import create_initial_state
    from .state import RepoInfo

    repo_filter = [args.repo] if args.repo else None

    if args.repo_path:
        from .config import (
            KNOWN_LLVM_ANCHORS,
            _default_build_commands,
            _default_clean_commands,
            _default_env,
            _default_test_commands,
        )
        anchor = next(
            (a for a in KNOWN_LLVM_ANCHORS if args.repo in a["repo_name"]),
            None,
        )
        if not anchor:
            console.print(f"[red]Unknown repo: {args.repo}[/red]")
            return 1

        repo_name = anchor["repo_name"]
        repo_path = os.path.abspath(args.repo_path)
        repos = [
            RepoInfo(
                repo_name=repo_name,
                local_path=repo_path,
                llvm_dep_type=anchor["llvm_dep_type"],
                llvm_dep_path=anchor["llvm_dep_path"],
                base_ref=args.base_ref or "",
                base_llvm=args.base_llvm or "",
                clean_commands=_default_clean_commands(repo_name),
                build_commands=_default_build_commands(repo_name, repo_path),
                test_commands=_default_test_commands(repo_name),
                env=_default_env(repo_name),
            )
        ]
    else:
        repos = load_configs(
            repos_dir=args.repos_dir,
            config_file=args.config,
            repo_filter=repo_filter,
        )

    if not repos:
        console.print(f"[red]Repo not found: {args.repo}[/red]")
        return 1

    repo = repos[0]
    if args.base_ref:
        repo.base_ref = args.base_ref
    if args.base_llvm:
        repo.base_llvm = args.base_llvm
    console.print(f"[bold]Single-repo upgrade: {repo.repo_name}[/bold]")
    if repo.base_ref:
        console.print(f"  Base ref: {repo.base_ref}")
    if repo.base_llvm:
        console.print(f"  Base LLVM: {repo.base_llvm}")

    override_model = args.model if args.model != "auto" else None
    from .graph import build_graph, create_initial_state

    initial_state = create_initial_state(
        repos=[repo],
        target_llvm_hash=args.target_llvm or "",
        max_iterations=args.max_iterations,
    )

    graph = build_graph(
        output_dir=args.output_dir,
        analyze=True,
        llm_config_path=args.llm_config,
        override_model=override_model,
    )
    app = graph.compile()
    final_state = app.invoke(initial_state)

    repo_dicts = final_state.get("repos", [])
    if repo_dicts:
        status = repo_dicts[0].get("status", "unknown")
        if status == "pass":
            console.print("[bold green]Upgrade successful![/bold green]")
            return 0
        else:
            console.print(f"[bold red]Upgrade failed: {status}[/bold red]")
            return 1

    return 1


def cmd_analyze(args: argparse.Namespace) -> int:
    """Scan and analyze only (no code modification)."""
    from .config import load_configs
    from .graph import build_analyze_only_graph, create_initial_state

    repos = load_configs(
        repos_dir=args.repos_dir,
        config_file=args.config,
        repo_filter=args.repos,
    )

    if not repos:
        console.print("[red]No repositories found.[/red]")
        return 1

    if args.base_ref:
        for r in repos:
            if not r.base_ref:
                r.base_ref = args.base_ref
    if args.base_llvm:
        for r in repos:
            if not r.base_llvm:
                r.base_llvm = args.base_llvm

    console.print(f"[bold]LLVM Analyzer[/bold] - {len(repos)} repo(s)")

    override_model = args.model if args.model != "auto" else None
    initial_state = create_initial_state(
        repos=repos,
        target_llvm_hash=args.target_hash or "",
        target_llvm_version=args.target_version or "",
    )

    graph = build_analyze_only_graph(
        llm_config_path=args.llm_config,
        override_model=override_model,
    )
    app = graph.compile()

    console.print("\n[bold]Running scan and analysis...[/bold]\n")
    final_state = app.invoke(initial_state)

    for msg in final_state.get("messages", []):
        if hasattr(msg, "content"):
            console.print(msg.content)

    return 0


def _print_final_summary(state: dict) -> None:
    """Print a final status table."""
    repos = state.get("repos", [])
    if not repos:
        return

    console.print("\n[bold]Final Status:[/bold]")
    for r in repos:
        status = r.get("status", "unknown")
        name = r.get("repo_name", "?")
        icon = {"pass": "[green]PASS[/green]", "skipped": "[dim]SKIP[/dim]"}.get(
            status, f"[red]{status.upper()}[/red]"
        )
        console.print(f"  {icon}  {name}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="llvm-upgrader",
        description="Multi-agent LLVM automatic upgrade tool",
    )
    parser.add_argument("-v", "--verbose", action="store_true", help="Enable debug logging")

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # ── upgrade ──
    p_upgrade = subparsers.add_parser("upgrade", help="Full multi-repo upgrade pipeline")
    p_upgrade.add_argument("--repos-dir", default=".", help="Directory containing repos (default: .)")
    p_upgrade.add_argument("--config", help="Path to TEST_SYSTEM_REPOS.json config file")
    p_upgrade.add_argument("--repos", nargs="+", help="Filter to specific repo names")
    p_upgrade.add_argument("--base-ref", help="Base commit/branch/tag for all downstream repos to start from")
    p_upgrade.add_argument("--base-llvm", help="LLVM commit hash corresponding to base-ref (the starting LLVM version)")
    p_upgrade.add_argument("--target-hash", help="Target LLVM commit hash (default: main HEAD)")
    p_upgrade.add_argument("--target-version", help="Target LLVM version string")
    p_upgrade.add_argument("--max-iterations", type=int, default=5, help="Max fix iterations per repo")
    p_upgrade.add_argument("--output-dir", default="./upgrade_results", help="Output directory")
    p_upgrade.add_argument("--llm-config", help="Path to llm_config.yaml (per-agent LLM configuration)")
    p_upgrade.add_argument("--model", default="auto", help="Override LLM model for all agents ('auto' = use config file)")
    p_upgrade.add_argument("--max-tokens", type=int, default=8192, help="Max LLM output tokens")
    p_upgrade.add_argument("--skip-analysis", action="store_true", help="Skip changelog analysis")

    # ── upgrade-single ──
    p_single = subparsers.add_parser(
        "upgrade-single",
        help="Single-repo upgrade (eval framework compatible)",
    )
    p_single.add_argument("--repo", required=True, help="Repository name (e.g., 'circt' or 'llvm/circt')")
    p_single.add_argument("--repo-path", help="Path to the repository")
    p_single.add_argument("--base-ref", help="Base commit/branch/tag of the downstream repo to start from")
    p_single.add_argument("--base-llvm", help="LLVM commit hash corresponding to base-ref (the starting LLVM version)")
    p_single.add_argument("--target-llvm", help="Target LLVM commit hash")
    p_single.add_argument("--repos-dir", default=".", help="Directory containing repos")
    p_single.add_argument("--config", help="Path to config file")
    p_single.add_argument("--max-iterations", type=int, default=5, help="Max fix iterations")
    p_single.add_argument("--output-dir", default="./upgrade_results", help="Output directory")
    p_single.add_argument("--llm-config", help="Path to llm_config.yaml (per-agent LLM configuration)")
    p_single.add_argument("--model", default="auto", help="Override LLM model for all agents ('auto' = use config file)")

    # ── analyze ──
    p_analyze = subparsers.add_parser("analyze", help="Scan and analyze only (no code changes)")
    p_analyze.add_argument("--repos-dir", default=".", help="Directory containing repos")
    p_analyze.add_argument("--config", help="Path to config file")
    p_analyze.add_argument("--repos", nargs="+", help="Filter to specific repo names")
    p_analyze.add_argument("--base-ref", help="Base commit/branch/tag for all downstream repos")
    p_analyze.add_argument("--base-llvm", help="LLVM commit hash corresponding to base-ref (the starting LLVM version)")
    p_analyze.add_argument("--target-hash", help="Target LLVM commit hash")
    p_analyze.add_argument("--target-version", help="Target LLVM version string")
    p_analyze.add_argument("--llm-config", help="Path to llm_config.yaml (per-agent LLM configuration)")
    p_analyze.add_argument("--model", default="auto", help="Override LLM model for all agents ('auto' = use config file)")

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    setup_logging(args.verbose)

    if args.command is None:
        parser.print_help()
        sys.exit(1)

    handlers = {
        "upgrade": cmd_upgrade,
        "upgrade-single": cmd_upgrade_single,
        "analyze": cmd_analyze,
    }

    handler = handlers.get(args.command)
    if handler is None:
        parser.print_help()
        sys.exit(1)

    try:
        exit_code = handler(args)
    except KeyboardInterrupt:
        console.print("\n[yellow]Interrupted.[/yellow]")
        exit_code = 130
    except Exception as e:
        console.print(f"\n[red]Error: {e}[/red]")
        logging.getLogger(__name__).exception("Unhandled error")
        exit_code = 1

    sys.exit(exit_code)


if __name__ == "__main__":
    main()
