"""Render eval results as Markdown and decide the run's verdict.

    python -m ai_eval.report reports/ai-eval-results.json --out reports/summary.md \
        --junit reports/junit.xml --pytest-exit-code 1 --exit-with-verdict

Verdicts and exit codes (same convention as k11-rag-eval):
    0  passed   every metric met its threshold (or nothing ran, e.g. no token)
    1  failed   quality gate: at least one metric scored below its threshold
    2  error    the run could not judge quality: a metric crashed (judge/provider down,
                bad config), a test failed before reaching a metric check, or pytest
                itself could not run
"""

from __future__ import annotations

import argparse
import json
import os
import xml.etree.ElementTree as ET
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

MARKER = "<!-- ai-eval-report -->"

PASSED, QUALITY_FAILED, ERROR = 0, 1, 2
_LABELS = {PASSED: "passed", QUALITY_FAILED: "failed", ERROR: "error"}


@dataclass(frozen=True)
class Verdict:
    code: int
    message: str

    @property
    def label(self) -> str:
        return _LABELS[self.code]


def junit_counts(path: str | Path | None) -> tuple[int, int]:
    """(tests that failed or errored, tests that errored in setup/teardown) from JUnit XML."""
    if not path or not Path(path).exists():
        return 0, 0
    failed = errored = 0
    for tc in ET.parse(path).getroot().iter("testcase"):
        has_error = tc.find("error") is not None
        if has_error or tc.find("failure") is not None:
            failed += 1
        errored += has_error
    return failed, errored


def decide(results: list[dict], pytest_exit_code: int | None = None,
           junit_failed: int = 0, junit_errored: int = 0) -> Verdict:
    error_rows = [r for r in results if r.get("error")]
    quality_rows = [r for r in results if not r["passed"] and not r.get("error")]
    failed_cases = {(r["suite"], r["case_id"]) for r in results if not r["passed"]}
    unrecorded = max(0, junit_failed - len(failed_cases))
    also = f" ({len(quality_rows)} metric check(s) also scored below threshold)" if quality_rows else ""

    if pytest_exit_code in (2, 3, 4):
        return Verdict(ERROR, f"pytest could not run (exit code {pytest_exit_code}): "
                              "interrupted, internal error or bad arguments.")
    if error_rows:
        return Verdict(ERROR, f"{len(error_rows)} metric check(s) errored, so quality could not be judged. "
                              f"Usually the judge or provider was unavailable or misconfigured{also}.")
    if junit_errored:
        return Verdict(ERROR, f"{junit_errored} test(s) errored in setup (fixture, model or config problem){also}.")
    if unrecorded:
        return Verdict(ERROR, f"{unrecorded} test(s) failed before reaching a metric check "
                              f"(e.g. the app call raised){also}. See the job log.")
    if quality_rows:
        return Verdict(QUALITY_FAILED, f"{len(failed_cases)} case(s) scored below threshold.")
    if pytest_exit_code == 1 and not results:
        return Verdict(ERROR, "Tests failed but no metric results were recorded. See the job log.")
    return Verdict(PASSED, "All metric checks passed." if results else "No eval results were recorded.")


def _fmt(score) -> str:
    return "—" if score is None else f"{score:.2f}"


def _cell(text) -> str:
    return str(text or "").replace("|", "\\|").replace("\n", " ")


