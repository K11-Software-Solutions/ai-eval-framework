import pytest
from deepeval.metrics import ToolCorrectnessMetric
from deepeval.test_case import LLMTestCase, ToolCall

from ai_eval import runner
from ai_eval.judge import HFJudge
from ai_eval.report import MARKER, render

from .fakes import ScriptedChat


@pytest.fixture(autouse=True)
def clean_results():
    runner.RESULTS.clear()
    yield
    runner.RESULTS.clear()


def _tool_case(called, expected):
    return LLMTestCase(input="q", actual_output="a",
                       tools_called=[ToolCall(name=n) for n in called],
                       expected_tools=[ToolCall(name=n) for n in expected])


def _tool_metric():
    # Deterministic metric: name matching only, the judge is never called.
    return ToolCorrectnessMetric(model=HFJudge(ScriptedChat([])), threshold=1.0, async_mode=False)


def test_check_passes_and_records():
    rows = runner.check(_tool_case(["a", "b"], ["a", "b"]), [_tool_metric()], suite="agent", case_id="ok")
    assert rows[0]["passed"] and rows[0]["score"] == 1.0
    assert runner.RESULTS == rows


def test_check_fails_with_readable_message():
    with pytest.raises(AssertionError, match=r"\[agent/missing-tool\] 1 metric\(s\) failed"):
        runner.check(_tool_case(["a"], ["a", "b"]), [_tool_metric()], suite="agent", case_id="missing-tool")
    assert runner.RESULTS[0]["passed"] is False


def test_crashing_metric_is_recorded_as_failure():
    class Boom:
        name, threshold = "Boom", 0.5

        def measure(self, *a, **k):
            raise RuntimeError("provider down")

    with pytest.raises(AssertionError, match="ERROR RuntimeError: provider down"):
        runner.check(_tool_case([], []), [Boom()], suite="s", case_id="c")


def test_report_summarises_pass_and_fail():
    runner.check(_tool_case(["a"], ["a"]), [_tool_metric()], suite="agent", case_id="good")
    with pytest.raises(AssertionError):
        runner.check(_tool_case([], ["a"]), [_tool_metric()], suite="agent", case_id="bad")
    md = render(runner.RESULTS)
    assert md.startswith(MARKER)
    assert "❌ FAILED**: 1 case(s) scored below threshold" in md
    assert "2 cases · 2 metric checks" in md
    assert "| Tool Correctness | 0.50 | 1.0 | ❌ 1/2 |" in md
    assert "`bad`" in md


def test_report_handles_no_results():
    assert "No eval results were recorded" in render([])
