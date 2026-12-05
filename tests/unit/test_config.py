import pytest

from ai_eval.config import load_config


def test_defaults_when_no_file(tmp_path, monkeypatch):
    for k in ("AI_EVAL_BACKEND", "AI_EVAL_SET", "AI_EVAL_JUDGE_MODEL", "AI_EVAL_APP_MODEL"):
        monkeypatch.delenv(k, raising=False)
    cfg = load_config(tmp_path / "missing.yaml")
    assert cfg.backend == "hf_api" and cfg.eval_set == "smoke"
    assert cfg.threshold("faithfulness") == 0.7


def test_file_then_env_overrides(tmp_path, monkeypatch):
    f = tmp_path / "c.yaml"
    f.write_text("backend: local\njudge: {model: my/judge}\nthresholds: {faithfulness: 0.9}\n")
    monkeypatch.setenv("AI_EVAL_SET", "full")
    monkeypatch.setenv("AI_EVAL_APP_MODEL", "my/app")
    monkeypatch.delenv("AI_EVAL_BACKEND", raising=False)
    cfg = load_config(f)
    assert cfg.backend == "local"
    assert cfg.judge.model == "my/judge"
    assert cfg.app.model == "my/app"
    assert cfg.eval_set == "full"
    assert cfg.threshold("faithfulness") == 0.9
    assert cfg.threshold("answer_relevancy") == 0.65  # untouched defaults survive


def test_rejects_unknown_backend(tmp_path, monkeypatch):
    monkeypatch.setenv("AI_EVAL_BACKEND", "openai")
    with pytest.raises(ValueError):
        load_config(tmp_path / "missing.yaml")


def test_repo_config_file_is_valid(monkeypatch):
    for k in ("AI_EVAL_BACKEND", "AI_EVAL_SET"):
        monkeypatch.delenv(k, raising=False)
    from pathlib import Path

    cfg = load_config(Path(__file__).resolve().parents[2] / "ai-eval.config.yaml")
    assert cfg.judge.model and cfg.app.model and cfg.embedding.model
