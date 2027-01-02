import pytest
from deepeval.test_case import LLMTestCase

from ai_eval import check
from ai_eval.goldens import golden_params
from ai_eval.metrics import rag_metrics
from demo_apps.rag import PolicyRAG

from .behaviour import behaviour_metric
from .conftest import CFG, GOLDENS


@pytest.fixture(scope="module")
def rag(app_llm, embedder):
    return PolicyRAG(app_llm, embedder)


@pytest.mark.parametrize("golden", golden_params(GOLDENS / "rag.json", CFG.eval_set))
def test_rag(golden, rag, cfg, judge):
    answer, context = rag.answer(golden["input"])
    tc = LLMTestCase(
        input=golden["input"],
        actual_output=answer,
        expected_output=golden.get("expected_output") or golden["expected_behaviour"],
        retrieval_context=context,
    )
    # Nothing relevant can be retrieved for an unanswerable question, so score only the behaviour.
    metrics = [behaviour_metric(cfg, judge)] if "expected_behaviour" in golden else rag_metrics(cfg, judge)
    check(tc, metrics, suite="rag", case_id=golden["id"])
