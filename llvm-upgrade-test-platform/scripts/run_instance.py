#!/usr/bin/env python3
"""
对单条 instance 执行 Codex LLVM 升级三类消融评测。

流程:
  1. 清理仓库 → checkout parent_commit → git submodule update --init --progress
     → 将 LLVM 版本切换为 llvm_hash_after
  2. 调用 Codex 一次完成代码升级
     - category1: 有知识库，无 Codex 会话内编译驱动
     - category2: 无知识库，有 Codex 会话内编译驱动
     - syncbots: 有知识库，有 Codex 会话内编译驱动
  3. Codex 结束后仅执行一次构建和一次测试，不反馈失败、不重试
  4. 解析结果，写入 results.jsonl

用法:
  python run_instance.py --data-dir ./data/qualified-dataset --results-dir ./results \\
      --instance-id llvm__torch-mlir-1b221cd8cc3f --tool codex
"""

import argparse
import hashlib
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import time
from contextlib import nullcontext
from datetime import datetime, timezone, timedelta
from pathlib import Path

_CST = timezone(timedelta(hours=8))

_PLATFORM_ROOT = Path(__file__).resolve().parents[1]
if str(_PLATFORM_ROOT) not in sys.path:
    sys.path.insert(0, str(_PLATFORM_ROOT))

try:
    import yaml
except ImportError:
    yaml = None

from migration_knowledge import retrieve_context, write_context
from codex_kb_runner import (
    CATEGORY_PROFILES,
    DEFAULT_SKILL_NAME,
    EVALUATION_PROTOCOL,
    PROMPT_PROFILES,
    MCP_SERVER_CONFIG_NAME,
    MCP_SERVER_NAME,
    MCP_TOOL_NAME,
    build_codex_command,
    compact_migration_context,
    expose_skill_to_repository,
    disabled_upgrade_skill_paths,
    get_category_profile,
    render_upgrade_prompt,
    validate_upgrade_skill,
    validate_prompt_profile,
    validate_result_profile,
)
from codex_kb_runner.guardrail import RepeatedFailureGuard
from codex_kb_runner.session_status import SessionStatus

KNOWN_LLVM_ANCHORS = {
    "llvm/circt": {"llvm_dep_type": "submodule", "llvm_dep_path": "llvm"},
    "iree-org/iree": {"llvm_dep_type": "submodule", "llvm_dep_path": "third_party/llvm-project"},
    "triton-lang/triton": {"llvm_dep_type": "hash_file", "llvm_dep_path": "cmake/llvm-hash.txt"},
    "openxla/stablehlo": {"llvm_dep_type": "hash_file", "llvm_dep_path": "build_tools/llvm_version.txt"},
    "llvm/torch-mlir": {"llvm_dep_type": "submodule", "llvm_dep_path": "externals/llvm-project"},
}

TOOL_CHOICES = ("codex",)
TEST_CATEGORIES = tuple(CATEGORY_PROFILES)


# ── Helpers ──────────────────────────────────────────────────────────────────

def load_config(config_path: str) -> dict:
    if not os.path.isfile(config_path):
        return {"repos": {}, "syncbots_path": ""}
    with open(config_path) as f:
        config = yaml.safe_load(f) or {"repos": {}, "syncbots_path": ""}
    root = Path(__file__).resolve().parents[2]
    variables = dict(os.environ)
    variables.setdefault("SYNCBOTS_ROOT", str(root))
    variables.setdefault("SYNCBOTS_WORKSPACE", str(root))
    variables.setdefault("SYNCBOTS_REPOS", str(root / "external/repos"))
    variables.setdefault("CONDA_EXE", shutil.which("conda") or "conda")
    def expand(value):
        if isinstance(value, str):
            return re.sub(r"\$\{([A-Z_][A-Z_0-9]*)\}",
                          lambda match: variables.get(match[1], match[0]), value)
        if isinstance(value, list):
            return [expand(item) for item in value]
        if isinstance(value, dict):
            return {key: expand(item) for key, item in value.items()}
        return value
    return expand(config)


def make_instance_id(repo: str, commit_hash: str) -> str:
    return f"{repo.replace('/', '__')}-{commit_hash[:12]}"


def find_instance(data_dir: str, instance_id: str) -> dict | None:
    """从 data_dir 下的 *.jsonl 文件中查找 instance。

    支持两种格式:
      - 有 instance_id 字段的记录 (*-dataset.jsonl)
      - 无 instance_id 字段的记录 (results.jsonl)，按 repo+commit_hash 匹配
    """
    repo_key = instance_id.rsplit("-", 1)[0]
    repo_slug = repo_key.replace("__", "/", 1)
    repo_name = repo_slug.split("/")[-1]
    commit_prefix = instance_id.rsplit("-", 1)[-1] if "-" in instance_id else ""

    candidates = [
        os.path.join(data_dir, f"{repo_key}-candidates.jsonl"),
        os.path.join(data_dir, f"{repo_name}-candidates.jsonl"),
        os.path.join(data_dir, f"{repo_key}-verified-dataset.jsonl"),
        os.path.join(data_dir, f"{repo_name}-verified-dataset.jsonl"),
        os.path.join(data_dir, "results.jsonl"),
        os.path.join(data_dir, f"{repo_name}-dataset.jsonl"),
        os.path.join(data_dir, f"{repo_key}-dataset.jsonl"),
    ]
    if os.path.isdir(data_dir):
        for name in sorted(os.listdir(data_dir)):
            if name.endswith(".jsonl"):
                p = os.path.join(data_dir, name)
                if p not in candidates:
                    candidates.append(p)

    seen: set[str] = set()
    for path in candidates:
        path = os.path.normpath(path)
        if path in seen or not os.path.isfile(path):
            continue
        seen.add(path)
        with open(path) as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    obj = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if obj.get("instance_id") == instance_id:
                    return obj
                if (commit_prefix
                        and obj.get("commit_hash", "").startswith(commit_prefix)
                        and make_instance_id(obj.get("repo", ""), obj.get("commit_hash", "")) == instance_id):
                    return obj
    return None


def _kill_process_tree(proc, log=None):
    """终止进程及其所有子进程。"""
    import signal
    try:
        pgid = os.getpgid(proc.pid)
        os.killpg(pgid, signal.SIGTERM)
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            os.killpg(pgid, signal.SIGKILL)
        if log:
            log(f"Killed process tree (pgid={pgid})")
    except (ProcessLookupError, PermissionError):
        pass
    except Exception:
        try:
            proc.kill()
        except Exception:
            pass


def run_cmd(cmd, cwd, timeout=300, env=None, stream=False, stream_tag=""):
    """执行命令，返回 (returncode, stdout, stderr)。

    stream=True 时实时输出 stdout/stderr，同时仍然捕获完整内容。
    """
    import threading

    run_env = os.environ.copy()
    if env:
        run_env.update(env)

    if not stream:
        try:
            r = subprocess.run(
                cmd if isinstance(cmd, list) else cmd,
                shell=isinstance(cmd, str),
                executable="/bin/bash" if isinstance(cmd, str) else None,
                cwd=cwd,
                capture_output=True,
                text=True,
                timeout=timeout,
                env=run_env,
            )
            return r.returncode, r.stdout, r.stderr
        except subprocess.TimeoutExpired:
            return -1, "", f"Timeout after {timeout}s"
        except Exception as e:
            return -1, "", str(e)

    tag = stream_tag or "cmd"
    stdout_parts: list[str] = []
    stderr_parts: list[str] = []

    def _reader(stream_obj, dest: list[str], is_stderr: bool):
        try:
            for line in iter(stream_obj.readline, ""):
                dest.append(line)
                text = line.rstrip("\n")
                if not text:
                    continue
                if is_stderr and re.search(
                    r"error:|Error |FAILED|fatal error|undefined reference|:\d+:\d+: (?:error|warning):",
                    text, re.IGNORECASE,
                ):
                    print(f"  {tag}| {text}", flush=True)
                elif not is_stderr:
                    print(f"  {tag}| {text}", flush=True)
            stream_obj.close()
        except Exception:
            pass

    try:
        is_shell = isinstance(cmd, str)
        proc = subprocess.Popen(
            cmd if isinstance(cmd, list) else cmd,
            shell=is_shell,
            executable="/bin/bash" if is_shell else None,
            cwd=cwd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            env=run_env,
            start_new_session=True,
        )
        t_out = threading.Thread(
            target=_reader, args=(proc.stdout, stdout_parts, False), daemon=True,
        )
        t_err = threading.Thread(
            target=_reader, args=(proc.stderr, stderr_parts, True), daemon=True,
        )
        t_out.start()
        t_err.start()

        proc.wait(timeout=timeout)
        t_out.join(timeout=10)
        t_err.join(timeout=10)

        return proc.returncode, "".join(stdout_parts), "".join(stderr_parts)
    except subprocess.TimeoutExpired:
        _kill_process_tree(proc)
        return -1, "".join(stdout_parts), f"Timeout after {timeout}s"
    except KeyboardInterrupt:
        _kill_process_tree(proc)
        raise
    except Exception as e:
        return -1, "", str(e)


