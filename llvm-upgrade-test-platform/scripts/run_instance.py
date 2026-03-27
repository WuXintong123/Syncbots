#!/usr/bin/env python3
"""
对单条 instance 执行完整的 LLVM 升级评测流程，支持三种升级工具：

  --tool claudecode   使用 Claude Code (claude CLI) 进行代码升级
  --tool codex        使用 Codex CLI (codex exec) 进行代码升级
  --tool custom       使用 llvm-upgrader upgrade-single（默认）

流程:
  1. 清理仓库 → checkout parent_commit → git submodule update --init --progress
     → 将 LLVM 版本切换为 llvm_hash_after
  2. 调用升级工具进行代码升级（最多 max_attempts 次）
     - claudecode/codex: 调用 AI 工具 → 构建 → 测试 → 失败则带错误重试
     - custom: 调用 llvm-upgrader upgrade-single（内部自含 coder→builder→retry）
  3. 解析结果，写入 results.jsonl

用法:
  python run_instance.py --data-dir ./data --results-dir ./results \\
      --instance-id llvm__torch-mlir-1b221cd8cc3f --tool codex
"""

import argparse
import json
import os
import re
import subprocess
import sys
import time
from datetime import datetime, timezone, timedelta

_CST = timezone(timedelta(hours=8))

try:
    import yaml
except ImportError:
    yaml = None

KNOWN_LLVM_ANCHORS = {
    "llvm/circt": {"llvm_dep_type": "submodule", "llvm_dep_path": "llvm"},
    "iree-org/iree": {"llvm_dep_type": "submodule", "llvm_dep_path": "third_party/llvm-project"},
    "triton-lang/triton": {"llvm_dep_type": "hash_file", "llvm_dep_path": "cmake/llvm-hash.txt"},
    "openxla/stablehlo": {"llvm_dep_type": "hash_file", "llvm_dep_path": "build_tools/llvm_version.txt"},
    "llvm/torch-mlir": {"llvm_dep_type": "submodule", "llvm_dep_path": "externals/llvm-project"},
}

TOOL_CHOICES = ("claudecode", "codex", "custom", "custom_claude")


# ── Helpers ──────────────────────────────────────────────────────────────────

