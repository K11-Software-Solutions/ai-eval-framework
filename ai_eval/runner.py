"""check(): measure a test case against metrics, record every score, fail on any miss.

Used inside pytest tests. Every score (pass or fail) is recorded so the report shows
the whole picture, not just the first failing metric.

Redaction: with AI_EVAL_REDACT=true (or `redact_outputs: true` in the config) no input,
answer or judge reasoning is recorded or printed, only ids, scores and a SHA-256 of the
case content, so results are safe to publish from a public repo. Errors keep only the
exception type.
"""

from __future__ import annotations

import hashlib
import json
import time
from typing import Any

RESULTS: list[dict[str, Any]] = []

REDACTED = "[redacted]"


def redaction_enabled() -> bool:
    """AI_EVAL_REDACT when set, otherwise the config file's `redact_outputs`."""
    from ai_eval.config import load_config

    return load_config().redact_outputs


def _metric_name(metric) -> str:
    return getattr(metric, "name", None) or getattr(metric, "__name__", None) or type(metric).__name__


def _short(text: Any, limit: int = 300) -> str:
    s = "" if text is None else str(text)
    return s if len(s) <= limit else s[:limit] + "…"


def _case_text(test_case) -> dict:
    turns = getattr(test_case, "turns", None)
    if turns:
        convo = "\n".join(f"{t.role}: {t.content}" for t in turns)
        return {"input": convo, "actual_output": None}
    return {"input": getattr(test_case, "input", None), "actual_output": getattr(test_case, "actual_output", None)}


def _content_hash(test_case) -> str:
    text = _case_text(test_case)
    payload = json.dumps({**text, "retrieval_context": getattr(test_case, "retrieval_context", None)},
                         sort_keys=True, default=str)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def check(test_case, metrics: list, *, suite: str, case_id: str, redact: bool | None = None) -> list[dict]:
    """Measure `test_case` with each metric. Raises AssertionError listing every metric
    below its threshold (or that errored). Returns this case's result rows."""
    redact = redaction_enabled() if redact is None else redact
    text = _case_text(test_case)
    content_sha = _content_hash(test_case)

    rows = []
    for metric in metrics:
        name = _metric_name(metric)
        started = time.perf_counter()
        try:
            metric.measure(test_case, _show_indicator=False)
            score, passed, reason, error = metric.score, bool(metric.is_successful()), metric.reason, None
        except Exception as exc:  # noqa: BLE001 - a crashing metric is recorded as an error, not a crash
            score, passed, reason = None, False, None
            error = type(exc).__name__ if redact else f"{type(exc).__name__}: {exc}"
        rows.append({
            "suite": suite,
            "case_id": case_id,
            "metric": name,
            "score": score,
            "threshold": getattr(metric, "threshold", None),
            "passed": passed,
            "reason": REDACTED if redact and reason else _short(reason, 600) or None,
            "error": _short(error, 600) if error else None,
            "input": REDACTED if redact else _short(text["input"], 1500),
            "actual_output": REDACTED if redact else _short(text["actual_output"], 1500),
            "content_sha256": content_sha,
            "redacted": redact,
            "seconds": round(time.perf_counter() - started, 2),
        })
    RESULTS.extend(rows)

    failed = [r for r in rows if not r["passed"]]
    if failed:
        lines = [
            f"  - {r['metric']}: "
            + (f"ERROR {r['error']}" if r["error"] else f"{r['score']:.2f} < {r['threshold']}  ({r['reason']})")
            for r in failed
        ]
        raise AssertionError(f"[{suite}/{case_id}] {len(failed)} metric(s) failed:\n" + "\n".join(lines))
    return rows