def _extract_error(output: str, max_len: int = 6000) -> str:
    """从构建/测试输出中提取包含 error 的片段。

    优先提取 C/C++ 编译器的具体错误（file:line: error: ...），
    这些信息对 AI 工具修复代码至关重要。
    """
    if len(output) <= max_len:
        return output

    lines = output.split("\n")

    # 1) 优先收集 C/C++ 编译器错误行（file:line:col: error: ...）
    compiler_error_indices = [
        i for i, L in enumerate(lines)
        if re.search(r":\d+:\d+: (?:error|fatal error):", L)
    ]

    # 2) 收集 FAILED 行（ninja 报告的失败目标）
    failed_indices = [
        i for i, L in enumerate(lines)
        if re.search(r"FAILED:", L)
    ]

    # 3) 通用 error 行
    general_error_indices = [
        i for i, L in enumerate(lines)
        if re.search(r"error:|Error |FAILED|fatal error|undefined reference", L, re.IGNORECASE)
    ]

    snippets: list[str] = []
    seen_ranges: set[int] = set()

    def _add_snippet(indices: list[int], context_before: int = 3, context_after: int = 5):
        for idx in indices:
            start = max(0, idx - context_before)
            end = min(len(lines), idx + context_after + 1)
            new_lines = [j for j in range(start, end) if j not in seen_ranges]
            if not new_lines:
                continue
            for j in range(start, end):
                seen_ranges.add(j)
            snippets.append("\n".join(lines[start:end]))

    # 优先加入编译器错误（最有价值）
    _add_snippet(compiler_error_indices, context_before=2, context_after=3)

    # 再加入 FAILED 行
    _add_snippet(failed_indices, context_before=1, context_after=2)

    # 如果还没有足够信息，加入通用 error 行
    if not snippets:
        _add_snippet(general_error_indices, context_before=3, context_after=10)

    # 始终附加输出末尾（通常包含 make/cmake 的最终错误摘要）
    tail = "\n".join(lines[-20:])

    if snippets:
        combined = "\n...\n".join(snippets)
        result = combined + "\n...\n" + tail
        return result[:max_len] if len(result) > max_len else result

    return output[-max_len:]


def _log(tag: str):
    def printer(msg: str):
        print(f"[{tag}] {msg}", flush=True)
    return printer


# ── Step 1: Prepare ─────────────────────────────────────────────────────────

def prepare_repo(
    repo_dir: str,
    parent_commit: str,
    llvm_hash_after: str,
    llvm_dep_type: str,
    llvm_dep_path: str,
    clean_commands: list[str] | None = None,
):
    """
    每次测试前的仓库准备：
      1. 执行清理命令（移除构建产物）
      2. git reset --hard HEAD && git clean -fd
      3. git fetch + git checkout parent_commit
      4. git submodule update --init --progress
      5. 将 LLVM 版本切换为 llvm_hash_after
    """
    log = _log("prepare")

    log("Cleaning build artifacts")
    for cmd in (clean_commands or []):
        run_cmd(cmd, repo_dir, timeout=120)

    log("Discarding all local modifications")
    run_cmd("git checkout -- .", repo_dir)
    run_cmd("git reset --hard HEAD", repo_dir)
    run_cmd("git clean -fdx -e build/", repo_dir)
    run_cmd("git submodule foreach --recursive 'git checkout -- . && git reset --hard HEAD && git clean -fd'",
            repo_dir, timeout=120)

    log(f"Checking out parent commit {parent_commit[:12]}")
    rc, _, err = run_cmd(f"git fetch origin {parent_commit}", repo_dir, timeout=600)
    if rc != 0:
        run_cmd("git fetch origin", repo_dir, timeout=600)
    rc, _, err = run_cmd(f"git checkout {parent_commit}", repo_dir, timeout=60)
    if rc != 0:
        raise RuntimeError(f"git checkout {parent_commit[:12]} failed: {err.strip()}")

    log("Running git submodule update --init --recursive --progress")
    rc, _, err = run_cmd(
        "git submodule update --init --recursive --progress", repo_dir, timeout=600,
    )
    if rc != 0:
        log(f"WARNING submodule update returned {rc}: {err[:200]}")

    log(f"Setting LLVM to target version {llvm_hash_after[:12]}")
    if llvm_dep_type == "submodule":
        sub_path = os.path.join(repo_dir, llvm_dep_path)
        if os.path.isdir(sub_path):
            rc, _, _ = run_cmd(
                f"git fetch origin {llvm_hash_after}", sub_path, timeout=600,
            )
            if rc != 0:
                run_cmd("git fetch origin", sub_path, timeout=600)
            rc, _, err = run_cmd(
                f"git checkout {llvm_hash_after}", sub_path, timeout=60,
            )
            if rc != 0:
                log(f"WARNING LLVM submodule checkout failed: {err[:200]}")
    elif llvm_dep_type == "hash_file":
        hash_file = os.path.join(repo_dir, llvm_dep_path)
        os.makedirs(os.path.dirname(hash_file) or ".", exist_ok=True)
        with open(hash_file, "w") as f:
            f.write(llvm_hash_after + "\n")

    log(f"Done — parent={parent_commit[:12]}, LLVM={llvm_hash_after[:12]}")
    log(f"Preparation finished at {datetime.now(_CST).strftime('%H:%M:%S')} CST")


# ── Build/Test commands (from SyncBots/llvm_upgrader/config.py) ─────────────

_CONDA_PREFIX_CACHE: dict[tuple[str, str], str] = {}


def resolve_conda_prefix(conda_env: str, conda_executable: str = "conda") -> str:
    """Resolve a Conda environment name or prefix and fail clearly if missing."""
    if not conda_env:
        return ""
    if os.path.isabs(conda_env):
        prefix = os.path.abspath(conda_env)
    else:
        cache_key = (conda_executable, conda_env)
        if cache_key in _CONDA_PREFIX_CACHE:
            return _CONDA_PREFIX_CACHE[cache_key]
        completed = subprocess.run(
            [conda_executable, "env", "list", "--json"],
            capture_output=True, text=True,
        )
        if completed.returncode != 0:
            raise RuntimeError(
                f"Cannot list Conda environments with {conda_executable}: "
                f"{completed.stderr.strip()}"
            )
        try:
            prefixes = json.loads(completed.stdout).get("envs", [])
        except json.JSONDecodeError as exc:
            raise RuntimeError("Invalid JSON from conda env list --json") from exc
        matches = [
            path for path in prefixes
            if os.path.basename(os.path.normpath(path)) == conda_env
        ]
        if not matches:
            raise RuntimeError(
                f"Conda environment not found: {conda_env}. "
                "Run scripts/setup_conda_envs.py first."
            )
        prefix = os.path.abspath(matches[0])
        _CONDA_PREFIX_CACHE[cache_key] = prefix
    python_path = os.path.join(prefix, "bin", "python")
    if not os.path.isfile(python_path):
        raise RuntimeError(f"Conda environment has no Python executable: {python_path}")
    return prefix


def configure_repo_environment(env: dict | None, repo_conf: dict | None) -> dict:
    """Return a build/test environment isolated in the repo-specific Conda env."""
    configured = dict(env or {})
    repo_conf = repo_conf or {}
    conda_env = str(repo_conf.get("conda_env", "") or "").strip()
    if conda_env:
        conda_executable = str(repo_conf.get("conda_executable", "conda") or "conda")
        prefix = resolve_conda_prefix(conda_env, conda_executable)
        inherited_path = configured.get("PATH", os.environ.get("PATH", ""))
        configured.update({
            "PATH": os.path.join(prefix, "bin") + os.pathsep + inherited_path,
            "CONDA_PREFIX": prefix,
            "CONDA_DEFAULT_ENV": conda_env,
            "CONDA_SHLVL": "1",
            "PYTHONNOUSERSITE": "1",
        })
        if not repo_conf.get("preserve_pythonpath", False):
            configured["PYTHONPATH"] = ""

    repo_env = repo_conf.get("env", {}) or {}
    if not isinstance(repo_env, dict):
        raise RuntimeError("Repository environment must be a mapping")
    configured.update({str(key): str(value) for key, value in repo_env.items()})
    return configured


def get_build_test_commands(repo_name: str, repo_path: str, syncbots_path: str):
    """Load the packaged native command contract without optional frameworks."""
    method_root = Path(__file__).resolve().parents[2] / "SyncBots"
    if str(method_root) not in sys.path:
        sys.path.insert(0, str(method_root))
    from repository_commands import get_build_test_commands as commands
    return commands(repo_name, repo_path)


def _fallback_build_commands(repo_name: str, repo_path: str):
    """Compatibility alias for archived harness clients."""
    return get_build_test_commands(repo_name, repo_path, "")


