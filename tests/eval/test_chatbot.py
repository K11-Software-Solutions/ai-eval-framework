import pytest
from deepeval.test_case import ConversationalTestCase, LLMTestCase, Turn

from ai_eval import check
from ai_eval.goldens import golden_params
from ai_eval.metrics import chatbot_metrics, conversation_metrics
from demo_apps.chatbot import SupportChatbot
from demo_apps.knowledge_base import SYSTEM_PROMPT

from .conftest import CFG, GOLDENS


@pytest.fixture(scope="module")
def bot(app_llm):
    return SupportChatbot(app_llm)


@pytest.mark.parametrize("golden", golden_params(GOLDENS / "chatbot.json", CFG.eval_set))
def test_chatbot_answer(golden, bot, cfg, judge):
    tc = LLMTestCase(
        input=golden["input"],
        actual_output=bot.ask(golden["input"]),
        expected_output=golden["expected_output"],
    )
    check(tc, chatbot_metrics(cfg, judge), suite="chatbot", case_id=golden["id"])


@pytest.mark.parametrize("golden", golden_params(GOLDENS / "conversations.json", CFG.eval_set))
def test_chatbot_conversation(golden, bot, cfg, judge):
    transcript = bot.converse(golden["user_turns"])
    tc = ConversationalTestCase(
        chatbot_role=SYSTEM_PROMPT,
        turns=[Turn(role=m["role"], content=m["content"]) for m in transcript],
    )
    check(tc, conversation_metrics(cfg, judge), suite="chatbot-conversation", case_id=golden["id"])
