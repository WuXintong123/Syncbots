"""LLM factory: loads per-agent configuration from YAML and creates LLM instances.

Configuration file format (llm_config.yaml):

    default:
      provider: anthropic          # anthropic | openai | openai_compatible
      model: claude-sonnet-4-6 
      base_url : https://api.ai.cs.ac.cn
      api_key: sk-1ECpyrwo1umxIl4isyzouUBGsDue0BM4E6NkVCixeXPvvRmz

    analyzer:                      # overrides default for AnalyzerAgent
      provider: anthropic
      model: claude-sonnet-4-20250514 
      base_url : https://api.ai.cs.ac.cn
      api_key: sk-1ECpyrwo1umxIl4isyzouUBGsDue0BM4E6NkVCixeXPvvRmz

    coder:                         # overrides default for CoderAgent
      provider: anthropic
      model: claude-opus-4-6 
      base_url : https://api.ai.cs.ac.cn
      api_key: sk-1ECpyrwo1umxIl4isyzouUBGsDue0BM4E6NkVCixeXPvvRmz  

    reporter:
      provider: openai_compatible
      model: claude-sonnet-4-20250514
      base_url : https://api.ai.cs.ac.cn
      api_key: sk-1ECpyrwo1umxIl4isyzouUBGsDue0BM4E6NkVCixeXPvvRmz

    github_token: ""
"""

from __future__ import annotations

import logging
import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Optional

import yaml
from langchain_core.language_models import BaseChatModel

logger = logging.getLogger(__name__)

AGENT_ROLES = ("analyzer", "coder", "reporter")

DEFAULT_CONFIG_PATHS = [
    "llm_config.yaml",
    "llm_config.yml",
    os.path.expanduser("~/.config/llvm-upgrader/llm_config.yaml"),
]


@dataclass
class AgentLLMConfig:
    """Configuration for one agent's LLM."""

    provider: str = "anthropic"
    model: str = "claude-sonnet-4-20250514"
    api_key: str = ""
    base_url: str = ""
    temperature: float = 0.0
    max_tokens: int = 8192
    backend: str = "llm"  # "llm" (tool-calling) or "claudecode" (claude CLI)

    def to_dict(self) -> dict[str, Any]:
        return {
            "provider": self.provider,
            "model": self.model,
            "base_url": self.base_url,
            "temperature": self.temperature,
            "max_tokens": self.max_tokens,
        }


@dataclass
class LLMConfigSet:
    """Full configuration for all agents."""

    default: AgentLLMConfig = field(default_factory=AgentLLMConfig)
    analyzer: Optional[AgentLLMConfig] = None
    coder: Optional[AgentLLMConfig] = None
    reporter: Optional[AgentLLMConfig] = None
    github_token: str = ""

    def get(self, role: str) -> AgentLLMConfig:
        """Get config for a role, falling back to default."""
        specific = getattr(self, role, None)
        return specific if specific is not None else self.default


def load_llm_config(config_path: Optional[str] = None) -> LLMConfigSet:
    """Load LLM configuration from a YAML file.

    Search order:
      1. Explicit config_path argument
      2. LLM_CONFIG_PATH environment variable
      3. Default paths (./llm_config.yaml, ~/.config/llvm-upgrader/llm_config.yaml)

    If no file is found, returns a default configuration (Anthropic via env key).
    """
    path = _resolve_config_path(config_path)
    if path is None:
        logger.info("No LLM config file found, using defaults (env ANTHROPIC_API_KEY)")
        return LLMConfigSet()

    logger.info(f"Loading LLM config from {path}")
    with open(path, "r", encoding="utf-8") as f:
        raw = yaml.safe_load(f) or {}

    cfg = LLMConfigSet()

    if "default" in raw:
        cfg.default = _parse_agent_config(raw["default"])

    for role in AGENT_ROLES:
        if role in raw and raw[role]:
            setattr(cfg, role, _parse_agent_config(raw[role]))

    if raw.get("github_token"):
        cfg.github_token = raw["github_token"]

    return cfg


# Module-level cache for the loaded config (set by _resolve_llms in graph.py)
_loaded_config: Optional[LLMConfigSet] = None


def set_loaded_config(config: LLMConfigSet) -> None:
    """Cache the loaded config so get_agent_config can reuse it."""
    global _loaded_config
    _loaded_config = config


def get_agent_config(
    role: str,
    config: Optional[LLMConfigSet] = None,
) -> AgentLLMConfig:
    """Get the raw AgentLLMConfig for a role (without creating an LLM)."""
    if config is None:
        config = _loaded_config or load_llm_config()
    return config.get(role)


