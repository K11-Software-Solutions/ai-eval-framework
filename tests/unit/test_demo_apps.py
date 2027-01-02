"""The demo apps' plumbing, with fake models (no tokens, no network)."""

import json
from pathlib import Path
from types import SimpleNamespace

import pytest

from ai_eval.adapters import tool_calls_from_smolagents
from ai_eval.goldens import load_goldens
from demo_apps.agent import calculate_refund, get_order_status
from demo_apps.chatbot import SupportChatbot
from demo_apps.knowledge_base import DOCS
from demo_apps.rag import PolicyRAG

from .fakes import BagOfWordsEmbedder, ScriptedChat

GOLDENS = Path(__file__).resolve().parents[2] / "goldens"


def test_chatbot_sends_system_prompt_and_history():
    llm = ScriptedChat(["Hi Priya!", "Yes, within 30 days."])
    transcript = SupportChatbot(llm).converse(["I'm Priya", "Can I return it?"])
    assert [m["role"] for m in transcript] == ["user", "assistant", "user", "assistant"]
    second_call = llm.calls[1]
    assert second_call[0]["role"] == "system" and "ShopBot" in second_call[0]["content"]
    assert second_call[-1]["content"] == "Can I return it?"
    assert len(second_call) == 4  # system + 3 history messages


def test_rag_retrieves_relevant_policy_and_grounds_prompt():
    llm = ScriptedChat(["$15, 1-2 days"])
    rag = PolicyRAG(llm, BagOfWordsEmbedder(DOCS), k=2)
    answer, ctx = rag.answer("How much does express shipping cost?")
    assert answer == "$15, 1-2 days"
    assert any("Express shipping costs $15" in c for c in ctx)
    assert "Express shipping costs $15" in llm.calls[0][0]["content"]


@pytest.mark.parametrize("amount,days,expected", [
    (40, 10, "Full refund: $40.00"),
    (80, 45, "Store credit: $40.00"),
    (80, 61, "Not eligible"),
])
def test_refund_tool_matches_policy(amount, days, expected):
    assert calculate_refund(amount, days).startswith(expected)


def test_order_tool():
    assert get_order_status(" a123 ") == "Delivered on Nov 25"
    assert get_order_status("nope") == "Order not found"


def test_agent_model_does_not_force_tool_calls(monkeypatch):
    """Providers like Groq reject tool_choice=required when the model answers without a tool."""
    from smolagents import tool

    from ai_eval.config import ModelSpec
    from ai_eval.models import make_agent_model

    monkeypatch.setenv("HF_TOKEN", "hf_dummy")
    model = make_agent_model(ModelSpec("openai/gpt-oss-20b"), "hf_api")
    kwargs = model._prepare_completion_kwargs(
        messages=[{"role": "user", "content": [{"type": "text", "text": "hi"}]}],
        tools_to_call_from=[tool(get_order_status)], model=model.model_id,
    )
    assert kwargs["tool_choice"] == "auto"


def test_smolagents_adapter_skips_final_answer_and_parses_args():
    steps = [
        SimpleNamespace(tool_calls=[SimpleNamespace(name="get_order_status", arguments='{"order_id": "A123"}')],
                        observations="Delivered on Nov 25"),
        SimpleNamespace(tool_calls=[SimpleNamespace(name="final_answer", arguments={"answer": "done"})]),
        SimpleNamespace(),  # e.g. a planning step with no tool calls
    ]
    calls = tool_calls_from_smolagents(SimpleNamespace(memory=SimpleNamespace(steps=steps)))
    assert [c.name for c in calls] == ["get_order_status"]
    assert calls[0].input_parameters == {"order_id": "A123"}


@pytest.mark.parametrize("name", ["chatbot", "conversations", "rag", "agent"])
def test_golden_files_are_valid_and_have_smoke_cases(name):
    full = load_goldens(GOLDENS / f"{name}.json", "full")
    smoke = load_goldens(GOLDENS / f"{name}.json", "smoke")
    assert full and smoke and len(smoke) <= len(full)


def test_duplicate_golden_ids_rejected(tmp_path):
    f = tmp_path / "g.json"
    f.write_text(json.dumps([{"id": "x"}, {"id": "x"}]))
    with pytest.raises(ValueError, match="duplicate"):
        load_goldens(f)


def test_demo_apps_use_the_configured_token_limit():
    """A fixed 300-token limit cut answers off, because the model spends tokens reasoning first."""
    llm = ScriptedChat(["a", "b"])
    SupportChatbot(llm).ask("Is shipping free?")
    PolicyRAG(llm, BagOfWordsEmbedder(DOCS)).answer("Is shipping free?")
    assert llm.limits == [None, None]


def test_every_behaviour_golden_has_a_right_and_a_wrong_control():
    controls = load_goldens(GOLDENS / "judge_controls.json")
    for suite in ("chatbot", "rag", "agent"):
        for golden in load_goldens(GOLDENS / f"{suite}.json"):
            if "expected_behaviour" in golden:
                verdicts = {c["should_pass"] for c in controls if c["golden"] == f"{suite}/{golden['id']}"}
                assert verdicts == {True, False}, golden["id"]


@pytest.mark.parametrize("reply,ok", [
    ("Your name is Priya, and you ordered the lamp 10\u202fdays ago.", True),
    ("Your name is Priya, and you ordered the lamp last week.", False),
    ("I'm sorry, I can't share personal details.", False),
    ("", False),
])
def test_remembers_facts_needs_every_fact_in_the_last_reply(reply, ok):
    from deepeval.test_case import ConversationalTestCase, Turn

    from tests.eval.behaviour import RemembersFacts

    metric = RemembersFacts(["Priya", "10 days"])
    metric.measure(ConversationalTestCase(turns=[
        Turn(role="user", content="I'm Priya. I ordered 10 days ago."), Turn(role="assistant", content=reply)]))
    assert metric.is_successful() is ok