def run_build(repo_path: str, build_commands: list[str], env: dict, timeout: int = 7200):
    """依次执行构建命令，实时输出进度，返回 (成功, 错误信息)。"""
    log = _log("build")
    t0 = time.time()
    for i, cmd in enumerate(build_commands):
        cmd = cmd.replace("{repo_path}", repo_path)
        log(f"[{i+1}/{len(build_commands)}] {cmd[:120]}...")
        step_t0 = time.time()
        rc, stdout, stderr = run_cmd(
            cmd, repo_path, timeout=timeout, env=env,
            stream=True, stream_tag=f"build:{i+1}",
        )
        elapsed = time.time() - step_t0
        if rc != 0:
            log(f"[{i+1}/{len(build_commands)}] FAILED (rc={rc}, {elapsed:.0f}s)")
            full_output = (stdout or "") + "\n" + (stderr or "")
            return False, _extract_error(full_output)
        log(f"[{i+1}/{len(build_commands)}] OK ({elapsed:.0f}s)")
    log(f"All build steps passed ({time.time()-t0:.0f}s total)")
    return True, ""


def run_test(repo_path: str, test_commands: list[str], env: dict, timeout: int = 3600):
    """依次执行测试命令，实时输出进度，返回 (成功, 错误信息)。"""
    log = _log("test")
    t0 = time.time()
    for i, cmd in enumerate(test_commands):
        cmd = cmd.replace("{repo_path}", repo_path)
        log(f"[{i+1}/{len(test_commands)}] {cmd[:120]}...")
        step_t0 = time.time()
        rc, stdout, stderr = run_cmd(
            cmd, repo_path, timeout=timeout, env=env,
            stream=True, stream_tag=f"test:{i+1}",
        )
        elapsed = time.time() - step_t0
        if rc != 0:
            log(f"[{i+1}/{len(test_commands)}] FAILED (rc={rc}, {elapsed:.0f}s)")
            full_output = (stdout or "") + "\n" + (stderr or "")
            return False, _extract_error(full_output)
        log(f"[{i+1}/{len(test_commands)}] OK ({elapsed:.0f}s)")
    log(f"All tests passed ({time.time()-t0:.0f}s total)")
    return True, ""


# ── Step 2: Codex ────────────────────────────────────────────────────────

def _build_upgrade_prompt(
    repo_name: str,
    repo_path: str,
    llvm_dep_type: str,
    llvm_dep_path: str,
    llvm_before: str,
    llvm_after: str,
    test_category: str = "category1",
    build_commands: list[str] | None = None,
    test_commands: list[str] | None = None,
    repeated_failure_limit: int = 2,
    max_builds: int = 3,
    max_validations: int = 4,
    skill_name: str = DEFAULT_SKILL_NAME,
    knowledge_client_command: str = "",
    repair_policy: str = "",
    prompt_profile: str = "standard",
) -> str:
    """构建显式调用升级 Skill 的单轮提示词。"""
    return render_upgrade_prompt(
        repo_name=repo_name,
        repo_path=repo_path,
        llvm_dep_type=llvm_dep_type,
        llvm_dep_path=llvm_dep_path,
        llvm_before=llvm_before,
        llvm_after=llvm_after,
        test_category=test_category,
        build_commands=build_commands,
        test_commands=test_commands,
        repeated_failure_limit=repeated_failure_limit,
        max_builds=max_builds,
        max_validations=max_validations,
        skill_name=skill_name,
        knowledge_client_command=knowledge_client_command,
        repair_policy=repair_policy,
        prompt_profile=prompt_profile,
    )


_SINGLE_SAMPLE_SUFFIXES = (".mlir", ".ll", ".td", ".cpp", ".cc", ".c", ".test")


def _unwrap_shell_script(command: str) -> str:
    """Return the script passed to a shell wrapper, if command is one."""
    text = str(command or "").strip()
    for _ in range(2):
        try:
            words = shlex.split(text)
        except ValueError:
            return text
        if len(words) < 3 or os.path.basename(words[0]) not in {
            "bash", "sh", "zsh", "dash"
        } or words[1] not in {"-c", "-lc"}:
            return text
        text = words[2].strip()
    return text


def _shell_command_segments(command: str) -> list[str]:
    """Extract executable-looking segments from Codex's shell command event."""
    script = _unwrap_shell_script(command)
    # Codex commonly wraps commands with logging and status plumbing. These
    # separators are sufficient for shell snippets emitted by command_execution;
    # quoted paths are normalized later and do not affect full-command matching.
    segments = re.split(r"(?:&&|\|\||;|\n)", script)
    return [segment.strip() for segment in segments if segment.strip()]


def _canonical_validation_command(command: str) -> str:
    """Normalize one shell command segment for exact configured-command matching."""
    text = str(command or "").strip()
    text = re.sub(r"^(?:command|exec|env)\s+", "", text)
    # Drop leading VAR=value assignments used to configure a single command.
    text = re.sub(r"^(?:[A-Za-z_][A-Za-z0-9_]*=(?:'[^']*'|\"[^\"]*\"|\S+)\s+)+", "", text)
    # Drop output redirection and the usual `| tee logfile` wrapper.
    text = re.sub(r"\s+\d*>>?\s*(?:'[^']*'|\"[^\"]*\"|\S+)", "", text)
    text = re.sub(r"\s+\d*>&\d+", "", text)
    text = re.sub(r"\s*\|\s*tee\s+(?:'[^']*'|\"[^\"]*\"|\S+)(?:\s+.*)?$", "", text)
    text = re.sub(r"\s+&$", "", text)
    return re.sub(r"\s+", " ", text).strip()


def _matches_full_command(command: str, configured_commands: tuple[str, ...]) -> bool:
    """Match only the configured complete command, excluding target/diagnostic variants."""
    actual = {
        _canonical_validation_command(segment)
        for segment in _shell_command_segments(command)
    }
    for configured in configured_commands:
        expected = _canonical_validation_command(_unwrap_shell_script(configured))
        if expected in actual:
            return True
    return False


def _classify_codex_validation_command(
    command: str,
    full_build_commands: tuple[str, ...] = (),
    full_test_commands: tuple[str, ...] = (),
) -> tuple[str, bool]:
    """Classify only configured complete build/test commands for budget accounting."""
    text = str(command or "").strip()
    if not text:
        return "", False
    if full_test_commands and _matches_full_command(text, full_test_commands):
        return "test", False
    if full_build_commands and _matches_full_command(text, full_build_commands):
        return "build", False
    # These are intentionally unrestricted: target builds, single-file tests,
    # FileCheck, and all diagnostics remain available for repair investigation.
    for segment in _shell_command_segments(text):
        try:
            tokens = shlex.split(_canonical_validation_command(segment))
        except ValueError:
            continue
        if not tokens:
            continue
        executable = os.path.basename(tokens[0]).lower()
        if executable == "filecheck":
            return "test", True
        if executable in {"llvm-lit", "lit"}:
            paths = [
                token for token in tokens[1:]
                if token.lower().endswith(_SINGLE_SAMPLE_SUFFIXES)
            ]
            return "test", len(paths) == 1
    return "", False


def _budget_build_commands(commands: list[str]) -> tuple[str, ...]:
    """Select configured commands that represent complete builds, not setup steps."""
    selected = []
    for command in commands:
        lower = command.lower()
        if ("cmake --build" in lower or "build_tools/build_mlir.sh" in lower or
                re.search(r"\bninja(?:\s+-[cC]\s+\S+)?\s*$", lower) or
                re.search(r"\bmake(?:\s+-[cC]\s+\S+)?\s*$", lower)):
            selected.append(command)
    return tuple(selected)


def _validation_budget_decision(
    *,
    kind: str,
    validation_attempts: int,
    build_attempts: int,
    max_validations: int,
    max_builds: int,
) -> tuple[bool, str, int, int]:
    """Decide whether the next complete build/test command may start.

    Limits are checked on the next trigger, so attempts 1..N are allowed and
    the first command beyond a limit is the one that stops the Codex process.
    The build limit is independent from the shared build+test validation limit.
    """
    next_validation = int(validation_attempts) + 1
    next_build = int(build_attempts) + 1
    if kind == "build" and max_builds > 0 and next_build > max_builds:
        return False, "build_budget_exhausted", next_build, max_builds
    if max_validations > 0 and next_validation > max_validations:
        return False, "validation_budget_exhausted", next_validation, max_validations
    return True, "", next_validation, max_validations if max_validations > 0 else 0


def _install_validation_wrappers(
    output_dir: str,
    build_commands: tuple[str, ...],
    base_env: dict[str, str],
) -> tuple[dict[str, str], str]:
    """Install transparent shims for configured complete build tools.

    The shims only append a small ``validation_started`` metadata record and
    then ``exec`` the real executable, so Codex receives the original output and
    exit status without an intermediate log or pipe.
    """
    if not build_commands:
        return {}, ""
    wrapper_dir = os.path.join(output_dir, ".validation-wrapper")
    os.makedirs(wrapper_dir, exist_ok=True)
    events_path = os.path.join(output_dir, "validation_events.jsonl")
    commands_json = json.dumps(list(build_commands), ensure_ascii=False)
    original_path = base_env.get("PATH") or os.environ.get("PATH", "")
    wrapper_env: dict[str, str] = {}
    module_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "validation_wrapper.py")
    for name in ("ninja", "cmake", "make"):
        real = shutil.which(name, path=original_path)
        if not real:
            continue
        script_path = os.path.join(wrapper_dir, name)
        script = "#!/bin/sh\n" + (
            f"exec {shlex.quote(sys.executable)} {shlex.quote(module_path)} "
            f"--real {shlex.quote(real)} --events {shlex.quote(events_path)} "
            f"--commands {shlex.quote(commands_json)} --name {shlex.quote(name)} -- \"$@\"\n"
        )
        with open(script_path, "w", encoding="utf-8") as output:
            output.write(script)
        os.chmod(script_path, 0o755)
    wrapper_env["PATH"] = wrapper_dir + os.pathsep + original_path
    wrapper_env["VALIDATION_EVENTS_PATH"] = events_path
    return wrapper_env, events_path


