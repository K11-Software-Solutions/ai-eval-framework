"""Template for evaluating YOUR app with the framework. Copy into another repo.

Only three things are yours: how to call the app, the goldens file, and which metric preset.
"""

from pathlib import Path

import pytest
from deepeval.test_case import LLMTestCase

from ai_eval import check, load_config
from ai_eval.goldens import golden_params
from ai_eval.judge import make_judge
from ai_eval.metrics import rag_metrics
from ai_eval.models import hf_token

CFG = load_config()
GOLDENS = Path(__file__).parent / "goldens.json"


@pytest.fixture(scope="session")
def judge():
    if CFG.backend == "hf_api" and not hf_token():
        pytest.skip("HF_TOKEN not set")
    return make_judge(CFG)


def call_my_app(question: str) -> tuple[str, list[str]]:
    """Replace with your app: return (answer, retrieved_chunks).
    e.g. an HTTP call to your staging API, or importing your pipeline directly."""
    raise NotImplementedError


@pytest.mark.parametrize("golden", golden_params(GOLDENS, CFG.eval_set))
def test_my_rag(golden, judge):
    answer, chunks = call_my_app(golden["input"])
    tc = LLMTestCase(input=golden["input"], actual_output=answer,
                     expected_output=golden["expected_output"], retrieval_context=chunks)
    check(tc, rag_metrics(CFG, judge), suite="my-rag", case_id=golden["id"])