def load_config(config_path: str) -> dict:
    if not os.path.isfile(config_path):
        return {"repos": {}, "syncbots_path": ""}
    with open(config_path) as f:
        return yaml.safe_load(f) or {"repos": {}, "syncbots_path": ""}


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

    log("Running git submodule update --init --progress")
    rc, _, err = run_cmd(
        "git submodule update --init --progress", repo_dir, timeout=600,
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

def get_build_test_commands(repo_name: str, repo_path: str, syncbots_path: str):
    """获取构建和测试命令，优先从 llvm_upgrader.config 导入。"""
    try:
        if syncbots_path:
            sys.path.insert(0, syncbots_path)
        from llvm_upgrader.config import (
            _default_build_commands,
            _default_clean_commands,
            _default_env,
            _default_test_commands,
        )
        build_cmds = _default_build_commands(repo_name, repo_path)
        test_cmds = _default_test_commands(repo_name)
        env_vars = _default_env(repo_name)
        return build_cmds, test_cmds, env_vars
    except ImportError:
        _log("config")("WARNING: cannot import llvm_upgrader.config, using fallback commands")
        return _fallback_build_commands(repo_name, repo_path)


def _fallback_build_commands(repo_name: str, repo_path: str):
    """当 llvm_upgrader 不可用时的最小构建/测试命令。"""
    build_map = {
        "openxla/stablehlo": [
            f'hash="$(cat ./build_tools/llvm_version.txt)" && '
            f'cd llvm-project && git fetch origin "$hash" && git checkout "$hash"',
            f"MLIR_ENABLE_BINDINGS_PYTHON=OFF "
            f"build_tools/build_mlir.sh {repo_path}/llvm-project/ {repo_path}/llvm-build",
            f"cmake -GNinja -B build -DCMAKE_BUILD_TYPE=Release "
            f"-DLLVM_ENABLE_ASSERTIONS=ON -DSTABLEHLO_ENABLE_BINDINGS_PYTHON=OFF "
            f"-DMLIR_DIR={repo_path}/llvm-build/lib/cmake/mlir",
            "cmake --build build",
        ],
        "llvm/torch-mlir": [
            "sed -i '/TorchMLIRPythonModules/d' test/CMakeLists.txt",
            "sed -i 's/set(STABLEHLO_ENABLE_BINDINGS_PYTHON ON)/set(STABLEHLO_ENABLE_BINDINGS_PYTHON OFF)/' CMakeLists.txt",
            f"cmake -G Ninja -B build -S externals/llvm-project/llvm "
            f"-DCMAKE_BUILD_TYPE=Release -DLLVM_ENABLE_PROJECTS=mlir "
            f"-DLLVM_EXTERNAL_PROJECTS='torch-mlir' "
            f"-DLLVM_EXTERNAL_TORCH_MLIR_SOURCE_DIR={repo_path} "
            f"-DLLVM_ENABLE_ASSERTIONS=ON -DLLVM_TARGETS_TO_BUILD=host "
            f"-DMLIR_ENABLE_BINDINGS_PYTHON=OFF "
            f"-DTORCH_MLIR_ENABLE_PYTORCH_EXTENSIONS=OFF",
            "cmake --build build",
        ],
        "triton-lang/triton": [
            "source .venv/bin/activate && make dev-install-llvm",
            "source .venv/bin/activate && make dev-install",
        ],
        "llvm/circt": [
            f"cmake -G Ninja llvm/llvm -B build "
            f"-DCMAKE_BUILD_TYPE=RelWithDebInfo -DLLVM_ENABLE_ASSERTIONS=ON "
            f"-DLLVM_TARGETS_TO_BUILD=host -DLLVM_ENABLE_PROJECTS=mlir "
            f"-DLLVM_EXTERNAL_PROJECTS=circt "
            f"-DLLVM_EXTERNAL_CIRCT_SOURCE_DIR={repo_path} -DLLVM_ENABLE_LLD=ON",
            "ninja -C build",
        ],
        "iree-org/iree": [
            "cmake -G Ninja -B build -S . "
            "-DCMAKE_BUILD_TYPE=RelWithDebInfo -DIREE_ENABLE_ASSERTIONS=ON "
            "-DIREE_ENABLE_SPLIT_DWARF=ON -DIREE_ENABLE_THIN_ARCHIVES=ON "
            "-DCMAKE_C_COMPILER=clang -DCMAKE_CXX_COMPILER=clang++ -DIREE_ENABLE_LLD=ON",
            "cmake --build build",
        ],
    }
    test_map = {
        "openxla/stablehlo": [
            "{repo_path}/llvm-build/bin/llvm-lit -sv {repo_path}/build/stablehlo/tests"
        ],
        "llvm/torch-mlir": [
            "build/bin/llvm-lit -sv build/tools/torch-mlir/test --filter-out 'python/'"
        ],
        "triton-lang/triton": ["make test-lit test-cpp"],
        "llvm/circt": ["build/bin/llvm-lit -sv build/test"],
        "iree-org/iree": ["./build_tools/cmake/ctest_all.sh build"],
    }
    env_map = {
        "triton-lang/triton": {"TRITON_BUILD_WITH_CCACHE": "true", "PYTHONUNBUFFERED": "1"},
    }
    return (
        build_map.get(repo_name, []),
        test_map.get(repo_name, []),
        env_map.get(repo_name, {}),
    )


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


# ── Step 2a: AI tool (claudecode / codex) ────────────────────────────────

def _build_upgrade_prompt(
    repo_name: str,
    repo_path: str,
    llvm_dep_type: str,
    llvm_dep_path: str,
    llvm_before: str,
    llvm_after: str,
    error_log: str,
    attempt: int,
    llvm_project_path: str = "",
) -> str:
    """构建给 AI 工具的升级任务提示词。"""
    llvm_ref_block = ""
    if llvm_project_path:
        llvm_ref_block = (
            f"\n## LLVM/MLIR Source Reference\n"
            f"A full clone of llvm-project is available at: {llvm_project_path}\n"
            f"You can inspect the API changes between the two versions by running:\n"
            f"  cd {llvm_project_path} && git diff {llvm_before[:12]} {llvm_after[:12]} -- mlir/include/ llvm/include/\n"
            f"This lets you see exactly which headers, classes, methods, or function "
            f"signatures were renamed, removed, or changed.\n"
            f"You can also use `git log --oneline {llvm_before[:12]}..{llvm_after[:12]} -- <path>` "
            f"to find relevant commits.\n"
        )

    no_build_rule = (
        "\n## IMPORTANT CONSTRAINTS\n"
        "- Do NOT run any build commands (cmake, ninja, make, build scripts, etc.). "
        "I will handle building and testing after you finish editing.\n"
        "- Do NOT run any test commands.\n"
        "- Do NOT modify the LLVM hash file or submodule pointer — it is already correct.\n"
        "- ONLY modify downstream source code files (.cpp, .h, .td, .py, CMakeLists.txt, etc.) "
        "to adapt to the new LLVM/MLIR API.\n"
    )

    if attempt == 0:
        return (
            f"You are upgrading the LLVM dependency in the {repo_name} repository.\n\n"
            f"Repository path: {repo_path}\n"
            f"LLVM dependency: {llvm_dep_type} at {llvm_dep_path}\n"
            f"LLVM version changed: {llvm_before[:12]} → {llvm_after[:12]}\n"
            f"{llvm_ref_block}\n"
            f"The LLVM version anchor ({llvm_dep_path}) has already been updated to the "
            f"new hash. Your job is to fix any downstream code that breaks due to "
            f"LLVM/MLIR API changes between these two versions.\n\n"
            f"## Recommended workflow\n"
            f"1. Use `git diff {llvm_before[:12]} {llvm_after[:12]} -- mlir/include/ llvm/include/` "
            f"in {llvm_project_path or 'the llvm-project repo'} to identify changed APIs.\n"
            f"2. Search {repo_path} for usages of the changed APIs.\n"
            f"3. Update the downstream code to match the new API signatures.\n"
            f"{no_build_rule}"
        )
    return (
        f"The previous upgrade attempt (attempt {attempt}) for {repo_name} failed.\n\n"
        f"Repository path: {repo_path}\n"
        f"LLVM: {llvm_before[:12]} → {llvm_after[:12]}\n"
        f"{llvm_ref_block}\n"
        f"## Build/Test Error\n```\n{error_log[:8000]}\n```\n\n"
        f"Fix the errors above. Focus on the FIRST error — later errors may be cascading.\n"
        f"You can check the LLVM API diff to understand how the API changed.\n"
        f"{no_build_rule}"
    )


def _build_enhanced_prompt(
    repo_name: str,
    repo_path: str,
    llvm_dep_type: str,
    llvm_dep_path: str,
    llvm_before: str,
    llvm_after: str,
    error_log: str,
    attempt: int,
    llvm_project_path: str = "",
    llm_config_path: str = "",
) -> str:
    """Build an enhanced prompt using Analyzer + prescan + knowledge base.

    Falls back to _build_upgrade_prompt if the preprocessing pipeline fails.
    """
    log = _log("custom_claude")

    # ── Run Analyzer + prescan via llvm_upgrader ──
    try:
        import sys
        syncbots_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        # Try to find SyncBots path from llm_config_path
        if llm_config_path:
            candidate = os.path.dirname(os.path.abspath(llm_config_path))
            if os.path.isdir(os.path.join(candidate, "llvm_upgrader")):
                syncbots_path = candidate
        # Also check common locations
        for candidate in [
            os.path.expanduser("~/SyncBots"),
            os.path.join(os.path.dirname(repo_path), "..", "SyncBots"),
        ]:
            if os.path.isdir(os.path.join(candidate, "llvm_upgrader")):
                syncbots_path = candidate
                break

        if syncbots_path not in sys.path:
            sys.path.insert(0, syncbots_path)

        from llvm_upgrader.agents.analyzer import _parse_changelog_entries
        from llvm_upgrader.agents.coder import _prescan_affected_files
        from llvm_upgrader.knowledge.kb_manager import build_coder_context, detect_categories

        # 1. Get LLVM diff for analysis
        llvm_repo = llvm_project_path
        diff_text = ""
        if llvm_repo and os.path.isdir(llvm_repo):
            import subprocess
            result = subprocess.run(
                ["git", "diff", f"{llvm_before[:12]}..{llvm_after[:12]}", "--",
                 "mlir/include/", "llvm/include/"],
                capture_output=True, text=True, timeout=60,
                cwd=llvm_repo, encoding="utf-8", errors="replace",
            )
            diff_text = result.stdout[:15000] if result.returncode == 0 else ""

        # 2. Run Analyzer LLM to get changelog
        changelog_entries = []
        raw_analysis = ""
        if diff_text and llm_config_path:
            from llvm_upgrader.llm_factory import load_config, create_llm_for_role
            config = load_config(llm_config_path)
            llm = create_llm_for_role("analyzer", config)

            from llvm_upgrader.prompts.analyzer import ANALYZER_SYSTEM_PROMPT
            from langchain_core.messages import HumanMessage, SystemMessage
            human_content = (
                f"Analyze the following LLVM diff from {llvm_before[:12]} to {llvm_after[:12]}.\n"
                f"Focus on API changes that affect downstream project {repo_name}.\n\n"
                f"```diff\n{diff_text[:12000]}\n```"
            )
            try:
                response = llm.invoke([
                    SystemMessage(content=ANALYZER_SYSTEM_PROMPT),
                    HumanMessage(content=human_content),
                ])
                raw_analysis = response.content
                if isinstance(raw_analysis, list):
                    raw_analysis = "\n".join(
                        b.get("text", "") if isinstance(b, dict) else str(b)
                        for b in raw_analysis
                    )
                changelog_entries = _parse_changelog_entries(raw_analysis)
                log(f"Analyzer: {len(changelog_entries)} entries parsed")
            except Exception as e:
                log(f"Analyzer LLM failed: {e}, continuing without analysis")

        # 3. Run prescan
        prescan_report = ""
        if changelog_entries:
            changelog_dict = {
                "entries": [
                    {"old_api": e.old_api, "new_api": e.new_api,
                     "summary": e.summary, "category": e.category,
                     "affected_patterns": e.affected_patterns}
                    for e in changelog_entries
                ]
            }
            prescan_report, _ = _prescan_affected_files(repo_path, changelog_dict)
            log(f"Prescan: {len(prescan_report)} chars")

        # 4. Knowledge base context
        kb_context = ""
        try:
            if diff_text:
                detected_cats = detect_categories(diff_text)
                if detected_cats:
                    kb_context = build_coder_context(
                        repo_name, detected_categories=detected_cats
                    ) or ""
                    log(f"Knowledge base: {len(kb_context)} chars")
        except Exception:
            pass

    except Exception as e:
        log(f"Enhanced prompt pipeline failed: {e}, falling back to basic prompt")
        return _build_upgrade_prompt(
            repo_name, repo_path, llvm_dep_type, llvm_dep_path,
            llvm_before, llvm_after, error_log, attempt, llvm_project_path,
        )

    # ── Build the enhanced prompt ──
    no_build_rule = (
        "\n## IMPORTANT CONSTRAINTS\n"
        "- Do NOT run any build commands (cmake, ninja, make, build scripts, etc.). "
        "I will handle building and testing after you finish editing.\n"
        "- Do NOT run any test commands.\n"
        "- Do NOT modify the LLVM hash file or submodule pointer — it is already correct.\n"
        "- ONLY modify downstream source code files (.cpp, .h, .td, .py, CMakeLists.txt, etc.) "
        "to adapt to the new LLVM/MLIR API.\n"
    )

    llvm_ref_block = ""
    if llvm_project_path:
        llvm_ref_block = (
            f"\n## LLVM/MLIR Source Reference\n"
            f"A full clone of llvm-project is available at: {llvm_project_path}\n"
            f"Use `git diff {llvm_before[:12]} {llvm_after[:12]} -- <path>` to inspect changes.\n"
        )

    parts = [
        f"You are upgrading the LLVM dependency in the {repo_name} repository.\n",
        f"Repository path: {repo_path}",
        f"LLVM dependency: {llvm_dep_type} at {llvm_dep_path}",
        f"LLVM version changed: {llvm_before[:12]} → {llvm_after[:12]}",
        llvm_ref_block,
    ]

    if attempt == 0:
        if prescan_report:
            parts.append(
                "\n## Pre-analyzed API Changes (CONFIRMED by grep)\n"
                "The following old APIs were found in this repository. "
                "Fix ONLY these — all other changelog entries had 0 hits.\n"
            )
            parts.append(prescan_report)
        elif raw_analysis:
            parts.append("\n## Changelog Analysis\n")
            parts.append(raw_analysis[:4000])
        else:
            parts.append(
                f"\n## Recommended workflow\n"
                f"1. Use `git diff {llvm_before[:12]} {llvm_after[:12]} -- mlir/include/ llvm/include/` "
                f"in {llvm_project_path or 'the llvm-project repo'} to identify changed APIs.\n"
                f"2. Search {repo_path} for usages of the changed APIs.\n"
                f"3. Update the downstream code to match the new API signatures.\n"
            )

        if kb_context:
            parts.append("\n## Known Fix Patterns (from knowledge base)\n")
            parts.append(kb_context[:3000])

        parts.append(no_build_rule)
    else:
        # Fix iteration: provide error + prescan context
        if prescan_report:
            parts.append("\n## Verified API Changes\n")
            parts.append(prescan_report[:2000])
        parts.append(f"\n## Build/Test Error (attempt {attempt})\n```\n{error_log[:8000]}\n```\n")
        parts.append(
            "Fix the errors above. For FileCheck test failures, "
            "run the test's RUN command to get the actual output, "
            "then update the CHECK lines to match.\n"
        )
        if kb_context:
            parts.append("\n## Known Fix Patterns\n")
            parts.append(kb_context[:2000])
        parts.append(no_build_rule)

    return "\n".join(parts)


def call_ai_tool(
    tool: str,
    repo_path: str,
    prompt: str,
    timeout: int = 1800,
) -> tuple[int, str, str]:
    """调用 AI 工具（claudecode 或 codex），实时输出进度。"""
    log = _log(tool)

    if tool == "claudecode":
        cmd = [
            "claude", "-p", prompt,
            "--allowedTools", "Bash,Edit,Write,Read",
            "--dangerously-skip-permissions",
        ]
    elif tool == "codex":
        cmd = [
            "codex", "exec",
            "--dangerously-bypass-approvals-and-sandbox",
            "-C", repo_path,
            prompt,
        ]
    else:
        raise ValueError(f"Unknown AI tool: {tool}")

    log(f"Invoking {tool} (timeout={timeout}s)")
    import threading

    stdout_parts: list[str] = []
    stderr_parts: list[str] = []

    def _reader(stream, dest: list[str], prefix: str):
        try:
            for line in iter(stream.readline, ""):
                dest.append(line)
                print(f"  {prefix}| {line}", end="", flush=True)
            stream.close()
        except Exception:
            pass

    try:
        proc = subprocess.Popen(
            cmd, cwd=repo_path,
            stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            text=True,
            start_new_session=True,
        )
        t_out = threading.Thread(target=_reader, args=(proc.stdout, stdout_parts, tool), daemon=True)
        t_err = threading.Thread(target=_reader, args=(proc.stderr, stderr_parts, "err"), daemon=True)
        t_out.start()
        t_err.start()

        proc.wait(timeout=timeout)
        t_out.join(timeout=10)
        t_err.join(timeout=10)

        stdout = "".join(stdout_parts)
        stderr = "".join(stderr_parts)
        log(f"Exit code: {proc.returncode}")
        return proc.returncode, stdout, stderr
    except subprocess.TimeoutExpired:
        _kill_process_tree(proc, log)
        log(f"TIMEOUT after {timeout}s")
        return -1, "".join(stdout_parts), f"{tool} timed out after {timeout}s"
    except KeyboardInterrupt:
        _kill_process_tree(proc, log)
        log("Interrupted by user (Ctrl+C)")
        raise
    except FileNotFoundError:
        log(f"ERROR: {tool} command not found")
        return -1, "", f"{tool} command not found in PATH"
    except Exception as e:
        return -1, "", str(e)


def _get_changed_files(repo_path: str) -> list[str]:
    """获取工作区中相对于 HEAD 的所有已修改文件列表。"""
    rc, stdout, _ = run_cmd(
        "git diff --name-only HEAD", repo_path, timeout=30,
    )
    if rc != 0:
        return []
    return [f for f in stdout.strip().split("\n") if f.strip()]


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


def run_ai_tool_with_retry(
    tool: str,
    repo_name: str,
    repo_path: str,
    llvm_dep_type: str,
    llvm_dep_path: str,
    llvm_before: str,
    llvm_after: str,
    max_attempts: int,
    syncbots_path: str,
    output_dir: str,
    llvm_project_path: str = "",
    tool_timeout: int = 1800,
    build_timeout: int = 7200,
    test_timeout: int = 3600,
) -> dict:
    """
    AI 工具升级 + 构建 + 测试 + 失败重试循环。

    Returns dict with: upgrade_success, build_ok, test_ok, upgrade_attempts,
                        error_message, changed_files
    """
    log = _log("loop")
    build_cmds, test_cmds, env = get_build_test_commands(repo_name, repo_path, syncbots_path)

    if not build_cmds:
        return {
            "upgrade_success": False, "build_ok": None, "test_ok": None,
            "upgrade_attempts": 0,
            "error_message": f"No build commands configured for {repo_name}",
            "changed_files": [],
        }

    error_log = ""
    build_ok = False
    test_ok = False
    build_done = False
    changed_files: list[str] = []
    ever_built = False  # Track if build ever succeeded before the last attempt

    effective_max = max_attempts
    for attempt in range(max_attempts + 1):  # +1 to allow bonus iteration
        if attempt >= effective_max:
            break

        log(f"━━━ Attempt {attempt+1}/{effective_max} ━━━")

        prompt = _build_upgrade_prompt(
            repo_name, repo_path, llvm_dep_type, llvm_dep_path,
            llvm_before, llvm_after, error_log, attempt,
            llvm_project_path=llvm_project_path,
        )
        ai_rc, ai_out, ai_err = call_ai_tool(tool, repo_path, prompt, timeout=tool_timeout)

        _save_attempt_log(output_dir, attempt, ai_out, ai_err)

        changed_files = _get_changed_files(repo_path)
        log(f"Changed files ({len(changed_files)}): {changed_files[:20]}")

        if ai_rc != 0 and ai_rc != -1:
            log(f"AI tool returned non-zero ({ai_rc}), proceeding to build anyway")

        log("Running build")
        build_ok, build_error = run_build(repo_path, build_cmds, env, timeout=build_timeout)
        if not build_ok:
            log(f"Build FAILED (attempt {attempt+1})")
            error_log = build_error
            build_done = False
            continue
        build_done = True

        log("Running tests")
        test_ok, test_error = run_test(repo_path, test_cmds, env, timeout=test_timeout)
        if test_ok:
            log(f"All tests PASSED (attempt {attempt+1})")
            return {
                "upgrade_success": True,
                "build_ok": True,
                "test_ok": True,
                "upgrade_attempts": attempt + 1,
                "error_message": "",
                "changed_files": changed_files,
            }

        log(f"Tests FAILED (attempt {attempt+1})")
        error_log = test_error

        # Bonus: first build success at last normal attempt → grant 1 extra
        if attempt == max_attempts - 1 and not ever_built:
            effective_max = max_attempts + 1
            log(f"First build OK at last attempt but tests failed — granting bonus attempt")

        ever_built = True

    return {
        "upgrade_success": False,
        "build_ok": build_done,
        "test_ok": False,
        "upgrade_attempts": effective_max,
        "error_message": error_log,
        "changed_files": changed_files,
    }


def _save_attempt_log(output_dir: str, attempt: int, stdout: str, stderr: str):
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, f"attempt_{attempt}_stdout.log"), "w") as f:
        f.write(stdout or "")
    with open(os.path.join(output_dir, f"attempt_{attempt}_stderr.log"), "w") as f:
        f.write(stderr or "")


