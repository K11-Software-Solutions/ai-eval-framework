"""Offline stand-ins for models, so the framework itself is tested without tokens."""

from __future__ import annotations

import re

import numpy as np


class ScriptedChat:
    """Returns queued replies in order; records every prompt it receives."""

    name = "fake:scripted"

    def __init__(self, replies: list[str]):
        self.replies = list(replies)
        self.calls: list[list[dict]] = []
        self.limits: list[int | None] = []

    def chat(self, messages, max_tokens=None) -> str:
        self.calls.append(messages)
        self.limits.append(max_tokens)
        return self.replies.pop(0) if self.replies else ""


class BagOfWordsEmbedder:
    """Deterministic embedder: word counts over a fixed vocabulary."""

    def __init__(self, vocab_texts: list[str]):
        words = sorted({w for t in vocab_texts for w in self._tokens(t)})
        self.index = {w: i for i, w in enumerate(words)}

    @staticmethod
    def _tokens(text: str) -> list[str]:
        return re.findall(r"[a-z]+", text.lower())

    def embed(self, texts: list[str]) -> np.ndarray:
        out = np.zeros((len(texts), len(self.index)), dtype=np.float32)
        for i, t in enumerate(texts):
            for w in self._tokens(t):
                if w in self.index:
                    out[i, self.index[w]] += 1
        norms = np.linalg.norm(out, axis=1, keepdims=True)
        return out / np.clip(norms, 1e-12, None)
