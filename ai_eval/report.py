"""Render eval results as Markdown for the GitHub job summary and PR comment.

    python -m ai_eval.report reports/ai-eval-results.json --out reports/summary.md
"""

from __future__ import annotations

import argparse
import json
import os
from collections import defaultdict
from pathlib import Path

MARKER = "<!-- ai-eval-report -->"


def _fmt(score) -> str:
    return "—" if score is None else f"{score:.2f}"


def _cell(text) -> str:
    return str(text or "").replace("|", "\\|").replace("\n", " ")


def render(results: list[dict], title: str = "AI eval results", run_url: str | None = None) -> str:
    out = [MARKER, f"## {title}", ""]
    if not results:
        out.append(
            "No eval results were recorded (tests skipped or did not run). "
            "If this is unexpected, check that the `HF_TOKEN` secret is set."
        )
        return "\n".join(out) + "\n"

    cases = defaultdict(list)
    for r in results:
        cases[(r["suite"], r["case_id"])].append(r)
    failed_cases = [k for k, rows in cases.items() if not all(r["passed"] for r in rows)]
    status = "✅ All passed" if not failed_cases else f"❌ {len(failed_cases)} of {len(cases)} cases failed"
    out += [f"**{status}** · {len(cases)} cases · {len(results)} metric checks", ""]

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
            icon = "✅" if passed == len(rows) else "❌"
            out.append(f"| {metric} | {_fmt(avg)} | {rows[0]['threshold']} | {icon} {passed}/{len(rows)} |")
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
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("results", help="JSON written by the ai_eval pytest plugin")
    p.add_argument("--out", help="Write Markdown here (default: stdout only)")
    p.add_argument("--title", default="AI eval results")
    args = p.parse_args(argv)

    path = Path(args.results)
    results = json.loads(path.read_text(encoding="utf-8")) if path.exists() else []

    run_url = None
    if os.getenv("GITHUB_RUN_ID"):
        run_url = f"{os.getenv('GITHUB_SERVER_URL')}/{os.getenv('GITHUB_REPOSITORY')}/actions/runs/{os.getenv('GITHUB_RUN_ID')}"

    md = render(results, title=args.title, run_url=run_url)
    if args.out:
        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        Path(args.out).write_text(md, encoding="utf-8")
    print(md)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
