"""Metric presets per app type. Thresholds come from the config so teams tune them
in ai-eval.config.yaml instead of in test code."""

from __future__ import annotations

from deepeval.metrics import (
    AnswerRelevancyMetric,
    ContextualPrecisionMetric,
    ContextualRecallMetric,
    ContextualRelevancyMetric,
    FaithfulnessMetric,
    GEval,
    KnowledgeRetentionMetric,
    RoleAdherenceMetric,
    TaskCompletionMetric,
    ToolCorrectnessMetric,
)
from deepeval.test_case import LLMTestCaseParams

from ai_eval.config import Config

# Local/API models are called one request at a time; DeepEval's async mode would fan out.
_SYNC = {"async_mode": False}


def correctness_metric(cfg: Config, judge) -> GEval:
    return GEval(
        name="Correctness",
        criteria=(
            "Is the actual output factually consistent with the expected output? "
            "Extra helpful detail is fine; contradictions or missing key facts are not."
        ),
        evaluation_params=[LLMTestCaseParams.ACTUAL_OUTPUT, LLMTestCaseParams.EXPECTED_OUTPUT],
        model=judge, threshold=cfg.threshold("correctness"), **_SYNC,
    )


def chatbot_metrics(cfg: Config, judge) -> list:
    return [
        AnswerRelevancyMetric(model=judge, threshold=cfg.threshold("answer_relevancy"), **_SYNC),
        correctness_metric(cfg, judge),
    ]


def conversation_metrics(cfg: Config, judge) -> list:
    return [
        KnowledgeRetentionMetric(model=judge, threshold=cfg.threshold("knowledge_retention"), **_SYNC),
        RoleAdherenceMetric(model=judge, threshold=cfg.threshold("role_adherence"), **_SYNC),
    ]


def retriever_metrics(cfg: Config, judge) -> list:
    return [
        ContextualPrecisionMetric(model=judge, threshold=cfg.threshold("contextual_precision"), **_SYNC),
        ContextualRecallMetric(model=judge, threshold=cfg.threshold("contextual_recall"), **_SYNC),
        ContextualRelevancyMetric(model=judge, threshold=cfg.threshold("contextual_relevancy"), **_SYNC),
    ]


def generator_metrics(cfg: Config, judge) -> list:
    return [
        FaithfulnessMetric(model=judge, threshold=cfg.threshold("faithfulness"), **_SYNC),
        AnswerRelevancyMetric(model=judge, threshold=cfg.threshold("answer_relevancy"), **_SYNC),
    ]


def rag_metrics(cfg: Config, judge) -> list:
    return retriever_metrics(cfg, judge) + generator_metrics(cfg, judge)


def agent_metrics(cfg: Config, judge) -> list:
    return [
        # Tool-name matching is deterministic, but DeepEval still builds a model for it
        # (defaulting to OpenAI), so it gets the HF judge too.
        ToolCorrectnessMetric(model=judge, threshold=cfg.threshold("tool_correctness"), **_SYNC),
        TaskCompletionMetric(model=judge, threshold=cfg.threshold("task_completion"), **_SYNC),
    ]