def _count_validation_events(path: str, kind: str = "build") -> int:
    """Count persisted wrapper start events for one validation kind."""
    if not path or not os.path.isfile(path):
        return 0
    count = 0
    try:
        with open(path, encoding="utf-8") as records:
            for line in records:
                try:
                    event = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if event.get("event") == "validation_started" and event.get("kind") == kind:
                    count += 1
    except OSError:
        return 0
    return count

def _resolve_llvm_checkout(
    repo_path: str,
    llvm_dep_type: str,
    llvm_dep_path: str,
    fallback_path: str,
) -> str:
    candidates: list[str] = []
    if llvm_dep_type == "submodule" and llvm_dep_path:
        candidates.append(os.path.join(repo_path, llvm_dep_path))
    candidates.extend(
        [os.path.join(repo_path, "llvm-project"), os.path.join(repo_path, ".llvm-project")]
    )
    if fallback_path:
        candidates.append(fallback_path)
    for candidate in candidates:
        if os.path.exists(os.path.join(candidate, ".git")):
            return os.path.abspath(candidate)
    return ""


def _write_migration_context(
    knowledge_index_path: str,
    repo_path: str,
    llvm_dep_type: str,
    llvm_dep_path: str,
    llvm_project_path: str,
    llvm_before: str,
    llvm_after: str,
    output_dir: str,
    limit: int,
    source_fallback: bool = False,
) -> str:
    """检索当前仓库相关的 migration cards，并只导出紧凑上下文。"""
    if not os.path.isfile(knowledge_index_path):
        raise RuntimeError(f"Migration-card index not found: {knowledge_index_path}")
    llvm_checkout = _resolve_llvm_checkout(
        repo_path, llvm_dep_type, llvm_dep_path, llvm_project_path,
    )
    excluded_paths = (
        (llvm_dep_path,) if llvm_dep_type == "submodule" and llvm_dep_path else ()
    )
    # Keep the pre-edit context deliberately small.  Diagnostic follow-up calls
    # search the full read-only index, so a large initial dump only encourages
    # speculative cross-component edits and consumes model context.
    initial_limit = min(limit, 3)
    context = retrieve_context(
        Path(knowledge_index_path), Path(repo_path),
        Path(llvm_checkout) if llvm_checkout else None,
        llvm_before, llvm_after, initial_limit, excluded_paths,
        pool_limit=max(initial_limit * 4, 40),
    )
    context = compact_migration_context(context, max_examples_per_card=3)
    # Private server configuration, never included in the MCP response.
    context["_retrieval_backend"] = {
        "index_path": str(Path(knowledge_index_path).resolve()),
        "repo_path": str(Path(repo_path).resolve()),
        "llvm_repo": llvm_checkout,
        "llvm_before": llvm_before, "llvm_after": llvm_after,
        "excluded_paths": list(excluded_paths),
    }
    if source_fallback:
        context["_retrieval_backend"].update({
            "source_fallback": True,
            "validation_status_path": str(Path(output_dir) / "validation_status.json"),
        })
    path = write_context(
        context, Path(output_dir) / "llvm_migration_context.json",
    )
    return str(path)


def _java_build_or_test_command(command: str) -> bool:
    """Recognize direct Java build/test tools for edit-only Java sessions."""
    for segment in _shell_command_segments(command):
        try:
            tokens = shlex.split(_canonical_validation_command(segment))
        except ValueError:
            continue
        if tokens and os.path.basename(tokens[0]).lower() in {
            "mvn", "mvnw", "javac", "gradle", "gradlew", "ant", "java",
        }:
            return True
    return False


def call_ai_tool(
    tool: str,
    repo_path: str,
    prompt: str,
    timeout: int = 10800,
    env: dict[str, str] | None = None,
    migration_context_path: str = "",
    mcp_audit_path: str = "",
    repeated_failure_limit: int = 0,
    guardrail_audit_path: str = "",
    source_exclude_paths: tuple[str, ...] = (),
    max_builds: int = 3,
    max_validations: int = 4,
    full_build_commands: tuple[str, ...] = (),
    full_test_commands: tuple[str, ...] = (),
    connection: dict[str, str] | None = None,
    validation_status_path: str = "",
    disabled_skills: tuple[str, ...] = (),
    forbid_validation_commands: bool = False,
) -> tuple[int, str, str, dict[str, object]]:
    """调用 Codex，实时输出进度。"""
    log = _log(tool)

    if tool != "codex":
        raise ValueError(f"Only codex is supported, got: {tool}")
    cmd = build_codex_command(
        repo_path, prompt,
        migration_context_path=migration_context_path,
        mcp_audit_path=mcp_audit_path,
        connection=connection,
        disabled_skills=disabled_skills,
    )

    log(f"Invoking {tool} (timeout={timeout}s)")
    import threading

    process_env = os.environ.copy()
    process_env.update(env or {})

    stdout_parts: list[str] = []
    stderr_parts: list[str] = []
    stop_metadata: dict[str, object] = {}
    budget = {
        "max_builds": max_builds,
        "max_validations": max_validations,
        "validation_attempts": 0,
        "build_attempts": 0,
        "test_attempts": 0,
        "test_exemptions": 0,
    }
    budget_lock = threading.Lock()
    session_status = SessionStatus(validation_status_path)

    def _audit_budget(metadata: dict[str, object]) -> None:
        if not guardrail_audit_path:
            return
        try:
            audit = Path(guardrail_audit_path)
            audit.parent.mkdir(parents=True, exist_ok=True)
            with audit.open("a", encoding="utf-8") as output:
                output.write(json.dumps({"event": "validation_budget", **metadata}, ensure_ascii=False) + "\n")
        except OSError:
            pass
    guard = (
        RepeatedFailureGuard(
            repeated_failure_limit,
            guardrail_audit_path,
            source_snapshot=lambda: _get_source_snapshot(
                repo_path, source_exclude_paths,
            ),
        )
        if repeated_failure_limit else None
    )

    def _reader(stream, dest: list[str], prefix: str, observe_events: bool = False):
        def stop_for_budget(reason: str, kind: str, command: str, attempt: int, limit: int):
            with budget_lock:
                if stop_metadata:
                    return
                metadata = {
                    "reason": reason,
                    "validation_budget_stop_reason": reason,
                    "validation_budget_kind": kind,
                    "validation_budget_command": command[:2000],
                    "validation_budget_attempt": attempt,
                    "validation_budget_limit": limit,
                }
                stop_metadata.update(metadata)
            _audit_budget({
                "kind": kind, "command": command[:2000], "attempt": attempt,
                "limit": limit, "stop": True, "stop_reason": reason,
            })
            log(f"Stopping Codex: {reason} ({kind} attempt {attempt}/{limit})")
            _kill_process_tree(proc, log)

        try:
            for line in iter(stream.readline, ""):
                dest.append(line)
                print(f"  {prefix}| {line}", end="", flush=True)
                if not observe_events:
                    continue
                try:
                    event = json.loads(line)
                except json.JSONDecodeError:
                    event = None
                item = event.get("item") if isinstance(event, dict) else None
                if isinstance(item, dict) and item.get("type") == "command_execution":
                    command = str(item.get("command", ""))
                    kind, exempt = _classify_codex_validation_command(
                        command, full_build_commands, full_test_commands,
                    )
                    if forbid_validation_commands and not kind and _java_build_or_test_command(command):
                        kind, exempt = "build", False
                    if event.get("type") == "item.started" and kind:
                        if forbid_validation_commands:
                            stop_for_budget("host_owned_validation_only", kind, command, 1, 0)
                            continue
                        if exempt:
                            with budget_lock:
                                budget["test_exemptions"] = int(budget["test_exemptions"]) + 1
                            _audit_budget({
                                "kind": kind, "command": command[:2000],
                                "attempt": budget["test_exemptions"],
                                "limit": max_validations, "exempt": True, "stop": False,
                            })
                        else:
                            with budget_lock:
                                allowed, reason, attempt, limit = _validation_budget_decision(
                                    kind=kind,
                                    validation_attempts=budget["validation_attempts"],
                                    build_attempts=budget["build_attempts"],
                                    max_validations=max_validations,
                                    max_builds=max_builds,
                                )
                                validation_attempt = int(budget["validation_attempts"]) + 1
                                build_attempt = int(budget["build_attempts"]) + 1
                                if allowed:
                                    budget["validation_attempts"] = validation_attempt
                                    if kind == "build":
                                        budget["build_attempts"] = build_attempt
                                    else:
                                        budget["test_attempts"] = int(budget["test_attempts"]) + 1
                            if not allowed:
                                stop_for_budget(reason, kind, command, attempt, limit)
                            else:
                                _audit_budget({
                                    "kind": kind, "command": command[:2000],
                                    "attempt": attempt, "limit": limit,
                                    "validation_attempt": validation_attempt,
                                    "exempt": False, "stop": False,
                                })
                    try:
                        session_status.observe(event, kind, exempt, budget)
                    except OSError:
                        pass
                    if event.get("type") == "item.completed" and guard:
                        stop = guard.observe_json_line(line)
                        if stop:
                            with budget_lock:
                                if not stop_metadata:
                                    stop_metadata.update({
                                        "reason": stop.get(
                                            "stop_reason",
                                            "same_root_failure_consecutive_without_source_change",
                                        ),
                                        **stop,
                                    })
                            log(
                                "Stopping Codex after guardrail condition "
                                f"{stop['reason']} ({stop['fingerprint']})"
                            )
                            _kill_process_tree(proc, log)
            stream.close()
        except Exception:
            pass

    try:
        proc = subprocess.Popen(
            cmd, cwd=repo_path,
            stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            text=True,
            start_new_session=True,
            env=process_env,
        )
        t_out = threading.Thread(
            target=_reader, args=(proc.stdout, stdout_parts, tool, True), daemon=True,
        )
        t_err = threading.Thread(target=_reader, args=(proc.stderr, stderr_parts, "err"), daemon=True)
        t_out.start()
        t_err.start()

        proc.wait(timeout=timeout)
        t_out.join(timeout=10)
        t_err.join(timeout=10)

        stdout = "".join(stdout_parts)
        stderr = "".join(stderr_parts)
        stop_metadata.update({
            "max_builds": max_builds,
            "max_validations": max_validations,
            "validation_attempts": budget["validation_attempts"],
            "build_attempts": budget["build_attempts"],
            "test_attempts": budget["test_attempts"],
            "test_exemptions": budget["test_exemptions"],
        })
        log(f"Exit code: {proc.returncode}")
        return proc.returncode, stdout, stderr, stop_metadata
    except subprocess.TimeoutExpired:
        _kill_process_tree(proc, log)
        log(f"TIMEOUT after {timeout}s")
        return -1, "".join(stdout_parts), f"{tool} timed out after {timeout}s", {
            "reason": "wall_clock_timeout",
            "max_builds": max_builds,
            "max_validations": max_validations,
            "validation_attempts": budget["validation_attempts"],
            "build_attempts": budget["build_attempts"],
            "test_attempts": budget["test_attempts"],
            "test_exemptions": budget["test_exemptions"],
        }
    except KeyboardInterrupt:
        _kill_process_tree(proc, log)
        log("Interrupted by user (Ctrl+C)")
        raise
    except FileNotFoundError:
        log(f"ERROR: {tool} command not found")
        return -1, "", f"{tool} command not found in PATH", {}
    except Exception as e:
        return -1, "", str(e), {}