def render(results: list[dict], title: str = "AI eval results", run_url: str | None = None,
           verdict: Verdict | None = None) -> str:
    verdict = verdict or decide(results)
    icon = {PASSED: "✅", QUALITY_FAILED: "❌", ERROR: "⚠️"}[verdict.code]
    out = [MARKER, f"## {title}", "", f"**{icon} {verdict.label.upper()}**: {verdict.message}", ""]

    if not results:
        if verdict.code == PASSED:
            out.append("Tests were skipped or did not run. If this is unexpected, "
                       "check that the `HF_TOKEN` secret is set.")
        if run_url:
            out += ["", f"[Full run and artifacts]({run_url})"]
        return "\n".join(out) + "\n"

    cases = {(r["suite"], r["case_id"]) for r in results}
    notes = [f"{len(cases)} cases", f"{len(results)} metric checks"]
    if any(r.get("redacted") for r in results):
        notes.append("inputs, answers and judge reasons redacted")
    out += [" · ".join(notes), ""]

    by_suite = defaultdict(lambda: defaultdict(list))
    for r in results:
        by_suite[r["suite"]][r["metric"]].append(r)

    for suite in sorted(by_suite):
        out += [f"### {suite}", "", "| Metric | Avg score | Threshold | Passed |", "|---|---|---|---|"]
        for metric in sorted(by_suite[suite]):
            rows = by_suite[suite][metric]
            scores = [r["score"] for r in rows if r["score"] is not None]
            avg = sum(scores) / len(scores) if scores else None
            passed = sum(r["passed"] for r in rows)
            errors = sum(bool(r.get("error")) for r in rows)
            mark = "✅" if passed == len(rows) else ("⚠️" if errors else "❌")
            extra = f" ({errors} errored)" if errors else ""
            out.append(f"| {metric} | {_fmt(avg)} | {rows[0]['threshold']} | {mark} {passed}/{len(rows)}{extra} |")
        out.append("")

    failures = [r for r in results if not r["passed"]]
    if failures:
        out += ["<details><summary>Failure details</summary>", "",
                "| Suite / case | Metric | Score | Reason |", "|---|---|---|---|"]
        for r in failures:
            why = f"ERROR: {r['error']}" if r.get("error") else r.get("reason")
            out.append(f"| {r['suite']} / `{r['case_id']}` | {r['metric']} | {_fmt(r['score'])} | {_cell(why)} |")
        out += ["", "</details>", ""]

    if run_url:
        out.append(f"[Full run and artifacts]({run_url})")
    return "\n".join(out) + "\n"


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("results", help="JSON written by the ai_eval pytest plugin")
    p.add_argument("--out", help="Write Markdown here (default: stdout only)")
    p.add_argument("--title", default="AI eval results")
    p.add_argument("--junit", help="pytest JUnit XML, used to spot tests that failed outside metric checks")
    p.add_argument("--pytest-exit-code", type=int, help="pytest's exit code for the run")
    p.add_argument("--exit-with-verdict", action="store_true",
                   help="Exit 0 passed / 1 quality failed / 2 error instead of always 0")
    p.add_argument("--verdict-file", help="Also write the verdict as JSON here")
    args = p.parse_args(argv)

    path = Path(args.results)
    results = json.loads(path.read_text(encoding="utf-8")) if path.exists() else []
    verdict = decide(results, args.pytest_exit_code, *junit_counts(args.junit))

    run_url = None
    if os.getenv("GITHUB_RUN_ID"):
        run_url = f"{os.getenv('GITHUB_SERVER_URL')}/{os.getenv('GITHUB_REPOSITORY')}/actions/runs/{os.getenv('GITHUB_RUN_ID')}"

    md = render(results, title=args.title, run_url=run_url, verdict=verdict)
    if args.out:
        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        Path(args.out).write_text(md, encoding="utf-8")
    print(md)

    if args.verdict_file:
        cases = {(r["suite"], r["case_id"]) for r in results}
        failed = {(r["suite"], r["case_id"]) for r in results if not r["passed"]}
        Path(args.verdict_file).parent.mkdir(parents=True, exist_ok=True)
        Path(args.verdict_file).write_text(json.dumps({
            "result": verdict.label, "code": verdict.code, "message": verdict.message,
            "cases": len(cases), "failed_cases": len(failed), "metric_checks": len(results),
        }, indent=2), encoding="utf-8")

    if os.getenv("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as fh:
            fh.write(f"result={verdict.label}\nexit_code={verdict.code}\n")
    return verdict.code if args.exit_with_verdict else 0


if __name__ == "__main__":
    raise SystemExit(main())
