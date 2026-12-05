import pytest
from deepeval.test_case import LLMTestCase, ToolCall

from ai_eval import check
from ai_eval.goldens import golden_params
from ai_eval.metrics import agent_metrics
from demo_apps.agent import SupportAgent

from .conftest import CFG, GOLDENS


@pytest.fixture(scope="module")
def agent(agent_model):
    return SupportAgent(agent_model)


@pytest.mark.parametrize("golden", golden_params(GOLDENS / "agent.json", CFG.eval_set))
def test_agent(golden, agent, cfg, judge):
    output, tools_called = agent.run(golden["input"])
    tc = LLMTestCase(
        input=golden["input"],
        actual_output=output,
        tools_called=tools_called,
        expected_tools=[ToolCall(name=n) for n in golden["expected_tools"]],
    )
    check(tc, agent_metrics(cfg, judge), suite="agent", case_id=golden["id"])