def _reset_mcp_audit(path: str) -> None:
    """Remove an earlier per-run audit so reruns cannot inherit MCP calls."""
    audit = Path(path)
    if audit.exists():
        audit.unlink()


def _count_mcp_calls(path: str) -> int:
    """Count successful calls recorded by the instance-scoped knowledge server."""
    audit = Path(path)
    if not audit.is_file():
        return 0
    calls = 0
    with audit.open(encoding="utf-8") as records:
        for line in records:
            try:
                event = json.loads(line)
            except json.JSONDecodeError:
                continue
            if (
                event.get("server") == MCP_SERVER_NAME
                and event.get("tool") == MCP_TOOL_NAME
            ):
                calls += 1
    return calls


def _is_empty_codex_session(stdout: str) -> bool:
    """Detect a provider session that accepted no prompt and produced no output."""
    for line in stdout.splitlines():
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        if event.get("type") != "turn.completed":
            continue
        usage = event.get("usage")
        if not isinstance(usage, dict):
            continue
        token_fields = (
            "input_tokens", "cached_input_tokens", "cache_write_input_tokens",
            "output_tokens", "reasoning_output_tokens",
        )
        if all(usage.get(field, 0) == 0 for field in token_fields):
            return True
    return False


def _get_changed_files(repo_path: str) -> list[str]:
    """获取工作区中相对于 HEAD 的所有已修改文件列表。"""
    rc, stdout, _ = run_cmd(
        "git diff --name-only HEAD", repo_path, timeout=30,
    )
    if rc != 0:
        return []
    return [f for f in stdout.strip().split("\n") if f.strip()]


def _get_source_snapshot(
    repo_path: str,
    excluded_paths: tuple[str, ...] = (),
) -> str:
    """Hash effective downstream edits for guardrail progress detection.

    The LLVM dependency is a submodule or a revision anchor and is therefore
    excluded from this progress signal.  Build output and the temporary Skill
    link are also excluded so they cannot masquerade as source progress.
    """
    excluded = {".agents", "build", "llvm-build", ".llvm-project"}
    excluded.update(path.strip("/") for path in excluded_paths if path)

    def include(path: str) -> bool:
        path = path.strip("./")
        if not path:
            return False
        return not any(
            path == excluded_path or path.startswith(excluded_path + "/")
            for excluded_path in excluded
        )

    rc, stdout, _ = run_cmd(
        "git diff --ignore-submodules=all --name-only HEAD",
        repo_path,
        timeout=30,
    )
    if rc != 0:
        return ""
    paths = sorted({path.strip() for path in stdout.splitlines() if include(path.strip())})
    digest = hashlib.sha256()
    for path in paths:
        diff_rc, diff, _ = run_cmd(
            f"git diff --ignore-submodules=all --binary HEAD -- {shlex.quote(path)}",
            repo_path,
            timeout=30,
        )
        if diff_rc == 0:
            digest.update(path.encode("utf-8"))
            digest.update(b"\0")
            digest.update(diff.encode("utf-8", errors="replace"))

    # Include newly-created source files, which are not present in git diff.
    rc, stdout, _ = run_cmd(
        "git ls-files --others --exclude-standard",
        repo_path,
        timeout=30,
    )
    if rc == 0:
        source_suffixes = {
            ".c", ".cc", ".cpp", ".cxx", ".h", ".hh", ".hpp", ".inc",
            ".td", ".py", ".mlir", ".cmake", ".txt",
        }
        for path in sorted({path.strip() for path in stdout.splitlines() if include(path.strip())}):
            if Path(path).suffix not in source_suffixes:
                continue
            file_path = Path(repo_path) / path
            try:
                content = file_path.read_bytes()
            except OSError:
                continue
            digest.update(path.encode("utf-8"))
            digest.update(b"\0")
            digest.update(content)
    return digest.hexdigest()


def _get_full_diff(repo_path: str) -> str:
    """获取工作区相对于 HEAD 的完整 unified diff（不含 submodule 内容）。"""
    rc, stdout, _ = run_cmd(
        "git diff HEAD --ignore-submodules=all", repo_path, timeout=120,
    )
    return stdout if rc == 0 else ""


def _get_diff_stat(repo_path: str) -> dict:
    """获取每个文件的 insertions/deletions 统计。

    Returns:
        {
            "total": {"insertions": N, "deletions": N, "files_changed": N},
            "files": {
                "path/to/file.cpp": {"insertions": N, "deletions": N},
                ...
            }
        }
    """
    rc, stdout, _ = run_cmd(
        "git diff HEAD --ignore-submodules=all --numstat", repo_path, timeout=60,
    )
    if rc != 0:
        return {"total": {"insertions": 0, "deletions": 0, "files_changed": 0}, "files": {}}

    files = {}
    total_ins, total_del = 0, 0
    for line in stdout.strip().split("\n"):
        line = line.strip()
        if not line:
            continue
        parts = line.split("\t")
        if len(parts) < 3:
            continue
        ins_str, del_str, fpath = parts[0], parts[1], parts[2]
        # binary files show '-' for insertions/deletions
        ins = int(ins_str) if ins_str != "-" else 0
        dels = int(del_str) if del_str != "-" else 0
        files[fpath] = {"insertions": ins, "deletions": dels}
        total_ins += ins
        total_del += dels

    return {
        "total": {"insertions": total_ins, "deletions": total_del, "files_changed": len(files)},
        "files": files,
    }


def _save_diff(output_dir: str, repo_path: str) -> dict:
    """保存完整 diff 到 output_dir/upgrade.diff，并返回 diff_stat。"""
    os.makedirs(output_dir, exist_ok=True)
    diff_text = _get_full_diff(repo_path)
    if diff_text:
        diff_path = os.path.join(output_dir, "upgrade.diff")
        with open(diff_path, "w", encoding="utf-8") as f:
            f.write(diff_text)
    return _get_diff_stat(repo_path)


