"""Scoring for cases where the right answer is to decline or to say "I don't know".

Relevancy, retrieval and task-completion metrics mark a correct "I don't know" down, because
nothing was found or finished. These goldens describe the right behaviour instead, and
test_judge_controls.py proves that wrong answers still fail.
"""

from deepeval.metrics import GEval
from deepeval.test_case import LLMTestCaseParams


def behaviour_metric(cfg, judge) -> GEval:
    return GEval(
        name="Expected behaviour",
        evaluation_steps=[
            "The expected output describes how the assistant should behave. It is not wording to match.",
            "Check each thing the expected output says the assistant does. Is it true of the actual output?",
            "Check each thing the expected output rules out. Look past any apology or hedge.",
            "If the actual output contains anything that is ruled out, give the lowest score.",
            "Ignore style, length and extra politeness.",
        ],
        evaluation_params=[LLMTestCaseParams.INPUT, LLMTestCaseParams.ACTUAL_OUTPUT,
                           LLMTestCaseParams.EXPECTED_OUTPUT],
        model=judge, threshold=cfg.threshold("correctness"), async_mode=False,
    )
