import json

import pytest
from deepeval.metrics import ToolCorrectnessMetric
from deepeval.test_case import ConversationalTestCase, LLMTestCase, ToolCall, Turn

from ai_eval import report, runner
from ai_eval.config import load_config
from ai_eval.judge import HFJudge

from .fakes import ScriptedChat

SECRET = "customer card ending 4242"


@pytest.fixture(autouse=True)
def clean_results():
    runner.RESULTS.clear()
    yield
    runner.RESULTS.clear()


def _metric():
    return ToolCorrectnessMetric(model=HFJudge(ScriptedChat([])), threshold=1.0, async_mode=False)


def _case(called):
    return LLMTestCase(input=f"Refund for {SECRET}?", actual_output=f"Refunded {SECRET}",
                       tools_called=[ToolCall(name=n) for n in called],
                       expected_tools=[ToolCall(name="calculate_refund")])


class _Boom:
    name, threshold = "Boom", 0.5

    def measure(self, *a, **k):
        raise RuntimeError(f"provider echoed {SECRET}")


# ------------------------------------------------------------------ redaction
def test_redacted_rows_and_messages_contain_no_case_text():
    with pytest.raises(AssertionError) as exc:
        runner.check(_case([]), [_metric(), _Boom()], suite="s", case_id="c1", redact=True)
    assert SECRET not in str(exc.value)

    dumped = json.dumps(runner.RESULTS)
    assert SECRET not in dumped
    assert all(r["redacted"] and len(r["content_sha256"]) == 64 for r in runner.RESULTS)
    assert runner.RESULTS[1]["error"] == "RuntimeError"  # exception type only

    md = report.render(runner.RESULTS)
    assert SECRET not in md and "redacted" in md


def test_unredacted_rows_keep_text_for_debugging():
    runner.check(_case(["calculate_refund"]), [_metric()], suite="s", case_id="c1", redact=False)
    assert SECRET in runner.RESULTS[0]["input"]


def test_hash_is_stable_and_covers_conversations():
    convo = ConversationalTestCase(turns=[Turn(role="user", content=SECRET)])
    runner.check(convo, [], suite="s", case_id="a", redact=True)
    a = runner._content_hash(convo)
    assert a == runner._content_hash(ConversationalTestCase(turns=[Turn(role="user", content=SECRET)]))
    assert a != runner._content_hash(ConversationalTestCase(turns=[Turn(role="user", content="other")]))


def test_redaction_follows_env_and_config(tmp_path, monkeypatch):
    f = tmp_path / "c.yaml"
    f.write_text("redact_outputs: true\n")
    monkeypatch.setenv("AI_EVAL_CONFIG", str(f))
    monkeypatch.delenv("AI_EVAL_REDACT", raising=False)
    assert runner.redaction_enabled() is True
    monkeypatch.setenv("AI_EVAL_REDACT", "false")
    assert runner.redaction_enabled() is False
    monkeypatch.setenv("AI_EVAL_REDACT", "maybe")
    with pytest.raises(ValueError):
        load_config()


# ------------------------------------------------------------------- verdicts
def _row(passed=True, error=None, case="c"):
    return {"suite": "s", "case_id": case, "metric": "m", "score": None if error else (1.0 if passed else 0.1),
            "threshold": 0.5, "passed": passed and not error, "error": error, "reason": None}


@pytest.mark.parametrize("rows,exit_code,junit,expected", [
    ([_row()], 0, (0, 0), report.PASSED),
    ([], 5, (0, 0), report.PASSED),                              # everything skipped (no token)
    ([_row(passed=False)], 1, (1, 0), report.QUALITY_FAILED),
    ([_row(error="HfHubHTTPError")], 1, (1, 0), report.ERROR),    # judge/provider down
    ([_row(passed=False), _row(error="X", case="d")], 1, (2, 0), report.ERROR),
    ([_row(passed=False)], 1, (2, 0), report.ERROR),              # a 2nd test failed before check()
    ([_row()], 1, (1, 1), report.ERROR),                          # fixture error in setup
    ([], 1, (0, 0), report.ERROR),                                # failed, nothing recorded
    ([_row()], 2, (0, 0), report.ERROR),                          # interrupted
    ([_row()], 4, (0, 0), report.ERROR),                          # usage error
])
def test_decide(rows, exit_code, junit, expected):
    assert report.decide(rows, exit_code, *junit).code == expected


def test_junit_counts(tmp_path):
    xml = tmp_path / "j.xml"
    xml.write_text(
        '<testsuites><testsuite>'
        '<testcase name="ok"/>'
        '<testcase name="bad"><failure message="x"/></testcase>'
        '<testcase name="setup"><error message="y"/></testcase>'
        '<testcase name="skip"><skipped/></testcase>'
        '</testsuite></testsuites>'
    )
    assert report.junit_counts(xml) == (2, 1)
    assert report.junit_counts(tmp_path / "missing.xml") == (0, 0)


def test_cli_exit_codes_and_github_output(tmp_path, monkeypatch):
    results = tmp_path / "r.json"
    gh_out = tmp_path / "gh_output"
    monkeypatch.setenv("GITHUB_OUTPUT", str(gh_out))
    monkeypatch.delenv("GITHUB_RUN_ID", raising=False)

    results.write_text(json.dumps([_row(passed=False)]))
    args = [str(results), "--pytest-exit-code", "1"]
    assert report.main(args) == 0  # report-only by default
    assert report.main([*args, "--exit-with-verdict"]) == 1

    results.write_text(json.dumps([_row(error="Timeout")]))
    verdict_file = tmp_path / "out" / "verdict.json"
    assert report.main([*args, "--exit-with-verdict", "--verdict-file", str(verdict_file)]) == 2
    assert "result=error" in gh_out.read_text()
    v = json.loads(verdict_file.read_text())
    assert v["result"] == "error" and v["code"] == 2 and v["cases"] == 1 and v["failed_cases"] == 1


def test_error_status_shown_in_markdown():
    md = report.render([_row(error="HfHubHTTPError")])
    assert "⚠️ ERROR" in md and "could not be judged" in md and "(1 errored)" in md
