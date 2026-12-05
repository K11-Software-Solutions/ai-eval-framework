import json
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
import publish_demo_results as pub

ENV = {"GITHUB_RUN_ID": "42", "GITHUB_REPOSITORY": "org/repo", "GITHUB_SERVER_URL": "https://github.com",
       "GITHUB_SHA": "abcdef1234567", "GITHUB_EVENT_NAME": "schedule"}


def _reports(tmp_path: Path, result="failed", name="reports") -> Path:
    d = tmp_path / name
    d.mkdir()
    (d / "summary.md").write_text("## AI eval results\n")
    (d / "ai-eval-results.json").write_text("[]")
    (d / "verdict.json").write_text(json.dumps({"result": result, "code": 1, "cases": 8, "failed_cases": 2}))
    return d


def test_publish_writes_run_latest_and_index(tmp_path):
    dest = tmp_path / "results"
    run = pub.publish(_reports(tmp_path), dest, "full",
                      now=datetime(2026, 12, 6, 2, 0, 5, tzinfo=timezone.utc), env=ENV)
    assert run.name == "2026-12-06T020005Z_full_42"
    assert {p.name for p in run.iterdir()} == {"summary.md", "ai-eval-results.json", "verdict.json", "meta.json"}
    assert json.loads((run / "meta.json").read_text())["run_url"] == "https://github.com/org/repo/actions/runs/42"
    assert (dest / "latest" / "summary.md").exists()

    index = (dest / "README.md").read_text(encoding="utf-8")
    assert "| 2026-12-06 02:00 | full | ❌ failed | 2/8 | `abcdef1` | [#42](" in index
    assert "(runs/2026-12-06T020005Z_full_42/summary.md)" in index
    assert "[ai-eval-framework](https://github.com/org/repo)" in index


def test_index_is_newest_first_and_latest_is_replaced(tmp_path):
    dest = tmp_path / "results"
    pub.publish(_reports(tmp_path, "failed", "r1"), dest, "smoke",
                now=datetime(2026, 12, 6, 1, tzinfo=timezone.utc), env={**ENV, "GITHUB_RUN_ID": "1"})
    pub.publish(_reports(tmp_path, "passed", "r2"), dest, "smoke",
                now=datetime(2026, 12, 7, 1, tzinfo=timezone.utc), env={**ENV, "GITHUB_RUN_ID": "2"})
    index = (dest / "README.md").read_text(encoding="utf-8")
    assert index.index("✅ passed") < index.index("❌ failed")
    assert json.loads((dest / "latest" / "meta.json").read_text())["run_id"] == "2"
    assert len(list((dest / "runs").iterdir())) == 2


def test_skips_runs_without_scores(tmp_path):
    empty = tmp_path / "reports"
    empty.mkdir()
    (empty / "summary.md").write_text("errored before any metric")
    assert pub.publish(empty, tmp_path / "results", "smoke", env=ENV) is None
    assert not (tmp_path / "results").exists()
