"""Demo 1: a support chatbot (all policies in the system prompt, no retrieval)."""

from __future__ import annotations

from ai_eval.models import ChatModel, Message
from demo_apps.knowledge_base import DOCS, SYSTEM_PROMPT


class SupportChatbot:
    def __init__(self, chat_model: ChatModel, max_tokens: int | None = None):
        self.llm = chat_model
        self.max_tokens = max_tokens  # None: use the config's limit, which leaves room for reasoning
        self.system = SYSTEM_PROMPT + "\n\nStore policies:\n" + "\n".join(f"- {d}" for d in DOCS)

    def reply(self, history: list[Message]) -> str:
        """history: the conversation so far, ending with the user's latest message."""
        return self.llm.chat([{"role": "system", "content": self.system}, *history], self.max_tokens)

    def ask(self, question: str) -> str:
        return self.reply([{"role": "user", "content": question}])

    def converse(self, user_turns: list[str]) -> list[Message]:
        """Play a scripted conversation; returns the full transcript."""
        history: list[Message] = []
        for text in user_turns:
            history.append({"role": "user", "content": text})
            history.append({"role": "assistant", "content": self.reply(history)})
        return history
