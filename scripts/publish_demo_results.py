"""Add one eval run's reports to the demo-results branch checkout and rebuild its index.

    python scripts/publish_demo_results.py REPORTS_DIR RESULTS_DIR --eval-set smoke

Layout written into RESULTS_DIR:
    README.md                          index of every run, newest first
    latest/                            copy of the most recent run
    runs/<UTC time>_<set>_<run id>/    summary.md, ai-eval-results.json, verdict.json, meta.json

Standard library only, so the publish job needs no installs. Run metadata comes from
the GitHub Actions environment (GITHUB_RUN_ID, GITHUB_SHA, ...).
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
from datetime import datetime, timezone
from pathlib import Path

FILES = ("summary.md", "ai-eval-results.json", "verdict.json")
ICONS = {"passed": "✅", "failed": "❌", "error": "⚠️"}


def _run_url(env) -> str | None:
    if env.get("GITHUB_RUN_ID") and env.get("GITHUB_REPOSITORY"):
        server = env.get("GITHUB_SERVER_URL", "https://github.com")
        return f"{server}/{env['GITHUB_REPOSITORY']}/actions/runs/{env['GITHUB_RUN_ID']}"
    return None


def publish(reports: Path, dest: Path, eval_set: str, now: datetime | None = None,
            env: dict | None = None) -> Path | None:
    """Copy the run into dest/runs/<name>/ and dest/latest/. Returns the run dir, or None
    when the run recorded no scores (e.g. evals skipped or errored before any metric)."""
    env = os.environ if env is None else env
    if not (reports / "ai-eval-results.json").exists():
        print(f"No ai-eval-results.json in {reports}: nothing to publish.")
        return None

    now = now or datetime.now(timezone.utc)
    run_id = env.get("GITHUB_RUN_ID", "local")
    run_dir = dest / "runs" / f"{now:%Y-%m-%dT%H%M%SZ}_{eval_set}_{run_id}"
    run_dir.mkdir(parents=True, exist_ok=True)
    for name in FILES:
        if (reports / name).exists():
            shutil.copy2(reports / name, run_dir / name)
    (run_dir / "meta.json").write_text(json.dumps({
        "timestamp": now.isoformat(timespec="seconds"),
        "eval_set": eval_set,
        "run_id": run_id,
        "run_url": _run_url(env),
        "sha": env.get("GITHUB_SHA"),
        "event": env.get("GITHUB_EVENT_NAME"),
    }, indent=2), encoding="utf-8")

    latest = dest / "latest"
    if latest.exists():
        shutil.rmtree(latest)
    shutil.copytree(run_dir, latest)

    write_index(dest, _repo_url(env))
    return run_dir


def _load(path: Path) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}


def _repo_url(env) -> str | None:
    if env.get("GITHUB_REPOSITORY"):
        return f"{env.get('GITHUB_SERVER_URL', 'https://github.com')}/{env['GITHUB_REPOSITORY']}"
    return None


def write_index(dest: Path, repo_url: str | None = None) -> None:
    framework = f"[ai-eval-framework]({repo_url})" if repo_url else "ai-eval-framework"
    rows = []
    for run_dir in sorted((dest / "runs").glob("*"), reverse=True):
        if not run_dir.is_dir():
            continue
        meta, verdict = _load(run_dir / "meta.json"), _load(run_dir / "verdict.json")
        result = verdict.get("result", "unknown")
        failed = f"{verdict['failed_cases']}/{verdict['cases']}" if "cases" in verdict else "—"
        sha = (meta.get("sha") or "")[:7] or "—"
        run = f"[#{meta.get('run_id')}]({meta['run_url']})" if meta.get("run_url") else meta.get("run_id", "—")
        rows.append(
            f"| {meta.get('timestamp', run_dir.name)[:16].replace('T', ' ')} | {meta.get('eval_set', '—')} "
            f"| {ICONS.get(result, '❔')} {result} | {failed} | `{sha}` | {run} "
            f"| [summary](runs/{run_dir.name}/summary.md) |"
        )

    lines = [
        "# Demo eval results",
        "",
        (
            f"Scores from the {framework} demo apps (chatbot, RAG, agent), "
            "added automatically by CI after scheduled, manual and `main` runs. "
            "The demo data is made up, so full answers and judge reasons are included."
        ),
        "",
        "**Latest run:** [summary](latest/summary.md) · [raw scores](latest/ai-eval-results.json)",
        "",
        "| Date (UTC) | Set | Verdict | Failed cases | Commit | Run | Details |",
        "|---|---|---|---|---|---|---|",
        *rows,
        "",
    ]
    (dest / "README.md").write_text("\n".join(lines), encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("reports", type=Path, help="Directory with the run's report files")
    p.add_argument("dest", type=Path, help="Checkout of the demo-results branch")
    p.add_argument("--eval-set", default="smoke")
    args = p.parse_args(argv)
    run_dir = publish(args.reports, args.dest, args.eval_set)
    if run_dir:
        print(f"Published {run_dir.relative_to(args.dest)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
