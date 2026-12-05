import pytest
from deepeval.test_case import LLMTestCase

from ai_eval import check
from ai_eval.goldens import golden_params
from ai_eval.metrics import rag_metrics
from demo_apps.rag import PolicyRAG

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
        expected_output=golden["expected_output"],
        retrieval_context=context,
    )
    check(tc, rag_metrics(cfg, judge), suite="rag", case_id=golden["id"])
