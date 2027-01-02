"""Demo 2: a RAG app. HF embeddings retrieve policy chunks; an HF LLM answers from them."""

from __future__ import annotations

import numpy as np

from ai_eval.models import ChatModel, Embedder
from demo_apps.knowledge_base import DOCS

PROMPT = (
    "Answer the customer's question using ONLY the context below. "
    "If the context does not contain the answer, say you don't know.\n\n"
    "Context:\n{context}\n\nQuestion: {question}"
)


class PolicyRAG:
    def __init__(self, chat_model: ChatModel, embedder: Embedder, docs: list[str] | None = None,
                 k: int = 2, max_tokens: int | None = None):
        self.llm = chat_model
        self.embedder = embedder
        self.docs = docs or DOCS
        self.k = k
        self.max_tokens = max_tokens  # None: use the config's limit, which leaves room for reasoning
        self._doc_vecs: np.ndarray | None = None

    def retrieve(self, question: str) -> list[str]:
        if self._doc_vecs is None:
            self._doc_vecs = self.embedder.embed(self.docs)
        q = self.embedder.embed([question])[0]
        scores = self._doc_vecs @ q  # vectors are normalised: dot product == cosine similarity
        top = np.argsort(-scores)[: self.k]
        return [self.docs[i] for i in top]

    def answer(self, question: str) -> tuple[str, list[str]]:
        context = self.retrieve(question)
        prompt = PROMPT.format(context="\n".join(f"- {c}" for c in context), question=question)
        return self.llm.chat([{"role": "user", "content": prompt}], self.max_tokens), context
