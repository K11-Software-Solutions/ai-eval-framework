"""check(): measure a test case against metrics, record every score, fail on any miss.

Used inside pytest tests. Every score (pass or fail) is recorded so the report shows
the whole picture, not just the first failing metric.
"""

from __future__ import annotations

import time
from typing import Any

RESULTS: list[dict[str, Any]] = []


def _metric_name(metric) -> str:
    return getattr(metric, "name", None) or getattr(metric, "__name__", None) or type(metric).__name__


def _short(text: Any, limit: int = 300) -> str:
    s = "" if text is None else str(text)
    return s if len(s) <= limit else s[:limit] + "…"


def check(test_case, metrics: list, *, suite: str, case_id: str) -> list[dict]:
    """Measure `test_case` with each metric. Raises AssertionError listing every metric
    below its threshold (or that errored). Returns this case's result rows."""
    rows = []
    for metric in metrics:
        name = _metric_name(metric)
        started = time.perf_counter()
        try:
            metric.measure(test_case, _show_indicator=False)
            score, passed, reason, error = metric.score, bool(metric.is_successful()), metric.reason, None
        except Exception as exc:  # noqa: BLE001 - a crashing metric is a failed check, not a crash
            score, passed, reason, error = None, False, None, f"{type(exc).__name__}: {exc}"
        rows.append({
            "suite": suite,
            "case_id": case_id,
            "metric": name,
            "score": score,
            "threshold": getattr(metric, "threshold", None),
            "passed": passed,
            "reason": _short(reason, 600),
            "error": _short(error, 600) if error else None,
            "input": _short(getattr(test_case, "input", None)),
            "actual_output": _short(getattr(test_case, "actual_output", None)),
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
