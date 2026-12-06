# ai-eval-framework user manual

A step-by-step guide to evaluating your own chatbot, RAG system or AI agent with ai-eval-framework in GitHub Actions.

**Version:** 1.2.x · **License:** Apache-2.0 · **Repo:** https://github.com/K11-Software-Solutions/ai-eval-framework

---

## Contents

1. [What the framework does](#1-what-the-framework-does)
2. [Key concepts](#2-key-concepts)
3. [Before you start](#3-before-you-start)
4. [Quick start: add evals to your repo](#4-quick-start-add-evals-to-your-repo)
5. [Writing golden cases](#5-writing-golden-cases)
6. [Writing eval tests](#6-writing-eval-tests)
7. [Metric presets](#7-metric-presets)
8. [Configuration](#8-configuration)
9. [Workflow reference](#9-workflow-reference)
10. [Reading the results](#10-reading-the-results)
11. [Keeping data private: redaction](#11-keeping-data-private-redaction)
12. [Running evals locally](#12-running-evals-locally)
13. [Versioning and pinning](#13-versioning-and-pinning)
14. [Cost and speed](#14-cost-and-speed)
15. [Troubleshooting](#15-troubleshooting)
16. [FAQ](#16-faq)

---

## 1. What the framework does

ai-eval-framework tests the **quality of AI answers** automatically, the way unit tests check code. On every pull request and every night it:

1. Sends test questions (**goldens**) to your app.
2. Collects the app's answers, plus any retrieved context or tool calls.
3. Has [DeepEval](https://github.com/confident-ai/deepeval) score each answer from 0 to 1, using a Hugging Face model as the **judge**.
4. Compares each score with a **threshold** you set.
5. Reports a verdict of `passed`, `failed` or `error`, posts a score table on the PR, and passes or fails the check.

```
goldens.json ─► your app ─► test case ─► DeepEval metrics ─► scores ─► verdict
 (questions)    (answers)   (answer,      (judged by an        │        PR comment
                             context,      HF model)           ▼        job summary
                             tool calls)                    thresholds   pass/fail check
```

It works with three kinds of app:

| App type | What gets checked |
|---|---|
| **Chatbot** | Is the answer relevant and correct? In a conversation, does it remember facts and stay in role? |
| **RAG** | Did retrieval find the right context? Is the answer faithful to that context? |
| **Agent** | Did it call the right tools? Did it complete the task? |

Every model comes from Hugging Face (open models through Inference Providers, or your own GPU), so you don't need an OpenAI key.

---

## 2. Key concepts

| Term | Meaning |
|---|---|
| **Golden** | One test case: a question plus what a good answer looks like. Stored as JSON. |
| **Smoke set** | Goldens marked `"smoke": true`. Pull requests run only these, so they're fast and cheap. |
| **Full set** | Every golden. Typically run nightly. |
| **Judge** | The LLM that scores answers. Use a strong model, ideally from a different family than your app. |
| **Metric** | One quality measure, such as Faithfulness, scored 0–1 by the judge. |
| **Threshold** | The minimum passing score for a metric, set in `ai-eval.config.yaml`. |
| **Metric preset** | A ready-made list of metrics for an app type, such as `rag_metrics()`. |
| **Verdict** | The result of the whole run: `passed`, `failed` (quality below a threshold) or `error` (quality couldn't be judged). |
| **Redaction** | Recording only case ids, scores and hashes, never the questions, answers or judge reasons. |

---

## 3. Before you start

You need:

- **A GitHub repository** containing your AI app, or one that can call it, for example through a staging API.
- **A Hugging Face account and token.** Create a fine-grained token at https://huggingface.co/settings/tokens with the **"Make calls to Inference Providers"** permission.
- **Inference Providers credit** on that account. Hugging Face gives a small free monthly credit. Larger runs need prepaid credit or a PRO plan. With no credit, every call fails with `402 Payment Required`.
- **Python 3.10+** if you also want to run evals on your machine.

> 🔐 **Never paste your token into code, issues, chat or commit messages.** Store it only as a GitHub secret or a local environment variable. If a token is ever exposed, revoke it at https://huggingface.co/settings/tokens and create a new one.

---

## 4. Quick start: add evals to your repo

This takes about 15 minutes. The [`examples/consumer-repo/`](../../examples/consumer-repo) folder has every file you need.

### Step 1: Copy the starter files

Copy these into your repo:

```
.github/workflows/ai-eval.yml      ← the workflow (calls the reusable one)
tests/ai_eval/test_my_rag.py       ← an eval test template
tests/ai_eval/goldens.json         ← your test cases
```

### Step 2: Connect the test to your app

Open `tests/ai_eval/test_my_rag.py` and fill in `call_my_app()`. It must return the answer and, for RAG, the retrieved chunks:

```python
def call_my_app(question: str) -> tuple[str, list[str]]:
    # Option A: import your pipeline directly
    from my_app.rag import answer_question
    result = answer_question(question)
    return result.answer, [doc.text for doc in result.sources]

    # Option B: call your staging API
    # r = requests.post("https://staging.example.com/ask", json={"q": question}, timeout=60)
    # return r.json()["answer"], r.json()["contexts"]
```

### Step 3: Write your goldens

Replace the examples in `goldens.json` with real questions your users ask. Mark 3–5 representative cases `"smoke": true`. See [section 5](#5-writing-golden-cases).

### Step 4: Add the secret

Go to your repo → **Settings → Secrets and variables → Actions → New repository secret**:

- **Name:** `HF_TOKEN`
- **Value:** your Hugging Face token

Or, from a terminal (it prompts for the value, so the token never appears in your shell history):

```bash
gh secret set HF_TOKEN
```

### Step 5: (Optional) Add a config file

Copy [`ai-eval.config.yaml`](../../ai-eval.config.yaml) to your repo root to choose models and thresholds. Without it, the framework uses the same built-in defaults.

### Step 6: Open a pull request

The **AI eval** check runs on the PR. When it finishes you'll see a score table in a PR comment and the verdict as a pass/fail check. See [section 10](#10-reading-the-results).

The whole workflow file is this short:

```yaml
name: AI eval

on:
  pull_request:
  schedule:
    - cron: "0 3 * * *"        # nightly full run
  workflow_dispatch:

permissions:
  contents: read
  pull-requests: write          # to post the score comment

jobs:
  ai-eval:
    uses: K11-Software-Solutions/ai-eval-framework/.github/workflows/reusable-ai-eval.yml@v1
    with:
      tests-path: tests/ai_eval
      requirements-file: requirements.txt   # your app's own dependencies
      eval-set: ${{ github.event_name == 'schedule' && 'full' || 'smoke' }}
    secrets:
      HF_TOKEN: ${{ secrets.HF_TOKEN }}
```

---

## 5. Writing golden cases

A goldens file is a **JSON list**. Each case needs a unique `id`. Add `"smoke": true` to cases that should run on every PR.

### Single-turn chatbot or RAG

```json
[
  {
    "id": "refund-window",
    "smoke": true,
    "input": "What is the refund window?",
    "expected_output": "Items can be returned for a full refund within 30 days of delivery."
  }
]
```

### Multi-turn conversation

```json
[
  {
    "id": "remembers-name-and-order",
    "smoke": true,
    "user_turns": [
      "Hi, I'm Priya. I ordered a lamp 10 days ago.",
      "It arrived broken. Can I get my money back?",
      "Thanks. Remind me, what's my name and how long ago did I order?"
    ]
  }
]
```

### Agent

```json
[
  {
    "id": "order-status",
    "smoke": true,
    "input": "What's the status of order A123?",
    "expected_tools": ["get_order_status"]
  }
]
```

You can add any other fields your test needs. The framework only requires `id`; `smoke` is optional.

### Tips for good goldens

- **Use real questions** from support tickets, search logs or user research, not ones you invented to be easy.
- **Write `expected_output` as the facts a correct answer must contain**, not the exact wording. The judge checks meaning, not text.
- **Cover the edges:** out-of-scope questions, ambiguous wording, questions your docs don't answer (expect "I don't know"), and multi-step requests.
- **Add a golden for every bug you fix**, so it can't come back.
- **Keep the smoke set small** (3–8 cases) and representative. It runs on every PR.
- **Don't put real customer data in goldens** in a public repo.

### Loading goldens in a test

```python
from ai_eval.goldens import golden_params, load_goldens

# As pytest parameters, one test per golden, named by id:
@pytest.mark.parametrize("golden", golden_params("tests/ai_eval/goldens.json", CFG.eval_set))
def test_something(golden): ...

# Or as a plain list:
cases = load_goldens("tests/ai_eval/goldens.json", "smoke")   # "smoke" or "full"
```

Duplicate ids are rejected with an error.

---

## 6. Writing eval tests

Eval tests are ordinary **pytest** tests. Each one:

1. Calls your app with a golden's input.
2. Builds a DeepEval test case from the answer.
3. Calls `check()` with a metric preset.

`check()` scores every metric, records the results for the report, and fails the test if any metric is below its threshold.

```python
check(test_case, metrics, *, suite="my-app", case_id=golden["id"])
```

| Argument | Meaning |
|---|---|
| `test_case` | A DeepEval `LLMTestCase` or `ConversationalTestCase` |
| `metrics` | A list of DeepEval metrics, usually a preset |
| `suite` | Group name shown in the report, such as `rag` or `support-bot` |
| `case_id` | The golden's id, shown in the report |
| `redact` | Optional. Overrides the redaction setting for this call |

### Shared setup (`conftest.py`)

Put the config and judge in a `conftest.py` next to your tests, so every test file shares them. Tests skip cleanly when no token is set, for example on PRs from forks.

```python
# tests/ai_eval/conftest.py
import pytest

from ai_eval import load_config
from ai_eval.judge import make_judge
from ai_eval.models import hf_token

CFG = load_config()


@pytest.fixture(scope="session")
def cfg():
    return CFG


@pytest.fixture(scope="session")
def judge():
    if CFG.backend == "hf_api" and not hf_token():
        pytest.skip("HF_TOKEN not set")
    return make_judge(CFG)
```

### Chatbot: single answer

```python
from deepeval.test_case import LLMTestCase
from ai_eval import check
from ai_eval.goldens import golden_params
from ai_eval.metrics import chatbot_metrics
from .conftest import CFG

@pytest.mark.parametrize("golden", golden_params("tests/ai_eval/chatbot.json", CFG.eval_set))
def test_chatbot(golden, cfg, judge):
    answer = my_bot.ask(golden["input"])
    tc = LLMTestCase(input=golden["input"], actual_output=answer,
                     expected_output=golden["expected_output"])
    check(tc, chatbot_metrics(cfg, judge), suite="chatbot", case_id=golden["id"])
```

### Chatbot: multi-turn conversation

`chatbot_role` is the bot's instructions (usually its system prompt). Role Adherence scores against it.

```python
from deepeval.test_case import ConversationalTestCase, Turn
from ai_eval.metrics import conversation_metrics

@pytest.mark.parametrize("golden", golden_params("tests/ai_eval/conversations.json", CFG.eval_set))
def test_conversation(golden, cfg, judge):
    transcript = my_bot.converse(golden["user_turns"])   # [{"role": "user"|"assistant", "content": ...}]
    tc = ConversationalTestCase(
        chatbot_role=MY_SYSTEM_PROMPT,
        turns=[Turn(role=m["role"], content=m["content"]) for m in transcript],
    )
    check(tc, conversation_metrics(cfg, judge), suite="conversation", case_id=golden["id"])
```

### RAG

Pass the retrieved chunks as `retrieval_context`. The retriever metrics need `expected_output` too.

```python
from ai_eval.metrics import rag_metrics

@pytest.mark.parametrize("golden", golden_params("tests/ai_eval/rag.json", CFG.eval_set))
def test_rag(golden, cfg, judge):
    answer, chunks = my_rag.answer(golden["input"])
    tc = LLMTestCase(input=golden["input"], actual_output=answer,
                     expected_output=golden["expected_output"], retrieval_context=chunks)
    check(tc, rag_metrics(cfg, judge), suite="rag", case_id=golden["id"])
```

To score only one half, use `retriever_metrics()` or `generator_metrics()` instead of `rag_metrics()`.

### Agent

Record which tools the agent called. For a **smolagents** agent, the adapter reads them from the agent's memory:

```python
from deepeval.test_case import LLMTestCase, ToolCall
from ai_eval.adapters import tool_calls_from_smolagents
from ai_eval.metrics import agent_metrics

@pytest.mark.parametrize("golden", golden_params("tests/ai_eval/agent.json", CFG.eval_set))
def test_agent(golden, cfg, judge):
    output = my_agent.run(golden["input"])
    tc = LLMTestCase(
        input=golden["input"],
        actual_output=str(output),
        tools_called=tool_calls_from_smolagents(my_agent),
        expected_tools=[ToolCall(name=n) for n in golden["expected_tools"]],
    )
    check(tc, agent_metrics(cfg, judge), suite="agent", case_id=golden["id"])
```

For any other agent framework, build the list yourself:

```python
tools_called = [ToolCall(name=c.name, input_parameters=c.args) for c in my_trace.tool_calls]
```

### Adding your own metric

`check()` accepts any DeepEval metric. Pass the framework's `judge` as the model, so it doesn't fall back to OpenAI:

```python
from deepeval.metrics import GEval
from deepeval.test_case import LLMTestCaseParams

politeness = GEval(
    name="Politeness",
    criteria="Is the answer polite and professional, without being curt or sarcastic?",
    evaluation_params=[LLMTestCaseParams.ACTUAL_OUTPUT],
    model=judge, threshold=0.7, async_mode=False,
)
check(tc, chatbot_metrics(cfg, judge) + [politeness], suite="chatbot", case_id=golden["id"])
```

---

## 7. Metric presets

All presets live in `ai_eval.metrics` and take `(cfg, judge)`. Thresholds come from the config.

| Preset | Metrics | Test case fields needed |
|---|---|---|
| `chatbot_metrics` | Answer Relevancy, Correctness | `input`, `actual_output`, `expected_output` |
| `conversation_metrics` | Knowledge Retention, Role Adherence | `turns`, `chatbot_role` |
| `retriever_metrics` | Contextual Precision, Contextual Recall, Contextual Relevancy | `input`, `expected_output`, `retrieval_context` |
| `generator_metrics` | Faithfulness, Answer Relevancy | `input`, `actual_output`, `retrieval_context` |
| `rag_metrics` | retriever + generator metrics | all of the above |
| `agent_metrics` | Tool Correctness, Task Completion | `input`, `actual_output`, `tools_called`, `expected_tools` |

What each metric asks:

| Metric | Config key | Default | Question it answers |
|---|---|---|---|
| Answer Relevancy | `answer_relevancy` | 0.65 | Is every statement in the answer relevant to the question? |
| Correctness | `correctness` | 0.6 | Does the answer agree with the expected facts? |
| Knowledge Retention | `knowledge_retention` | 0.7 | Does the bot remember what the user told it earlier? |
| Role Adherence | `role_adherence` | 0.7 | Does every reply stay within the bot's instructions? |
| Contextual Precision | `contextual_precision` | 0.7 | Are the relevant chunks ranked above irrelevant ones? |
| Contextual Recall | `contextual_recall` | 0.7 | Does the retrieved context contain everything the expected answer needs? |
| Contextual Relevancy | `contextual_relevancy` | 0.5 | How much of the retrieved context is relevant? |
| Faithfulness | `faithfulness` | 0.7 | Is every claim in the answer supported by the context, with no hallucinations? |
| Tool Correctness | `tool_correctness` | 1.0 | Did the agent call exactly the expected tools? |
| Task Completion | `task_completion` | 0.7 | Did the agent achieve what the user asked? |

### Choosing thresholds

- **Start with the defaults**, run the full set a few times, and look at the spread of scores.
- **Set each threshold just below what good answers consistently score**, so real regressions fail but normal variation passes.
- **Short answers score coarsely.** An answer with 3 statements can only score 0, 0.33, 0.67 or 1.0 on Answer Relevancy. That's why its default is 0.65.
- **Never lower a threshold just to get a green check.** Read the judge's reason first. It's often a real bug.

---

## 8. Configuration

All settings live in `ai-eval.config.yaml` at your repo root (or the path in the workflow's `config-file` input). Every setting has a default, so the file is optional.

```yaml
backend: hf_api          # hf_api (Inference Providers) or local (transformers on your GPU)
eval_set: smoke          # smoke or full
redact_outputs: false    # true = record ids, scores and hashes only

judge:                   # scores every answer
  model: Qwen/Qwen3-235B-A22B-Instruct-2507
  provider: auto
  max_tokens: 1024

app:                     # the model behind the demo apps (and your app, if you use make_chat_model)
  model: openai/gpt-oss-20b
  provider: auto
  max_tokens: 1024

embedding:
  model: sentence-transformers/all-MiniLM-L6-v2
  provider: hf-inference

thresholds:              # minimum passing score per metric (0–1)
  answer_relevancy: 0.65
  faithfulness: 0.7
  # ...any key from the table in section 7
```

### Environment variable overrides

Environment variables win over the file. That's useful for one-off experiments.

| Variable | Overrides |
|---|---|
| `AI_EVAL_BACKEND` | `backend` |
| `AI_EVAL_SET` | `eval_set` |
| `AI_EVAL_REDACT` | `redact_outputs` (`true` / `false`) |
| `AI_EVAL_JUDGE_MODEL` | `judge.model` |
| `AI_EVAL_APP_MODEL` | `app.model` |
| `AI_EVAL_EMBEDDING_MODEL` | `embedding.model` |
| `AI_EVAL_CONFIG` | path to the config file |
| `AI_EVAL_REPORT` | where the results JSON is written (default `reports/ai-eval-results.json`) |

### Choosing models

- **Judge:** use the strongest model you can afford, and **keep it fixed** so scores stay comparable over time. Prefer a different model family from your app, to avoid a model favouring its own style.
- **Availability:** providers change which models they serve. Check https://huggingface.co/inference/models. A model with no live provider fails every call with `model_not_supported`.
- **Provider:** `auto` picks one for you. Set a specific provider (for example `groq` or `together`) if you need consistent latency or pricing.

---

## 9. Workflow reference

`K11-Software-Solutions/ai-eval-framework/.github/workflows/reusable-ai-eval.yml`

### Inputs

| Input | Default | Description |
|---|---|---|
| `tests-path` | `tests/eval` | Path to your pytest eval tests |
| `eval-set` | `smoke` | `smoke` or `full` |
| `config-file` | `ai-eval.config.yaml` | Path to your config file |
| `python-version` | `3.11` | Python version for the run |
| `framework-spec` | `ai-eval-framework[agents] @ git+…@v1` | pip requirement for the framework. Pin it to the same ref as the workflow |
| `requirements-file` | *(none)* | Your app's own dependencies, installed before the evals run |
| `redact-outputs` | `auto` | `auto`, `true` or `false`. See [section 11](#11-keeping-data-private-redaction) |
| `comment-on-pr` | `true` | Post or update the score table as a PR comment |
| `fail-on-threshold` | `true` | Fail the job when quality is below a threshold. Errors always fail |
| `timeout-minutes` | `45` | Job timeout |

### Secrets

| Secret | Required | Description |
|---|---|---|
| `HF_TOKEN` | yes | Hugging Face token with "Make calls to Inference Providers" |
| `FRAMEWORK_TOKEN` | no | Only if the framework repo is private: a token that can read it |

### Output

| Output | Values |
|---|---|
| `result` | `passed`, `failed` or `error` |

Use it in a later job, for example to post to Slack only when quality drops:

```yaml
jobs:
  ai-eval:
    uses: K11-Software-Solutions/ai-eval-framework/.github/workflows/reusable-ai-eval.yml@v1
    with:
      fail-on-threshold: false          # report, but don't block
    secrets:
      HF_TOKEN: ${{ secrets.HF_TOKEN }}

  notify:
    needs: ai-eval
    if: needs.ai-eval.outputs.result == 'failed'
    runs-on: ubuntu-latest
    steps:
      - run: echo "AI quality dropped below threshold"   # replace with your alert
```

### What the workflow does

1. Checks out your repo and installs Python, the framework and your `requirements-file`.
2. Decides redaction (`auto` → on for public repos).
3. Runs `pytest <tests-path>` with the eval set and config.
4. Builds the score report and verdict from `reports/ai-eval-results.json` and the JUnit XML.
5. Uploads `reports/` as an artifact.
6. Posts or updates one PR comment.
7. Passes or fails the job according to the verdict.

---

## 10. Reading the results

### The PR comment

On pull requests, the framework posts **one comment** and updates it on every run, so the PR doesn't fill up with comments. It shows the verdict, then a table per suite with each metric's average score, threshold and how many cases passed.

**A passing run:**

![PR comment: all 20 metric checks passed](../screenshots/pr-3-eval-report-passed.png)

**A failing run.** The **Failure details** section names the case, the metric, the score and the judge's reason:

![PR comment: Role Adherence 0.33 below 0.7, with the judge's reason](../screenshots/pr-4-eval-report-failed.png)

In this real example, the judge caught the demo chatbot misspelling the customer's name and cutting off an answer mid-sentence.

### Verdicts and exit codes

| Verdict | Exit code | Meaning | What to do |
|---|---|---|---|
| ✅ `passed` | 0 | Every metric met its threshold | Nothing |
| ❌ `failed` | 1 | At least one metric scored below its threshold | Read the judge's reason and fix the app, or add a golden for the case |
| ⚠️ `error` | 2 | Quality couldn't be judged: the provider or judge was down, a metric crashed, a test failed before scoring, or setup failed | Re-run. If it persists, check the model, provider, credit and config |

`error` is kept separate from `failed` so that "the provider was down" never looks like "quality dropped".

### Other places to look

- **Job summary:** the same score table, on the workflow run's summary page.
- **`reports/` artifact**, downloadable from the run:
  - `ai-eval-results.json`: every score, threshold and judge reason, plus the input and answer (up to 1,500 characters) unless redacted.
  - `junit.xml`: standard test results.
  - `summary.md`: the Markdown report.
  - `verdict.json`: the verdict and counts.

### Debugging a failure

1. Open **Failure details** in the PR comment, or `ai-eval-results.json`.
2. Read the **judge's reason**. It quotes the part of the answer it objected to.
3. Compare the **actual answer** with the golden. Decide whether it's a real bug, a wrong golden, or a judge mistake.
4. **Real bug:** fix the prompt, retrieval or tool, and keep the golden.
5. **Wrong golden:** fix `expected_output`.
6. **Judge mistake** (rare with a strong judge): make the golden's expected output more explicit, or consider a stronger judge model.

---

## 11. Keeping data private: redaction

In a **public** repo, anyone can read workflow logs, job summaries, PR comments and artifacts. If your goldens or answers contain anything private, turn on redaction.

With redaction **on**, the framework records only:

- the suite and case id
- each metric's score, threshold and pass/fail
- a SHA-256 hash of the case content, so you can tell when a case changed
- for errors, only the exception type

It **never** records the input, the answer, the retrieved context or the judge's reasons, and pytest tracebacks are switched off.

| `redact-outputs` input | Behaviour |
|---|---|
| `auto` (default) | **On** in public repos. In private repos, `redact_outputs` in your config decides |
| `true` | Always on |
| `false` | Always off. Use only when the data is safe to publish, like the made-up demo data |

To see full details for a redacted failure, run the failing case locally ([section 12](#12-running-evals-locally)) with redaction off.

---

## 12. Running evals locally

```bash
pip install "ai-eval-framework[agents] @ git+https://github.com/K11-Software-Solutions/ai-eval-framework@v1"

export HF_TOKEN=hf_...                    # PowerShell: $env:HF_TOKEN="hf_..."
pytest tests/ai_eval                      # smoke set
AI_EVAL_SET=full pytest tests/ai_eval     # full set
pytest tests/ai_eval -k refund-window     # one golden, by id

python -m ai_eval.report reports/ai-eval-results.json    # print the score table
```

### On your own GPU, with no API calls

```bash
pip install "ai-eval-framework[agents,local] @ git+https://github.com/K11-Software-Solutions/ai-eval-framework@v1"
AI_EVAL_BACKEND=local AI_EVAL_JUDGE_MODEL=<a local instruct model> pytest tests/ai_eval
```

The `local` backend runs models with `transformers`. Small judges give unreliable scores, so use the largest model your GPU can hold.

### Report CLI options

```bash
python -m ai_eval.report RESULTS_JSON [--out summary.md] [--title "..."] [--junit junit.xml]
                         [--pytest-exit-code N] [--exit-with-verdict] [--verdict-file verdict.json]
```

`--exit-with-verdict` makes the command exit with 0 / 1 / 2 for passed / failed / error, which is useful in other CI systems.

---

## 13. Versioning and pinning

| Reference | Behaviour | Use when |
|---|---|---|
| `@v1` | Follows compatible `v1.x.y` releases automatically | You want fixes without editing workflows |
| `@v1.2.0` | Fixed release tag | You want to upgrade deliberately |
| `@<full commit SHA>` | Can never change | You need fully controlled, auditable CI |

When you pin, pin **both** the workflow and `framework-spec` to the same ref:

```yaml
uses: K11-Software-Solutions/ai-eval-framework/.github/workflows/reusable-ai-eval.yml@<sha>   # v1.2.0
with:
  framework-spec: "ai-eval-framework[agents] @ git+https://github.com/K11-Software-Solutions/ai-eval-framework@<sha>"
```

---

## 14. Cost and speed

- **Each metric makes 1–3 judge calls** per case.
- **A smoke set of about 8 cases** makes roughly 60–80 calls and takes a few minutes. A full set costs proportionally more.
- **Billing** goes to the account that owns `HF_TOKEN`. To bill a Hugging Face organization instead, use `bill_to` with `InferenceClient`.

Ways to keep cost down:

- Run the **smoke set on PRs** and the **full set nightly**.
- Keep the judge's `max_tokens` modest. Scores don't need long reasoning.
- Pair it with a replay-based gate such as [k11-rag-eval](https://github.com/marketplace/actions/k11-rag-eval), which makes no model calls, on every PR, and run live evals less often.

---

## 15. Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| All eval tests **skipped** | `HF_TOKEN` isn't set. Expected on PRs from forks, which don't get secrets | Add the secret. For forks, a maintainer runs the evals |
| Verdict `error` with `HfHubHTTPError` or `Timeout` | Provider or judge unavailable | Re-run. If it persists, change provider or model |
| `model ... is not supported by any provider you have enabled` | No provider serves that model now | Pick a model from https://huggingface.co/inference/models, or set `provider:` |
| `402 Payment Required` | No Inference Providers credit left | Add prepaid credit or subscribe to PRO |
| `429` / rate limit | Too many calls | Retried automatically. If it persists, reduce cases or upgrade the plan |
| **Tool choice is required, but model did not call a tool** | Provider forced tool use | Use framework v1.2.0+, which sets `tool_choice="auto"` |
| Agent scores **0** on Tool Correctness | App model too small for tool calling, or the tool list wasn't recorded | Use a stronger app model. Check `tools_called` is filled in |
| Scores **vary** between runs on the same code | LLM answers aren't deterministic | Use temperature 0 in your app if possible, a stronger judge, and thresholds with some margin |
| Answers **cut off** mid-sentence | The app's `max_tokens` is too low (reasoning models spend tokens thinking first) | Raise `max_tokens` |
| Judge scores look **random** | Judge too small | Use a bigger judge model |
| **No PR comment** | `comment-on-pr: false`, the caller lacks `pull-requests: write`, or it's not a PR event | Check the input and the workflow's `permissions` |
| `OPENAI_API_KEY` errors from a custom metric | The metric wasn't given the judge | Pass `model=judge` to every DeepEval metric |

---

## 16. FAQ

**Do I need an OpenAI key?**
No. The judge, the demo apps and the embeddings all use Hugging Face models.

**Can I evaluate an app that uses OpenAI, Anthropic or another provider?**
Yes. Your app can use any model. The framework only needs its answers. The judge still runs on Hugging Face.

**Can I use it outside GitHub Actions?**
Yes. It's a pytest plugin. Run `pytest` in any CI, then `python -m ai_eval.report ... --exit-with-verdict` to get the verdict as an exit code.

**How is it different from k11-rag-eval?**
[k11-rag-eval](https://github.com/marketplace/actions/k11-rag-eval) replays recorded answers: fast, free and deterministic, for RAG only. ai-eval-framework runs your app live and has an LLM judge score it, for chatbots, RAG and agents. Use k11-rag-eval as the gate on every PR and ai-eval-framework nightly and on prompt or model changes.

**Where can I see a working example?**
This repo evaluates its own three demo apps (`demo_apps/`) on every PR and nightly. Scores from scheduled runs are published to the [`demo-results`](https://github.com/K11-Software-Solutions/ai-eval-framework/tree/demo-results) branch.

**How do I contribute?**
See [CONTRIBUTING.md](../../CONTRIBUTING.md). New golden cases are plain JSON, so you don't need to write Python.

---

*If this framework helps you, please ⭐ [star the repo](https://github.com/K11-Software-Solutions/ai-eval-framework) so other teams can find it.*
