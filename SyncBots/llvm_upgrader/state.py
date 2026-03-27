"""LangGraph state definitions for the LLVM upgrade pipeline."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Annotated, Any, Optional

from langgraph.graph.message import add_messages
from typing_extensions import TypedDict


class UpgradeType(str, Enum):
    MAJOR = "major"
    MINOR = "minor"
    PATCH = "patch"
    SYNC = "sync"
    UNKNOWN = "unknown"


class RepoStatus(str, Enum):
    PENDING = "pending"
    UPGRADING = "upgrading"
    BUILD_OK = "build_ok"
    TEST_OK = "test_ok"
    PASS = "pass"
    BUILD_FAIL = "build_fail"
    TEST_FAIL = "test_fail"
    UPGRADE_FAIL = "upgrade_fail"
    SKIPPED = "skipped"


@dataclass
class RepoInfo:
    """Information about one downstream repository."""

    repo_name: str
    local_path: str
    llvm_dep_type: str  # "submodule" | "hash_file"
    llvm_dep_path: str
    base_ref: str = ""  # starting commit/branch/tag of the downstream repo
    base_llvm: str = ""  # LLVM commit hash corresponding to base_ref
    current_llvm_hash: str = ""
    current_llvm_version: str = ""
    target_llvm_hash: str = ""
    upgrade_type: str = "unknown"
    status: str = "pending"
    clean_commands: list[str] = field(default_factory=list)
    build_commands: list[str] = field(default_factory=list)
    test_commands: list[str] = field(default_factory=list)
    build_dir: str = "build"
    env: dict[str, str] = field(default_factory=dict)
    timeout_build: int = 3600
    timeout_test: int = 1800

    def to_dict(self) -> dict[str, Any]:
        return {
            "repo_name": self.repo_name,
            "local_path": self.local_path,
            "llvm_dep_type": self.llvm_dep_type,
            "llvm_dep_path": self.llvm_dep_path,
            "base_ref": self.base_ref,
            "base_llvm": self.base_llvm,
            "current_llvm_hash": self.current_llvm_hash,
            "current_llvm_version": self.current_llvm_version,
            "target_llvm_hash": self.target_llvm_hash,
            "upgrade_type": self.upgrade_type,
            "status": self.status,
            "clean_commands": self.clean_commands,
            "build_commands": self.build_commands,
            "test_commands": self.test_commands,
            "build_dir": self.build_dir,
            "env": self.env,
            "timeout_build": self.timeout_build,
            "timeout_test": self.timeout_test,
        }

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> RepoInfo:
        return cls(**{k: v for k, v in d.items() if k in cls.__dataclass_fields__})


@dataclass
class ChangelogEntry:
    """A single breaking change or notable API change."""

    category: str  # "breaking", "deprecation", "new_feature", "build_system"
    component: str  # "mlir", "clang", "cmake", "tablegen", etc.
    summary: str
    old_api: str = ""
    new_api: str = ""
    affected_patterns: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "category": self.category,
            "component": self.component,
            "summary": self.summary,
            "old_api": self.old_api,
            "new_api": self.new_api,
            "affected_patterns": self.affected_patterns,
        }


@dataclass
class ChangelogInfo:
    """Aggregated changelog analysis between two LLVM versions."""

    from_hash: str = ""
    to_hash: str = ""
    from_version: str = ""
    to_version: str = ""
    entries: list[ChangelogEntry] = field(default_factory=list)
    raw_summary: str = ""

    def to_dict(self) -> dict[str, Any]:
        return {
            "from_hash": self.from_hash,
            "to_hash": self.to_hash,
            "from_version": self.from_version,
            "to_version": self.to_version,
            "entries": [e.to_dict() for e in self.entries],
            "raw_summary": self.raw_summary,
        }


@dataclass
class BuildResult:
    """Result from a build or test execution."""

    success: bool
    phase: str  # "build" | "test"
    return_code: int = 0
    error_summary: str = ""
    full_log: str = ""
    duration_sec: float = 0.0

    def to_dict(self) -> dict[str, Any]:
        return {
            "success": self.success,
            "phase": self.phase,
            "return_code": self.return_code,
            "error_summary": self.error_summary,
            "duration_sec": self.duration_sec,
        }


@dataclass
class RepoReport:
    """Final report for one repository upgrade attempt."""

    repo_name: str
    status: str
    iterations_used: int = 0
    code_changes_summary: str = ""
    modified_files: list[str] = field(default_factory=list)
    build_result: Optional[BuildResult] = None
    test_result: Optional[BuildResult] = None
    pr_description: str = ""
    error_message: str = ""

    def to_dict(self) -> dict[str, Any]:
        return {
            "repo_name": self.repo_name,
            "status": self.status,
            "iterations_used": self.iterations_used,
            "code_changes_summary": self.code_changes_summary,
            "modified_files": self.modified_files,
            "build_result": self.build_result.to_dict() if self.build_result else None,
            "test_result": self.test_result.to_dict() if self.test_result else None,
            "pr_description": self.pr_description,
            "error_message": self.error_message,
        }


class UpgradeState(TypedDict):
    """Central state flowing through the LangGraph pipeline."""

    repos: list[dict]
    target_llvm_hash: str
    target_llvm_version: str
    changelog: dict
    knowledge_context: dict  # KB data: {"analyzer": str, "coder": {repo_name: str}}
    current_repo_idx: int
    code_changes: dict[str, str]
    build_results: dict[str, dict]
    test_results: dict[str, dict]
    error_log: str
    error_type: str  # classify_error() result: compile_error|linker_error|test_failure|tablegen_error|cmake_error|unknown
    iteration: int
    max_iterations: int
    repo_reports: dict[str, dict]
    fix_history: list[dict]  # [{iteration, diff, error_log, error_type}] per fix attempt
    coder_messages: list[dict]  # Serialized LLM messages from Coder, preserved across iterations
    messages: Annotated[list, add_messages]