def run_codex_once(
    tool: str,
    repo_name: str,
    repo_path: str,
    llvm_dep_type: str,
    llvm_dep_path: str,
    llvm_before: str,
    llvm_after: str,
    syncbots_path: str,
    output_dir: str,
    llvm_project_path: str = "",
    knowledge_base_path: str = "",
    migration_context_limit: int = 30,
    tool_timeout: int = 10800,
    build_timeout: int = 7200,
    test_timeout: int = 3600,
    repo_conf: dict | None = None,
    test_category: str = "category1",
    codex_skill_name: str = DEFAULT_SKILL_NAME,
    codex_skill_path: str = "",
    repeated_failure_limit: int = 2,
    max_builds: int = 3,
    max_validations: int = 4,
    connection: dict[str, str] | None = None,
    knowledge_transport: str = "mcp",
    prompt_profile: str = "standard",
) -> dict:
    """
    调用 Codex 一次，结束后执行一次独立的最终构建和测试。

    category2/syncbots 允许 Codex 在单次会话内部使用编译反馈；平台最终
    验证失败只记录结果，不再反馈给 Codex，也不会触发额外 Codex 调用。
    """
    validate_prompt_profile(test_category, prompt_profile)
    skill_enabled = prompt_profile == "standard"
    disabled_skills = ()
    if not skill_enabled:
        disabled_skills = disabled_upgrade_skill_paths(repo_path, codex_skill_path, codex_skill_name)
        codex_skill_name = ""
    if knowledge_transport not in {"mcp", "mcp-cli"}:
        raise ValueError("Unknown knowledge transport")
    log = _log("single-run")
    repair_policy = str((repo_conf or {}).get("repair_policy", ""))
    if repair_policy and repair_policy != "stablehlo-evidence-v2":
        raise ValueError("Unknown repair policy")
    evidence_v2 = (
        repair_policy == "stablehlo-evidence-v2"
        and test_category == "syncbots" and repo_name == "openxla/stablehlo"
    )
    build_cmds, test_cmds, env = get_build_test_commands(repo_name, repo_path, syncbots_path)
    if repo_conf and ("build_commands" in repo_conf or "test_commands" in repo_conf):
        if not repo_conf.get("build_commands") or not repo_conf.get("test_commands"):
            raise ValueError("Repository overrides must supply both build and test commands")
        build_cmds = list(repo_conf["build_commands"])
        test_cmds = list(repo_conf["test_commands"])
    env = configure_repo_environment(env, repo_conf)
    prompt_build_cmds = [
        command.replace("{repo_path}", repo_path) for command in build_cmds
    ]
    prompt_test_cmds = [
        command.replace("{repo_path}", repo_path) for command in test_cmds
    ]
    profile = get_category_profile(test_category)
    profile_fields = {
        "evaluation_protocol": EVALUATION_PROTOCOL,
        "prompt_profile": prompt_profile,
        "skill_enabled": skill_enabled,
        "disabled_skills": list(disabled_skills),
        "category_label": profile["label"],
        "knowledge_enabled": profile["knowledge_enabled"],
        "compile_driver_enabled": profile["compile_driver_enabled"],
        "knowledge_transport": (
            knowledge_transport if profile["knowledge_enabled"] else "none"
        ),
        "knowledge_mcp_server": (
            MCP_SERVER_CONFIG_NAME if profile["knowledge_enabled"] else ""
        ),
        "knowledge_mcp_tool": (
            MCP_TOOL_NAME if profile["knowledge_enabled"] else ""
        ),
        "repeated_failure_limit": (
            repeated_failure_limit if profile["compile_driver_enabled"] else 0
        ),
        "max_builds": max_builds if profile["compile_driver_enabled"] else 0,
        "max_validations": max_validations if profile["compile_driver_enabled"] else 0,
    }

    if not build_cmds or not test_cmds:
        missing = "build" if not build_cmds else "test"
        return {
            "upgrade_success": False, "build_ok": None, "test_ok": None,
            "codex_runs": 0, "test_runs": 0,
            "codex_skill": codex_skill_name,
            "error_message": f"No {missing} commands configured for {repo_name}",
            "changed_files": [],
            "final_build_runs": 0,
            "knowledge_mcp_calls": 0,
            "knowledge_delivery_ok": not profile["knowledge_enabled"],
            **profile_fields,
        }

    try:
        if skill_enabled:
            validate_upgrade_skill(codex_skill_path, codex_skill_name)
        migration_context_path = ""
        mcp_audit_path = ""
        guardrail_audit_path = ""
        if profile["knowledge_enabled"]:
            migration_context_path = _write_migration_context(
                knowledge_base_path, repo_path, llvm_dep_type, llvm_dep_path,
                llvm_project_path, llvm_before, llvm_after, output_dir,
                migration_context_limit,
                source_fallback=evidence_v2,
            )
            mcp_audit_path = os.path.join(output_dir, "knowledge_mcp_calls.jsonl")
            _reset_mcp_audit(mcp_audit_path)
        if profile["compile_driver_enabled"]:
            if repeated_failure_limit < 2:
                raise ValueError("repeated failure limit must be at least 2")
            guardrail_audit_path = os.path.join(
                output_dir, "codex_guardrail.jsonl",
            )
            _reset_mcp_audit(guardrail_audit_path)
        client_command = ""
        if profile["knowledge_enabled"] and knowledge_transport == "mcp-cli":
            client_command = shlex.join([
                sys.executable, str(_PLATFORM_ROOT / "codex_kb_runner/mcp_client.py"),
                "--context", migration_context_path, "--audit", mcp_audit_path,
            ])
        prompt = _build_upgrade_prompt(
            repo_name, repo_path, llvm_dep_type, llvm_dep_path,
            llvm_before, llvm_after,
            test_category=test_category,
            build_commands=prompt_build_cmds if profile["compile_driver_enabled"] else [],
            test_commands=prompt_test_cmds if profile["compile_driver_enabled"] else [],
            repeated_failure_limit=repeated_failure_limit,
            max_builds=max_builds,
            max_validations=max_validations,
            skill_name=codex_skill_name,
            knowledge_client_command=client_command,
            repair_policy=repair_policy if evidence_v2 else "",
            prompt_profile=prompt_profile,
        )
        _save_codex_prompt(output_dir, prompt)
    except (RuntimeError, ValueError) as error:
        return {
            "upgrade_success": False, "build_ok": None, "test_ok": None,
            "codex_runs": 0, "test_runs": 0,
            "codex_skill": codex_skill_name,
            "error_message": str(error), "changed_files": [],
            "final_build_runs": 0,
            "knowledge_mcp_calls": 0,
            "knowledge_delivery_ok": not profile["knowledge_enabled"],
            **profile_fields,
        }

    log("Invoking Codex once with the repository-scoped upgrade Skill" if skill_enabled
        else "Invoking Codex once with minimal-no-skill-v1")
    try:
        budget_build_commands = (
            _budget_build_commands(prompt_build_cmds)
            if profile["compile_driver_enabled"] else ()
        )
        wrapper_env, validation_events_path = _install_validation_wrappers(
            output_dir, budget_build_commands, env,
        )
        skill_scope = expose_skill_to_repository(
            codex_skill_path, repo_path, codex_skill_name,
        ) if skill_enabled else nullcontext()
        with skill_scope:
            ai_rc, ai_out, ai_err, stop_metadata = call_ai_tool(
                tool, repo_path, prompt, timeout=tool_timeout,
                env={**env, **wrapper_env},
                migration_context_path=migration_context_path if knowledge_transport == "mcp" else "",
                mcp_audit_path=mcp_audit_path if knowledge_transport == "mcp" else "",
                repeated_failure_limit=(
                    repeated_failure_limit
                    if profile["compile_driver_enabled"] else 0
                ),
                guardrail_audit_path=guardrail_audit_path,
                source_exclude_paths=(llvm_dep_path,) if llvm_dep_path else (),
                max_builds=max_builds if profile["compile_driver_enabled"] else 0,
                max_validations=max_validations if profile["compile_driver_enabled"] else 0,
                full_build_commands=budget_build_commands,
                full_test_commands=(
                    tuple(prompt_test_cmds)
                    if profile["compile_driver_enabled"] else ()
                ),
                connection=connection,
                disabled_skills=disabled_skills,
                validation_status_path=(
                    os.path.join(output_dir, "validation_status.json")
                    if evidence_v2 or prompt_profile == "minimal-no-skill-v1" else ""
                ),
            )
        stop_metadata["validation_events_path"] = validation_events_path
        stop_metadata["wrapper_build_attempts"] = _count_validation_events(
            validation_events_path, "build",
        )
    except (OSError, RuntimeError, ValueError) as error:
        return {
            "upgrade_success": False, "build_ok": None, "test_ok": None,
            "codex_runs": 0, "test_runs": 0,
            "codex_skill": codex_skill_name,
            "error_message": f"Cannot expose Codex upgrade Skill: {error}",
            "changed_files": [],
            "final_build_runs": 0,
            "knowledge_mcp_calls": 0,
            "knowledge_delivery_ok": not profile["knowledge_enabled"],
            "codex_stop_reason": "",
            "validation_events_path": "",
            **profile_fields,
        }
    _save_codex_log(output_dir, ai_out, ai_err)

    if _is_empty_codex_session(ai_out):
        log("Codex provider returned an empty session; skipping final validation")
        return {
            "upgrade_success": False, "build_ok": None, "test_ok": None,
            "codex_runs": 0, "test_runs": 0,
            "error_message": "Codex provider returned an empty session (zero token usage)",
            "changed_files": [], "codex_skill": codex_skill_name,
            "final_build_runs": 0, "knowledge_mcp_calls": 0,
            "knowledge_delivery_ok": not profile["knowledge_enabled"],
            "codex_stop_reason": "empty_provider_session",
            "validation_budget": stop_metadata,
            **profile_fields,
        }

    knowledge_mcp_calls = (
        _count_mcp_calls(mcp_audit_path) if profile["knowledge_enabled"] else 0
    )
    knowledge_delivery_ok = (
        knowledge_mcp_calls > 0 if profile["knowledge_enabled"] else True
    )
    if profile["knowledge_enabled"] and not knowledge_delivery_ok:
        log("Knowledge MCP tool was not called; final validation will still run")

    changed_files = _get_changed_files(repo_path)
    log(f"Changed files ({len(changed_files)}): {changed_files[:20]}")
    if ai_rc != 0:
        log(f"Codex returned non-zero ({ai_rc}); validating the resulting checkout once")

    log("Running the single post-upgrade build")
    build_ok, build_error = run_build(repo_path, build_cmds, env, timeout=build_timeout)
    if not build_ok:
        log("Build FAILED; recording result without feedback or retry")
        errors = [build_error]
        if not knowledge_delivery_ok:
            errors.append("Required LLVM migration knowledge MCP tool was not called")
        return {
            "upgrade_success": False,
            "build_ok": False,
            "test_ok": None,
            "codex_runs": 1,
            "test_runs": 0,
            "error_message": "; ".join(error for error in errors if error),
            "changed_files": changed_files,
            "codex_skill": codex_skill_name,
            "final_build_runs": 1,
            "knowledge_mcp_calls": knowledge_mcp_calls,
            "knowledge_delivery_ok": knowledge_delivery_ok,
            "codex_stop_reason": stop_metadata.get("reason", ""),
            "validation_budget": stop_metadata,
            "repeated_failure_fingerprint": stop_metadata.get("fingerprint", ""),
            "repeated_failure_occurrences": stop_metadata.get("occurrence", 0),
            "repeated_failure_consecutive_occurrences": stop_metadata.get(
                "consecutive_occurrence", 0,
            ),
            "repeated_failure_source_changed": stop_metadata.get(
                "source_changed", False,
            ),
            "repeated_failure_serial_reproduction": stop_metadata.get(
                "serial_reproduction", False,
            ),
            **profile_fields,
        }

    log("Running the single post-upgrade test")
    test_ok, test_error = run_test(repo_path, test_cmds, env, timeout=test_timeout)
    if not test_ok:
        log("Tests FAILED; recording result without feedback or retry")

    delivery_error = (
        "Required LLVM migration knowledge MCP tool was not called"
        if not knowledge_delivery_ok else ""
    )
    errors = [error for error in (test_error if not test_ok else "", delivery_error) if error]
    return {
        "upgrade_success": test_ok and knowledge_delivery_ok,
        "build_ok": True,
        "test_ok": test_ok,
        "codex_runs": 1,
        "test_runs": 1,
        "error_message": "; ".join(errors),
        "changed_files": changed_files,
        "codex_skill": codex_skill_name,
        "final_build_runs": 1,
        "knowledge_mcp_calls": knowledge_mcp_calls,
        "knowledge_delivery_ok": knowledge_delivery_ok,
        "codex_stop_reason": stop_metadata.get("reason", ""),
        "validation_budget": stop_metadata,
        "repeated_failure_fingerprint": stop_metadata.get("fingerprint", ""),
        "repeated_failure_occurrences": stop_metadata.get("occurrence", 0),
        "repeated_failure_consecutive_occurrences": stop_metadata.get(
            "consecutive_occurrence", 0,
        ),
        "repeated_failure_source_changed": stop_metadata.get(
            "source_changed", False,
        ),
        "repeated_failure_serial_reproduction": stop_metadata.get(
            "serial_reproduction", False,
        ),
        **profile_fields,
    }


