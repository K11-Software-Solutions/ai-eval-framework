"""pytest plugin (auto-loaded via the pytest11 entry point): writes every recorded
score to a JSON file at the end of the session, for ai_eval.report to render."""

from __future__ import annotations

import json
import os
from pathlib import Path

from ai_eval import runner

DEFAULT_REPORT = "reports/ai-eval-results.json"


def pytest_addoption(parser):
    parser.addoption(
        "--ai-eval-report",
        default=os.getenv("AI_EVAL_REPORT", DEFAULT_REPORT),
        help=f"Where to write AI eval scores as JSON (default: {DEFAULT_REPORT})",
    )


def pytest_sessionfinish(session, exitstatus):
    if not runner.RESULTS:
        return
    out = Path(session.config.getoption("--ai-eval-report"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(runner.RESULTS, indent=2, default=str), encoding="utf-8")
