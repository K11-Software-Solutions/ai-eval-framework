"""Scoring for cases where the right answer is to decline or to say "I don't know".

Relevancy, retrieval and task-completion metrics mark a correct "I don't know" down, because
nothing was found or finished. These goldens describe the right behaviour instead, and
test_judge_controls.py proves that wrong answers still fail.
"""

from deepeval.metrics import BaseMetric, GEval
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


class RemembersFacts(BaseMetric):
    """Exact check: does the last reply contain every fact the customer gave? No judge needed."""

    name = "Remembers facts"

    def __init__(self, facts: list[str]):
        self.facts, self.threshold = facts, 1.0

    def measure(self, test_case, *args, **kwargs) -> float:
        reply = " ".join(test_case.turns[-1].content.lower().split())
        missing = [f for f in self.facts if f.lower() not in reply]
        self.score = 1 - len(missing) / len(self.facts)
        self.success = not missing
        self.reason = f"missing from the last reply: {missing}" if missing else "every fact is in the last reply"
        return self.score

    async def a_measure(self, test_case, *args, **kwargs) -> float:
        return self.measure(test_case)

    def is_successful(self) -> bool:
        return self.success
