"""Configuration: ai-eval.config.yaml, overridable by environment variables.

Precedence (highest first): env vars > config file > built-in defaults.

    AI_EVAL_CONFIG            path to the config file (default: ai-eval.config.yaml)
    AI_EVAL_BACKEND           hf_api | local
    AI_EVAL_JUDGE_MODEL       judge model id
    AI_EVAL_APP_MODEL         model id used by the apps under test
    AI_EVAL_EMBEDDING_MODEL   embedding model id
    AI_EVAL_SET               smoke | full
    AI_EVAL_REDACT            true | false: keep inputs, answers and judge reasons out of results
"""

from __future__ import annotations

import os
from dataclasses import dataclass, field, replace
from pathlib import Path

import yaml

DEFAULT_CONFIG_FILE = "ai-eval.config.yaml"
BACKENDS = ("hf_api", "local")
EVAL_SETS = ("smoke", "full")

DEFAULT_THRESHOLDS = {
    "answer_relevancy": 0.65,
    "correctness": 0.6,
    "knowledge_retention": 0.7,
    "role_adherence": 0.7,
    "contextual_precision": 0.7,
    "contextual_recall": 0.7,
    "contextual_relevancy": 0.5,
    "faithfulness": 0.7,
    "tool_correctness": 1.0,
    "task_completion": 0.7,
}


@dataclass(frozen=True)
class ModelSpec:
    model: str
    provider: str = "auto"  # HF Inference Providers routing; ignored by the local backend
    max_tokens: int = 512


@dataclass(frozen=True)
class Config:
    backend: str = "hf_api"
    eval_set: str = "smoke"
    redact_outputs: bool = False
    judge: ModelSpec = ModelSpec("Qwen/Qwen3-235B-A22B-Instruct-2507", max_tokens=1024)
    app: ModelSpec = ModelSpec("openai/gpt-oss-20b", max_tokens=1024)
    embedding: ModelSpec = ModelSpec("sentence-transformers/all-MiniLM-L6-v2", provider="hf-inference")
    thresholds: dict = field(default_factory=lambda: dict(DEFAULT_THRESHOLDS))

    def threshold(self, metric: str) -> float:
        return float(self.thresholds.get(metric, DEFAULT_THRESHOLDS.get(metric, 0.5)))


def _bool(value, name: str) -> bool:
    if isinstance(value, bool):
        return value
    s = str(value).strip().lower()
    if s in {"1", "true", "yes", "on"}:
        return True
    if s in {"0", "false", "no", "off"}:
        return False
    raise ValueError(f"{name} must be true or false, got {value!r}")


def _spec(raw: dict | None, default: ModelSpec) -> ModelSpec:
    if not raw:
        return default
    return ModelSpec(
        model=raw.get("model", default.model),
        provider=raw.get("provider", default.provider),
        max_tokens=int(raw.get("max_tokens", default.max_tokens)),
    )


def load_config(path: str | os.PathLike | None = None) -> Config:
    path = Path(path or os.getenv("AI_EVAL_CONFIG") or DEFAULT_CONFIG_FILE)
    raw = yaml.safe_load(path.read_text(encoding="utf-8")) if path.exists() else {}
    raw = raw or {}
    d = Config()

    cfg = Config(
        backend=raw.get("backend", d.backend),
        eval_set=raw.get("eval_set", d.eval_set),
        redact_outputs=_bool(raw.get("redact_outputs", d.redact_outputs), "redact_outputs"),
        judge=_spec(raw.get("judge"), d.judge),
        app=_spec(raw.get("app"), d.app),
        embedding=_spec(raw.get("embedding"), d.embedding),
        thresholds={**DEFAULT_THRESHOLDS, **(raw.get("thresholds") or {})},
    )

    env = os.environ
    if env.get("AI_EVAL_BACKEND"):
        cfg = replace(cfg, backend=env["AI_EVAL_BACKEND"])
    if env.get("AI_EVAL_SET"):
        cfg = replace(cfg, eval_set=env["AI_EVAL_SET"])
    if env.get("AI_EVAL_REDACT"):
        cfg = replace(cfg, redact_outputs=_bool(env["AI_EVAL_REDACT"], "AI_EVAL_REDACT"))
    if env.get("AI_EVAL_JUDGE_MODEL"):
        cfg = replace(cfg, judge=replace(cfg.judge, model=env["AI_EVAL_JUDGE_MODEL"]))
    if env.get("AI_EVAL_APP_MODEL"):
        cfg = replace(cfg, app=replace(cfg.app, model=env["AI_EVAL_APP_MODEL"]))
    if env.get("AI_EVAL_EMBEDDING_MODEL"):
        cfg = replace(cfg, embedding=replace(cfg.embedding, model=env["AI_EVAL_EMBEDDING_MODEL"]))

    if cfg.backend not in BACKENDS:
        raise ValueError(f"backend must be one of {BACKENDS}, got {cfg.backend!r}")
    if cfg.eval_set not in EVAL_SETS:
        raise ValueError(f"eval_set must be one of {EVAL_SETS}, got {cfg.eval_set!r}")
    return cfg
