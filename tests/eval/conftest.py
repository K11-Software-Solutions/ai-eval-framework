"""Fixtures for the model-backed eval tests. Everything is session-scoped so models
and clients are created once per run."""

from __future__ import annotations

from pathlib import Path

import pytest

from ai_eval.config import load_config
from ai_eval.judge import make_judge
from ai_eval.models import hf_token, make_agent_model, make_chat_model, make_embedder

GOLDENS = Path(__file__).resolve().parents[2] / "goldens"
CFG = load_config()  # module-level so parametrize can read eval_set at collection time


@pytest.fixture(scope="session")
def cfg():
    if CFG.backend == "hf_api" and not hf_token():
        pytest.skip("HF_TOKEN not set: model-backed evals skipped (set it locally or as an Actions secret)")
    return CFG


@pytest.fixture(scope="session")
def judge(cfg):
    return make_judge(cfg)


@pytest.fixture(scope="session")
def app_llm(cfg):
    return make_chat_model(cfg.app, cfg.backend)


@pytest.fixture(scope="session")
def embedder(cfg):
    return make_embedder(cfg.embedding, cfg.backend)


@pytest.fixture(scope="session")
def agent_model(cfg):
    return make_agent_model(cfg.app, cfg.backend)