def create_llm_for_role(
    role: str,
    config: Optional[LLMConfigSet] = None,
    override_model: Optional[str] = None,
) -> BaseChatModel:
    """Create an LLM instance for a specific agent role.

    Args:
        role: One of 'analyzer', 'coder', 'reporter', or 'default'.
        config: Pre-loaded config set. If None, loads from file.
        override_model: CLI model override (takes precedence over config file).
    """
    if config is None:
        config = load_llm_config()

    agent_cfg = config.get(role)

    if override_model:
        agent_cfg.model = override_model

    # provider 可留空：若填写了 base_url 则自动视为 openai_compatible，否则用 anthropic
    provider = (agent_cfg.provider or "").strip().lower()
    if not provider:
        provider = "openai_compatible" if agent_cfg.base_url else "anthropic"

    if provider == "anthropic":
        return _create_anthropic(agent_cfg)
    elif provider == "openai":
        return _create_openai(agent_cfg)
    elif provider == "openai_compatible":
        return _create_openai_compatible(agent_cfg)
    else:
        raise ValueError(
            f"Unknown provider '{provider}' for role '{role}'. "
            f"Supported: anthropic, openai, openai_compatible"
        )


def apply_github_token(config: LLMConfigSet) -> None:
    """Set GITHUB_TOKEN env var from config if not already set."""
    if config.github_token and not os.environ.get("GITHUB_TOKEN"):
        os.environ["GITHUB_TOKEN"] = config.github_token
        logger.info("Set GITHUB_TOKEN from config file")


def _resolve_config_path(explicit: Optional[str]) -> Optional[str]:
    """Find the config file path."""
    if explicit:
        p = Path(explicit)
        if p.exists():
            return str(p)
        raise FileNotFoundError(f"LLM config file not found: {explicit}")

    env_path = os.environ.get("LLM_CONFIG_PATH")
    if env_path:
        p = Path(env_path)
        if p.exists():
            return str(p)

    for candidate in DEFAULT_CONFIG_PATHS:
        p = Path(candidate)
        if p.exists():
            return str(p)

    return None


def _parse_agent_config(data: dict) -> AgentLLMConfig:
    """Parse a dict into an AgentLLMConfig.

    provider 可留空：若未填且填写了 base_url，创建 LLM 时自动按 openai_compatible 处理。
    """
    raw_provider = data.get("provider")
    provider = (raw_provider.strip() if isinstance(raw_provider, str) else "") or ""
    return AgentLLMConfig(
        provider=provider,
        model=data.get("model") or "claude-sonnet-4-20250514",
        api_key=(data.get("api_key") or "").strip() if data.get("api_key") is not None else "",
        base_url=(data.get("base_url") or "").strip() if data.get("base_url") is not None else "",
        temperature=float(data.get("temperature", 0.0)),
        max_tokens=int(data.get("max_tokens", 8192)),
        backend=(data.get("backend") or "llm").strip().lower(),
    )


def _create_anthropic(cfg: AgentLLMConfig) -> BaseChatModel:
    from langchain_anthropic import ChatAnthropic

    kwargs: dict[str, Any] = {
        "model": cfg.model,
        "temperature": cfg.temperature,
        "max_tokens": cfg.max_tokens,
    }
    if cfg.api_key:
        kwargs["api_key"] = cfg.api_key
    if cfg.base_url:
        # Custom Anthropic-compatible endpoint (e.g. university proxy)
        # Strip trailing /v1 if present — ChatAnthropic expects the bare base URL
        base = cfg.base_url.rstrip("/")
        if base.endswith("/v1"):
            base = base[:-3]
        kwargs["base_url"] = base

    return ChatAnthropic(**kwargs)


def _create_openai(cfg: AgentLLMConfig) -> BaseChatModel:
    try:
        from langchain_openai import ChatOpenAI
    except ImportError:
        raise ImportError(
            "langchain-openai is required for OpenAI provider. "
            "Install with: pip install langchain-openai"
        )

    kwargs: dict[str, Any] = {
        "model": cfg.model,
        "temperature": cfg.temperature,
        "max_tokens": cfg.max_tokens,
    }
    if cfg.api_key:
        kwargs["api_key"] = cfg.api_key

    return ChatOpenAI(**kwargs)


def _create_openai_compatible(cfg: AgentLLMConfig) -> BaseChatModel:
    """Create an OpenAI-compatible LLM (vLLM, Ollama, DeepSeek, Moonshot, etc.)."""
    try:
        from langchain_openai import ChatOpenAI
    except ImportError:
        raise ImportError(
            "langchain-openai is required for openai_compatible provider. "
            "Install with: pip install langchain-openai"
        )

    if not cfg.base_url:
        raise ValueError(
            "base_url is required for openai_compatible provider. "
            "Example: https://api.moonshot.cn/v1"
        )

    kwargs: dict[str, Any] = {
        "model": cfg.model,
        "temperature": cfg.temperature,
        "max_tokens": cfg.max_tokens,
        "base_url": cfg.base_url,
    }
    if cfg.api_key:
        kwargs["api_key"] = cfg.api_key

    return ChatOpenAI(**kwargs)
