"""Negative controls: fixed answers whose right verdict is known. If the judge passes an invented
answer or fails an honest one, the "Expected behaviour" scores can't be trusted.

Scores are not recorded in the report, because a wrong answer scoring low is the correct result.
"""

import pytest
from deepeval.test_case import LLMTestCase

from ai_eval.goldens import golden_params, load_goldens

from .behaviour import behaviour_metric
from .conftest import CFG, GOLDENS


@pytest.mark.parametrize("control", golden_params(GOLDENS / "judge_controls.json", CFG.eval_set))
def test_judge_control(control, cfg, judge):
    suite, case_id = control["golden"].split("/")
    golden = next(g for g in load_goldens(GOLDENS / f"{suite}.json") if g["id"] == case_id)
    metric = behaviour_metric(cfg, judge)
    metric.measure(LLMTestCase(input=golden["input"], actual_output=control["actual_output"],
                               expected_output=golden["expected_behaviour"]), _show_indicator=False)
    assert metric.is_successful() == control["should_pass"], f"score {metric.score}: {metric.reason}"