def _save_codex_prompt(output_dir: str, prompt: str):
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "codex_prompt.md"), "w", encoding="utf-8") as output:
        output.write(prompt)


def _save_codex_log(output_dir: str, stdout: str, stderr: str):
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "codex_stdout.log"), "w") as f:
        f.write(stdout or "")
    with open(os.path.join(output_dir, "codex_stderr.log"), "w") as f:
        f.write(stderr or "")


# ── Main ─────────────────────────────────────────────────────────────────────

def main():
    ap = argparse.ArgumentParser(
        description="Run one three-way LLVM upgrade test with one Codex session.",
    )
    ap.add_argument("--data-dir", default="./data/qualified-dataset",
                    help="Directory containing dataset files")
    ap.add_argument("--results-dir", default="./results",
                    help="Where to write results.jsonl and per-instance output")
    ap.add_argument("--config", default=None,
                    help="repos.yaml path (default: config/repos.yaml)")
    ap.add_argument("--instance-id", required=True,
                    help="Instance ID, e.g. llvm__torch-mlir-1b221cd8cc3f")
    ap.add_argument("--tool", choices=TOOL_CHOICES, default="codex",
                    help="Only supported executor: codex")
    ap.add_argument("--test-category", choices=TEST_CATEGORIES, default="category1", help="Test category")
    ap.add_argument("--prompt-profile", choices=PROMPT_PROFILES, default="standard",
                    help="Opt-in prompt ablation; minimal-no-skill-v1 requires category2")
    ap.add_argument("--tool-timeout", type=int, default=5400,
                    help="Single Codex invocation timeout in seconds (default 5400)")
    ap.add_argument("--max-builds", type=int, default=None,
                    help="Maximum complete Codex build attempts (default 3)")
    ap.add_argument("--max-validations", type=int, default=None,
                    help="Maximum complete build/test validations in the Codex session (default 4)")
    ap.add_argument("--build-timeout", type=int, default=7200,
                    help="Build timeout in seconds (default 7200)")
    ap.add_argument("--test-timeout", type=int, default=3600,
                    help="Test timeout in seconds (default 3600)")
    args = ap.parse_args()
    validate_result_profile(args.results_dir, args.test_category, args.prompt_profile)

    if not yaml:
        print("ERROR: PyYAML is required — pip install pyyaml", file=sys.stderr)
        sys.exit(1)

    script_dir = os.path.dirname(os.path.abspath(__file__))
    root_dir = os.path.dirname(script_dir)
    config_path = args.config or os.path.join(root_dir, "config", "repos.yaml")
    config = load_config(config_path)
    repos_config = config.get("repos", {})
    syncbots_path = config.get("syncbots_path", "")
    llvm_project_path = config.get("llvm_project_path", "")
    knowledge_base_path = config.get(
        "breaking_change_knowledge_base_path",
        os.path.abspath(
            os.path.join(
                os.path.dirname(__file__), "..", "knowledge",
                "llvm-migration-cards.sqlite",
            )
        ),
    )
    migration_context_limit = int(config.get("migration_context_limit", 30))
    codex_config = config.get("codex", {}) or {}
    codex_skill_name = str(
        codex_config.get("upgrade_skill_name", DEFAULT_SKILL_NAME)
    )
    codex_skill_path = os.path.abspath(os.path.expanduser(str(
        codex_config.get(
            "upgrade_skill_path",
            "~/.codex/skills/upgrade-llvm-dependencies/SKILL.md",
        )
    )))
    repeated_failure_limit = int(
        codex_config.get("repeated_failure_limit", 2)
    )
    configured_max_builds = int(codex_config.get("max_builds", 3))
    configured_max_validations = int(codex_config.get("max_validations", 4))

    data_dir = os.path.abspath(args.data_dir)
    results_dir = os.path.abspath(args.results_dir)

    instance = find_instance(data_dir, args.instance_id)
    if not instance:
        print(f"Instance not found: {args.instance_id} in {data_dir}", file=sys.stderr)
        sys.exit(2)

    repo_name = instance.get("repo", "")
    commit_hash = instance.get("commit_hash", "")
    parent_commit = instance.get("parent_commit", "")
    llvm_before = instance.get("llvm_hash_before", "")
    llvm_after = instance.get("llvm_hash_after", "")
    instance_id = instance.get("instance_id") or make_instance_id(repo_name, commit_hash)

    missing = [k for k, v in {
        "repo": repo_name, "commit_hash": commit_hash,
        "parent_commit": parent_commit,
        "llvm_hash_before": llvm_before, "llvm_hash_after": llvm_after,
    }.items() if not v]
    if missing:
        print(f"Instance {instance_id} missing fields: {missing}", file=sys.stderr)
        sys.exit(3)

    repo_conf = dict(repos_config.get(repo_name, {}))
    repo_conf.setdefault("conda_executable", config.get("conda_executable", "conda"))
    local_path = repo_conf.get("local_path")
    if not local_path or not os.path.isdir(local_path):
        print(f"Repo directory not found: {local_path} (check repos.yaml)", file=sys.stderr)
        sys.exit(4)

    anchor = KNOWN_LLVM_ANCHORS.get(repo_name, {})
    llvm_dep_type = repo_conf.get("llvm_dep_type") or anchor.get("llvm_dep_type", "")
    llvm_dep_path = repo_conf.get("llvm_dep_path") or anchor.get("llvm_dep_path", "")
    clean_commands = repo_conf.get("clean_commands", [])

    os.makedirs(results_dir, exist_ok=True)
    instance_output_dir = os.path.join(
        results_dir, EVALUATION_PROTOCOL, args.test_category, instance_id,
    )
    start_time = datetime.now(_CST)

    print(f"{'='*60}")
    print(f"Tool: {args.tool} | Instance: {instance_id}")
    print(f"Repo: {repo_name} | LLVM: {llvm_before[:12]} → {llvm_after[:12]}")
    print(f"{'='*60}")

    # ── Step 1: Prepare ──────────────────────────────────────────────────────
    try:
        prepare_repo(
            local_path, parent_commit, llvm_after,
            llvm_dep_type, llvm_dep_path, clean_commands,
        )
    except Exception as e:
        _write_result(
            results_dir, instance_id, repo_name, commit_hash,
            parent_commit, llvm_before, llvm_after, args.tool,
            start_time, upgrade_data={
                "upgrade_success": False, "build_ok": None, "test_ok": None,
                "codex_runs": 0, "test_runs": 0,
                "test_category": args.test_category,
                "prompt_profile": args.prompt_profile,
                "skill_enabled": args.prompt_profile == "standard",
                "error_message": f"Preparation failed: {e}",
            },
        )
        sys.exit(5)

    # ── Step 2: One Codex run + one post-upgrade build/test ─────────────────
    if args.tool != "codex":
        raise RuntimeError("Only codex executor is supported")
    upgrade_data = run_codex_once(
        tool=args.tool,
        repo_name=repo_name,
        repo_path=local_path,
        llvm_dep_type=llvm_dep_type,
        llvm_dep_path=llvm_dep_path,
        llvm_before=llvm_before,
        llvm_after=llvm_after,
        syncbots_path=syncbots_path,
        output_dir=instance_output_dir,
        llvm_project_path=llvm_project_path,
        knowledge_base_path=knowledge_base_path,
        migration_context_limit=migration_context_limit,
        tool_timeout=args.tool_timeout,
        build_timeout=args.build_timeout,
        test_timeout=args.test_timeout,
        repo_conf=repo_conf,
        test_category=args.test_category,
        prompt_profile=args.prompt_profile,
        codex_skill_name=codex_skill_name,
        codex_skill_path=codex_skill_path,
        repeated_failure_limit=repeated_failure_limit,
        max_builds=(args.max_builds if args.max_builds is not None else configured_max_builds),
        max_validations=(args.max_validations if args.max_validations is not None else configured_max_validations),
        connection=codex_config.get("connection"),
    )
    upgrade_data["diff_stat"] = _save_diff(instance_output_dir, local_path)
    upgrade_data["test_category"] = args.test_category
    upgrade_data["artifact_dir"] = instance_output_dir

    end_time = datetime.now(_CST)

    # ── Step 3: Write result ─────────────────────────────────────────────────
    result = _write_result(
        results_dir, instance_id, repo_name, commit_hash,
        parent_commit, llvm_before, llvm_after, args.tool,
        start_time, end_time=end_time, upgrade_data=upgrade_data,
    )
    sys.exit(0 if result["status"] == "pass" else 1)


