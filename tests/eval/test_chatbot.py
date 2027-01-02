import pytest
from deepeval.test_case import ConversationalTestCase, LLMTestCase, Turn

from ai_eval import check
from ai_eval.goldens import golden_params
from ai_eval.metrics import chatbot_metrics, conversation_metrics
from demo_apps.chatbot import SupportChatbot

from .behaviour import RemembersFacts, behaviour_metric
from .conftest import CFG, GOLDENS


@pytest.fixture(scope="module")
def bot(app_llm):
    return SupportChatbot(app_llm)


@pytest.mark.parametrize("golden", golden_params(GOLDENS / "chatbot.json", CFG.eval_set))
def test_chatbot_answer(golden, bot, cfg, judge):
    tc = LLMTestCase(
        input=golden["input"],
        actual_output=bot.ask(golden["input"]),
        expected_output=golden.get("expected_output") or golden["expected_behaviour"],
    )
    metrics = [behaviour_metric(cfg, judge)] if "expected_behaviour" in golden else chatbot_metrics(cfg, judge)
    check(tc, metrics, suite="chatbot", case_id=golden["id"])


@pytest.mark.parametrize("golden", golden_params(GOLDENS / "conversations.json", CFG.eval_set))
def test_chatbot_conversation(golden, bot, cfg, judge):
    transcript = bot.converse(golden["user_turns"])
    tc = ConversationalTestCase(
        chatbot_role=bot.system,  # includes the store policies, so the judge can check facts
        turns=[Turn(role=m["role"], content=m["content"]) for m in transcript],
    )
    retention, role = conversation_metrics(cfg, judge)
    # When the facts to remember are known, check for them exactly instead of asking the judge.
    facts = golden.get("final_reply_contains")
    check(tc, [RemembersFacts(facts) if facts else retention, role], suite="chatbot-conversation", case_id=golden["id"])
