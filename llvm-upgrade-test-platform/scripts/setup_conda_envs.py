#!/usr/bin/env python3
"""Create or update the repository-specific Conda environments."""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys

try:
    import yaml
except ImportError as exc:
    raise SystemExit("PyYAML is required: pip install pyyaml") from exc


def load_config(path: str) -> dict:
    with open(path, encoding="utf-8") as source:
        return yaml.safe_load(source) or {}


def existing_environments(conda_executable: str) -> dict[str, str]:
    completed = subprocess.run(
        [conda_executable, "env", "list", "--json"],
        capture_output=True,
        text=True,
    )
    if completed.returncode != 0:
        raise RuntimeError(
            f"Cannot list Conda environments: {completed.stderr.strip()}"
        )
    payload = json.loads(completed.stdout)
    return {
        os.path.basename(os.path.normpath(prefix)): prefix
        for prefix in payload.get("envs", [])
    }


def selected_environments(config: dict, config_path: str, repos: set[str]) -> list[tuple[str, str, str]]:
    config_dir = os.path.dirname(os.path.abspath(config_path))
    selected: list[tuple[str, str, str]] = []
    seen: set[str] = set()
    for repo_name, repo_conf in config.get("repos", {}).items():
        if repos and repo_name not in repos:
            continue
        env_name = str(repo_conf.get("conda_env", "") or "").strip()
        env_file = str(repo_conf.get("conda_env_file", "") or "").strip()
        if not env_name or not env_file:
            continue
        env_path = env_file if os.path.isabs(env_file) else os.path.join(config_dir, env_file)
        env_path = os.path.abspath(env_path)
        if not os.path.isfile(env_path):
            raise FileNotFoundError(f"Environment file not found: {env_path}")
        if env_name not in seen:
            selected.append((repo_name, env_name, env_path))
            seen.add(env_name)
    return selected


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    default_config = os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
        "config",
        "repos.yaml",
    )
    parser.add_argument("--config", default=default_config)
    parser.add_argument(
        "--repo",
        action="append",
        default=[],
        help="Only provision this owner/repo; repeat for multiple repositories",
    )
    parser.add_argument(
        "--update",
        action="store_true",
        help="Update and prune environments that already exist",
    )
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    config = load_config(args.config)
    conda_executable = str(config.get("conda_executable", "conda") or "conda")
    requested = set(args.repo)
    environments = selected_environments(config, args.config, requested)
    if requested:
        configured_repos = {repo for repo, _, _ in environments}
        missing = requested - configured_repos
        if missing:
            raise SystemExit(f"No Conda environment configured for: {', '.join(sorted(missing))}")

    existing = existing_environments(conda_executable)
    for repo_name, env_name, env_file in environments:
        if env_name in existing and not args.update:
            print(f"[skip] {repo_name}: {env_name} already exists at {existing[env_name]}")
            continue
        if env_name in existing:
            command = [
                conda_executable, "env", "update", "--name", env_name,
                "--file", env_file, "--prune",
            ]
            action = "update"
        else:
            command = [conda_executable, "env", "create", "--file", env_file]
            action = "create"
        print(f"[{action}] {repo_name}: {env_name} from {env_file}")
        if not args.dry_run:
            subprocess.run(command, check=True)

    if not args.dry_run:
        print("Repository Conda environments are ready.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
