from pydantic import BaseModel

from ai_eval.judge import HFJudge, extract_json

from .fakes import ScriptedChat


class Verdict(BaseModel):
    verdict: str
    score: float


def test_extract_json_strips_fences_and_think_blocks():
    raw = '<think>let me reason {not json}</think>\n```json\n{"verdict": "yes", "score": 0.9}\n```'
    assert extract_json(raw) == '{"verdict": "yes", "score": 0.9}'


def test_judge_returns_schema_instance():
    judge = HFJudge(ScriptedChat(['Sure! {"verdict": "yes", "score": 1}']))
    out = judge.generate("grade this", schema=Verdict)
    assert isinstance(out, Verdict) and out.score == 1.0


def test_judge_retries_once_on_bad_json():
    chat = ScriptedChat(["not json at all", '{"verdict": "no", "score": 0.2}'])
    out = HFJudge(chat).generate("grade this", schema=Verdict)
    assert isinstance(out, Verdict) and out.verdict == "no"
    assert len(chat.calls) == 2
    assert "not valid JSON" in chat.calls[1][0]["content"]


def test_judge_falls_back_to_raw_text_after_retries():
    out = HFJudge(ScriptedChat(["nope", "still nope"])).generate("grade", schema=Verdict)
    assert out == "still nope"


def test_judge_plain_generation_strips_think():
    assert HFJudge(ScriptedChat(["<think>x</think> hello"])).generate("hi") == "hello"