# ── Step 2b: Custom tool (llvm-upgrader) ────────────────────────────────────

def call_upgrade_tool(
    repo_name: str,
    repo_path: str,
    parent_commit: str,
    llvm_before: str,
    llvm_after: str,
    max_attempts: int,
    output_dir: str,
    syncbots_path: str,
    llm_config: str | None = None,
    model: str | None = None,
    timeout: int = 14400,
) -> tuple[int, str, str]:
    """调用 llvm-upgrader upgrade-single，实时输出进度。"""
    import threading

    cmd = [
        sys.executable, "-u", "-m", "llvm_upgrader",
        "upgrade-single",
        "--repo", repo_name,
        "--repo-path", repo_path,
        "--base-ref", parent_commit,
        "--base-llvm", llvm_before,
        "--target-llvm", llvm_after,
        "--max-iterations", str(max_attempts),
        "--output-dir", output_dir,
    ]
    if llm_config:
        cmd.extend(["--llm-config", llm_config])
    if model:
        cmd.extend(["--model", model])

    env = os.environ.copy()
    if syncbots_path:
        env["PYTHONPATH"] = syncbots_path + ":" + env.get("PYTHONPATH", "")

    log = _log("custom")
    log(f"Running: {' '.join(cmd)}")

    stdout_parts: list[str] = []
    stderr_parts: list[str] = []

    def _reader(stream, dest: list[str], prefix: str):
        try:
            for line in iter(stream.readline, ""):
                dest.append(line)
                print(f"  {prefix}| {line}", end="", flush=True)
            stream.close()
        except Exception:
            pass

    try:
        proc = subprocess.Popen(
            cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            text=True, env=env,
            start_new_session=True,
        )
        t_out = threading.Thread(target=_reader, args=(proc.stdout, stdout_parts, "custom"), daemon=True)
        t_err = threading.Thread(target=_reader, args=(proc.stderr, stderr_parts, "err"), daemon=True)
        t_out.start()
        t_err.start()

        proc.wait(timeout=timeout)
        t_out.join(timeout=10)
        t_err.join(timeout=10)

        stdout = "".join(stdout_parts)
        stderr = "".join(stderr_parts)
        log(f"Exit code: {proc.returncode}")
        return proc.returncode, stdout, stderr
    except subprocess.TimeoutExpired:
        _kill_process_tree(proc, log)
        log(f"TIMEOUT after {timeout}s")
        return -1, "".join(stdout_parts), f"Upgrade tool timed out after {timeout}s"
    except KeyboardInterrupt:
        _kill_process_tree(proc, log)
        log("Interrupted by user (Ctrl+C)")
        raise
    except Exception as e:
        return -1, "", str(e)


