"""The LLM judge: any ChatModel wrapped so DeepEval metrics can use it."""

from __future__ import annotations

import json
import re

from deepeval.models import DeepEvalBaseLLM
from pydantic import BaseModel, ValidationError

from ai_eval.config import Config
from ai_eval.models import ChatModel, make_chat_model

_THINK = re.compile(r"<think>.*?</think>", re.DOTALL)
_FENCE = re.compile(r"```(?:json)?", re.IGNORECASE)


def extract_json(text: str) -> str:
    """Pull the JSON object out of a model reply (drops <think> blocks and code fences)."""
    text = _FENCE.sub("", _THINK.sub("", text))
    start, end = text.find("{"), text.rfind("}")
    return text[start:end + 1] if start != -1 and end > start else text.strip()


class HFJudge(DeepEvalBaseLLM):
    """DeepEval hands every metric step a pydantic `schema`. We ask for JSON, validate it,
    and retry once on bad output. Returning a schema instance means DeepEval never has to
    guess-parse free text, which is what usually breaks open-model judges."""

    def __init__(self, chat_model: ChatModel, retries: int = 1):
        self.chat_model = chat_model
        self.retries = retries
        self.model = chat_model  # DeepEvalBaseLLM convention

    def load_model(self):
        return self.chat_model

    def generate(self, prompt: str, schema: type[BaseModel] | None = None):
        if schema is None:
            return _THINK.sub("", self.chat_model.chat([{"role": "user", "content": prompt}])).strip()

        ask = prompt + "\n\nRespond with ONLY a valid JSON object. No prose, no markdown."
        raw = ""
        for _ in range(self.retries + 1):
            raw = self.chat_model.chat([{"role": "user", "content": ask}])
            try:
                return schema.model_validate(json.loads(extract_json(raw)))
            except (json.JSONDecodeError, ValidationError):
                ask = prompt + "\n\nYour previous reply was not valid JSON. Output ONLY the JSON object."
        return raw  # last resort: DeepEval's own lenient parser

    async def a_generate(self, prompt: str, schema: type[BaseModel] | None = None):
        return self.generate(prompt, schema)

    def get_model_name(self) -> str:
        return f"HFJudge({self.chat_model.name})"


def make_judge(cfg: Config) -> HFJudge:
    return HFJudge(make_chat_model(cfg.judge, cfg.backend))