def _write_result(
    results_dir, instance_id, repo, commit_hash,
    parent_commit, llvm_before, llvm_after, tool,
    start_time, end_time=None, upgrade_data=None,
):
    if end_time is None:
        end_time = datetime.now(_CST)
    if upgrade_data is None:
        upgrade_data = {}
    test_category = upgrade_data.get("test_category", "category1")
    try:
        category_profile = get_category_profile(test_category)
    except ValueError:
        category_profile = {
            "label": "", "knowledge_enabled": None,
            "compile_driver_enabled": None,
        }

    result = {
        "instance_id": instance_id,
        "repo": repo,
        "commit_hash": commit_hash,
        "parent_commit": parent_commit,
        "llvm_hash_before": llvm_before,
        "llvm_hash_after": llvm_after,
        "tool": tool,
        "test_category": test_category,
        "prompt_profile": upgrade_data.get("prompt_profile", "standard"),
        "skill_enabled": upgrade_data.get("skill_enabled", True),
        "disabled_skills": upgrade_data.get("disabled_skills", []),
        "evaluation_protocol": upgrade_data.get(
            "evaluation_protocol", EVALUATION_PROTOCOL,
        ),
        "category_label": upgrade_data.get(
            "category_label", category_profile["label"],
        ),
        "knowledge_enabled": upgrade_data.get(
            "knowledge_enabled", category_profile["knowledge_enabled"],
        ),
        "compile_driver_enabled": upgrade_data.get(
            "compile_driver_enabled", category_profile["compile_driver_enabled"],
        ),
        "knowledge_transport": upgrade_data.get(
            "knowledge_transport",
            "mcp" if category_profile["knowledge_enabled"] else "none",
        ),
        "knowledge_mcp_server": upgrade_data.get(
            "knowledge_mcp_server",
            MCP_SERVER_CONFIG_NAME if category_profile["knowledge_enabled"] else "",
        ),
        "knowledge_mcp_tool": upgrade_data.get(
            "knowledge_mcp_tool",
            MCP_TOOL_NAME if category_profile["knowledge_enabled"] else "",
        ),
        "knowledge_mcp_calls": upgrade_data.get("knowledge_mcp_calls", 0),
        "knowledge_delivery_ok": upgrade_data.get("knowledge_delivery_ok"),
        "codex_stop_reason": upgrade_data.get("codex_stop_reason", ""),
        "validation_budget": upgrade_data.get("validation_budget", {}),
        "validation_events_path": upgrade_data.get(
            "validation_budget", {}
        ).get("validation_events_path", "")
        if isinstance(upgrade_data.get("validation_budget", {}), dict) else "",
        "max_builds": upgrade_data.get("max_builds", 0),
        "build_attempts": upgrade_data.get("validation_budget", {}).get("build_attempts", 0) if isinstance(upgrade_data.get("validation_budget", {}), dict) else 0,
        "max_validations": upgrade_data.get("max_validations", 0),
        "validation_attempts": upgrade_data.get("validation_budget", {}).get("validation_attempts", 0) if isinstance(upgrade_data.get("validation_budget", {}), dict) else 0,
        "test_attempts": upgrade_data.get("validation_budget", {}).get("test_attempts", 0) if isinstance(upgrade_data.get("validation_budget", {}), dict) else 0,
        "test_exemptions": upgrade_data.get("validation_budget", {}).get("test_exemptions", 0) if isinstance(upgrade_data.get("validation_budget", {}), dict) else 0,
        "repeated_failure_limit": upgrade_data.get("repeated_failure_limit", 0),
        "repeated_failure_fingerprint": upgrade_data.get(
            "repeated_failure_fingerprint", "",
        ),
        "repeated_failure_occurrences": upgrade_data.get(
            "repeated_failure_occurrences", 0,
        ),
        "repeated_failure_consecutive_occurrences": upgrade_data.get(
            "repeated_failure_consecutive_occurrences", 0,
        ),
        "repeated_failure_source_changed": upgrade_data.get(
            "repeated_failure_source_changed", False,
        ),
        "repeated_failure_serial_reproduction": upgrade_data.get(
            "repeated_failure_serial_reproduction", False,
        ),
        "status": "pass" if upgrade_data.get("upgrade_success") else "fail",
        "codex_runs": upgrade_data.get("codex_runs", 0),
        "codex_skill": upgrade_data.get("codex_skill", ""),
        "test_runs": upgrade_data.get("test_runs", 0),
        "final_build_runs": upgrade_data.get("final_build_runs", 0),
        "final_test_runs": upgrade_data.get("test_runs", 0),
        "build_ok": upgrade_data.get("build_ok"),
        "test_ok": upgrade_data.get("test_ok"),
        "changed_files": upgrade_data.get("changed_files", []),
        "artifact_dir": upgrade_data.get("artifact_dir", ""),
        "diff_stat": upgrade_data.get("diff_stat", {}),
        "error_message": upgrade_data.get("error_message", ""),
        "start_time": start_time.isoformat(),
        "end_time": end_time.isoformat(),
        "duration_sec": round((end_time - start_time).total_seconds(), 2),
    }

    os.makedirs(results_dir, exist_ok=True)
    with open(os.path.join(results_dir, "results.jsonl"), "a") as f:
        f.write(json.dumps(result, ensure_ascii=False) + "\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return result


if __name__ == "__main__":
    main()
