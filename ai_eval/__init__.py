"""ai_eval: reusable evaluation framework for AI apps (chatbots, RAG, agents).

DeepEval does the scoring; Hugging Face provides the judge, app and embedding models
(via Inference Providers in CI, or local transformers on a GPU machine).
"""

import os

# Must run before deepeval is imported anywhere: keeps eval data out of DeepEval's
# telemetry and avoids an OpenTelemetry import that breaks on some installs.
os.environ.setdefault("DEEPEVAL_TELEMETRY_OPT_OUT", "YES")

from ai_eval.config import Config, ModelSpec, load_config
from ai_eval.runner import check

__all__ = ["Config", "ModelSpec", "check", "load_config"]
__version__ = "1.0.0"