def parse_custom_output(
    output_dir: str, returncode: int, stdout: str, stderr: str,
) -> dict:
    """解析 llvm-upgrader 的输出。"""
    result: dict = {
        "upgrade_success": returncode == 0,
        "build_ok": None,
        "test_ok": None,
        "upgrade_attempts": 1,
        "error_message": "",
    }

    jsonl_path = os.path.join(output_dir, "upgrade_results.jsonl")
    if os.path.isfile(jsonl_path):
        with open(jsonl_path) as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    data = json.loads(line)
                    result["build_ok"] = data.get("build_ok")
                    result["test_ok"] = data.get("test_ok")
                    if data.get("status") == "pass":
                        result["upgrade_success"] = True
                    break
                except json.JSONDecodeError:
                    pass

    all_output = stdout + "\n" + stderr
    iterations = re.findall(r"\(iteration (\d+)\)", all_output)
    if iterations:
        result["upgrade_attempts"] = max(int(i) for i in iterations) + 1

    if not result["upgrade_success"]:
        for text in (stderr, stdout):
            if "Error Summary" in text:
                idx = text.rfind("Error Summary")
                result["error_message"] = text[idx:idx + 2000].strip()
                break
        if not result["error_message"]:
            tail = all_output.strip()
            if tail:
                result["error_message"] = tail[-2000:]

    return result


