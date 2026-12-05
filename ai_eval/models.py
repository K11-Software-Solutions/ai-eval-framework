"""Model backends. Apps and the judge talk to these interfaces, never to a vendor SDK
directly, so the same code runs on GitHub's CPU runners (hf_api) or a GPU box (local).

  hf_api : Hugging Face Inference Providers via huggingface_hub.InferenceClient.
           Needs HF_TOKEN. No torch install, so CI stays fast.
  local  : transformers / sentence-transformers on this machine.
           Needs `pip install ai-eval-framework[local]` and ideally a GPU.
"""

from __future__ import annotations

import os
import time
from functools import cache
from typing import Protocol

import numpy as np

from ai_eval.config import ModelSpec

Message = dict  # {"role": "system"|"user"|"assistant", "content": str}


class ChatModel(Protocol):
    name: str

    def chat(self, messages: list[Message], max_tokens: int | None = None) -> str: ...


class Embedder(Protocol):
    def embed(self, texts: list[str]) -> np.ndarray: ...  # (n, dim), L2-normalised


def hf_token() -> str | None:
    return os.getenv("HF_TOKEN") or os.getenv("HUGGING_FACE_HUB_TOKEN")


def _is_retryable(exc: Exception) -> bool:
    status = getattr(getattr(exc, "response", None), "status_code", None)
    if status is not None:
        return status == 429 or status >= 500
    return isinstance(exc, (TimeoutError, ConnectionError)) or "timed out" in str(exc).lower()


def _with_retries(fn, attempts: int = 4):
    for i in range(attempts):
        try:
            return fn()
        except Exception as exc:
            if i == attempts - 1 or not _is_retryable(exc):
                raise
            time.sleep(2 ** (i + 1))


def _normalise(x: np.ndarray) -> np.ndarray:
    x = np.asarray(x, dtype=np.float32)
    if x.ndim == 1:
        x = x[None, :]
    norms = np.linalg.norm(x, axis=1, keepdims=True)
    return x / np.clip(norms, 1e-12, None)


# ---------------------------------------------------------------- hf_api backend
class HFApiChat:
    def __init__(self, spec: ModelSpec):
        from huggingface_hub import InferenceClient

        self.spec = spec
        self.name = f"hf_api:{spec.model}"
        self.client = InferenceClient(provider=spec.provider, api_key=hf_token(), timeout=120)

    def chat(self, messages: list[Message], max_tokens: int | None = None) -> str:
        out = _with_retries(lambda: self.client.chat_completion(
            messages=messages,
            model=self.spec.model,
            max_tokens=max_tokens or self.spec.max_tokens,
            temperature=0.0,
        ))
        return (out.choices[0].message.content or "").strip()


class HFApiEmbedder:
    def __init__(self, spec: ModelSpec):
        from huggingface_hub import InferenceClient

        self.spec = spec
        self.client = InferenceClient(provider=spec.provider, api_key=hf_token(), timeout=60)

    def embed(self, texts: list[str]) -> np.ndarray:
        vecs = []
        for t in texts:
            v = np.asarray(_with_retries(lambda t=t: self.client.feature_extraction(t, model=self.spec.model)))
            if v.ndim == 2:  # token-level output: mean-pool
                v = v.mean(axis=0)
            vecs.append(v.reshape(-1))
        return _normalise(np.stack(vecs))


# ----------------------------------------------------------------- local backend
class LocalChat:
    def __init__(self, spec: ModelSpec):
        from transformers import AutoModelForCausalLM, AutoTokenizer, pipeline

        self.spec = spec
        self.name = f"local:{spec.model}"
        tok = AutoTokenizer.from_pretrained(spec.model)
        model = AutoModelForCausalLM.from_pretrained(spec.model, device_map="auto", torch_dtype="auto")
        self.pipe = pipeline("text-generation", model=model, tokenizer=tok,
                             do_sample=False, return_full_text=False)

    def chat(self, messages: list[Message], max_tokens: int | None = None) -> str:
        out = self.pipe(messages, max_new_tokens=max_tokens or self.spec.max_tokens)
        return out[0]["generated_text"].strip()


class LocalEmbedder:
    def __init__(self, spec: ModelSpec):
        from sentence_transformers import SentenceTransformer

        self.model = SentenceTransformer(spec.model)

    def embed(self, texts: list[str]) -> np.ndarray:
        return _normalise(self.model.encode(texts, normalize_embeddings=True))


# --------------------------------------------------------------------- factories
def _require_token(backend: str) -> None:
    if backend == "hf_api" and not hf_token():
        raise RuntimeError(
            "HF_TOKEN is not set. Create a fine-grained token with the "
            "'Make calls to Inference Providers' permission at https://huggingface.co/settings/tokens "
            "and export it as HF_TOKEN (locally) or add it as an Actions secret (CI)."
        )


@cache
def make_chat_model(spec: ModelSpec, backend: str) -> ChatModel:
    _require_token(backend)
    return HFApiChat(spec) if backend == "hf_api" else LocalChat(spec)


@cache
def make_embedder(spec: ModelSpec, backend: str) -> Embedder:
    _require_token(backend)
    return HFApiEmbedder(spec) if backend == "hf_api" else LocalEmbedder(spec)


def make_agent_model(spec: ModelSpec, backend: str):
    """A smolagents model object for agent apps (needs the [agents] extra)."""
    _require_token(backend)
    if backend == "hf_api":
        try:
            from smolagents import InferenceClientModel
        except ImportError:  # smolagents < 1.14
            from smolagents import HfApiModel as InferenceClientModel
        # smolagents asks for tool_choice="required". Some providers (e.g. Groq) then reject
        # the request outright when the model answers without a tool. "auto" lets the agent
        # handle that step itself, so a model that skips a needed tool shows up as a low
        # Tool Correctness score (quality) instead of a provider error.
        return InferenceClientModel(model_id=spec.model, provider=spec.provider,
                                    token=hf_token(), max_tokens=spec.max_tokens, temperature=0.0,
                                    tool_choice="auto")
    from smolagents import TransformersModel

    return TransformersModel(model_id=spec.model, device_map="auto", max_new_tokens=spec.max_tokens)