def save_upgrade_log(output_dir: str, stdout: str, stderr: str):
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "upgrade_stdout.log"), "w") as f:
        f.write(stdout)
    with open(os.path.join(output_dir, "upgrade_stderr.log"), "w") as f:
        f.write(stderr)


# ── Main ─────────────────────────────────────────────────────────────────────

def main():
    ap = argparse.ArgumentParser(
        description="Run one LLVM upgrade test: prepare → upgrade → build → test (max N attempts).",
    )
    ap.add_argument("--data-dir", default="./data",
                    help="Directory containing dataset files")
    ap.add_argument("--results-dir", default="./results",
                    help="Where to write results.jsonl and per-instance output")
    ap.add_argument("--config", default=None,
                    help="repos.yaml path (default: config/repos.yaml)")
    ap.add_argument("--instance-id", required=True,
                    help="Instance ID, e.g. llvm__torch-mlir-1b221cd8cc3f")
    ap.add_argument("--tool", choices=TOOL_CHOICES, default="custom",
                    help="Upgrade tool: claudecode, codex, or custom (default)")
    ap.add_argument("--max-attempts", type=int, default=3,
                    help="Max upgrade attempts (default 3)")
    ap.add_argument("--timeout", type=int, default=14400,
                    help="Total timeout for upgrade tool in seconds (default 14400)")
    ap.add_argument("--tool-timeout", type=int, default=600,
                    help="Per-attempt AI tool timeout in seconds (default 300)")
    ap.add_argument("--build-timeout", type=int, default=7200,
                    help="Build timeout in seconds (default 7200)")
    ap.add_argument("--test-timeout", type=int, default=3600,
                    help="Test timeout in seconds (default 3600)")
    ap.add_argument("--llm-config", default=None,
                    help="Path to llm_config.yaml (custom tool only)")
    ap.add_argument("--model", default=None,
                    help="Override LLM model (custom tool only)")
    args = ap.parse_args()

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

    repo_conf = repos_config.get(repo_name, {})
    local_path = repo_conf.get("local_path")
    if not local_path or not os.path.isdir(local_path):
        print(f"Repo directory not found: {local_path} (check repos.yaml)", file=sys.stderr)
        sys.exit(4)

    anchor = KNOWN_LLVM_ANCHORS.get(repo_name, {})
    llvm_dep_type = repo_conf.get("llvm_dep_type") or anchor.get("llvm_dep_type", "")
    llvm_dep_path = repo_conf.get("llvm_dep_path") or anchor.get("llvm_dep_path", "")
    clean_commands = repo_conf.get("clean_commands", [])

    os.makedirs(results_dir, exist_ok=True)
    instance_output_dir = os.path.join(results_dir, instance_id)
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
                "upgrade_attempts": 0, "error_message": f"Preparation failed: {e}",
            },
        )
        sys.exit(5)

    # ── Step 2: Upgrade + Build + Test ───────────────────────────────────────
    if args.tool == "custom":
        returncode, stdout, stderr = call_upgrade_tool(
            repo_name, local_path,
            parent_commit, llvm_before, llvm_after,
            max_attempts=args.max_attempts,
            output_dir=instance_output_dir,
            syncbots_path=syncbots_path,
            llm_config=args.llm_config,
            model=args.model,
            timeout=args.timeout,
        )
        save_upgrade_log(instance_output_dir, stdout, stderr)
        upgrade_data = parse_custom_output(instance_output_dir, returncode, stdout, stderr)
        upgrade_data["changed_files"] = _get_changed_files(local_path)
        upgrade_data["diff_stat"] = _save_diff(instance_output_dir, local_path)
    else:
        upgrade_data = run_ai_tool_with_retry(
            tool=args.tool,
            repo_name=repo_name,
            repo_path=local_path,
            llvm_dep_type=llvm_dep_type,
            llvm_dep_path=llvm_dep_path,
            llvm_before=llvm_before,
            llvm_after=llvm_after,
            max_attempts=args.max_attempts,
            syncbots_path=syncbots_path,
            output_dir=instance_output_dir,
            llvm_project_path=llvm_project_path,
            tool_timeout=args.tool_timeout,
            build_timeout=args.build_timeout,
            test_timeout=args.test_timeout,
        )
        upgrade_data["diff_stat"] = _save_diff(instance_output_dir, local_path)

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

    result = {
        "instance_id": instance_id,
        "repo": repo,
        "commit_hash": commit_hash,
        "parent_commit": parent_commit,
        "llvm_hash_before": llvm_before,
        "llvm_hash_after": llvm_after,
        "tool": tool,
        "status": "pass" if upgrade_data.get("upgrade_success") else "fail",
        "upgrade_attempts": upgrade_data.get("upgrade_attempts", 0),
        "build_ok": upgrade_data.get("build_ok"),
        "test_ok": upgrade_data.get("test_ok"),
        "changed_files": upgrade_data.get("changed_files", []),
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
