# ai-eval-framework

Reusable evaluation framework for **AI applications**: chatbots, RAG systems and AI agents.
[DeepEval](https://github.com/confident-ai/deepeval) scores the outputs. [Hugging Face](https://huggingface.co) supplies every model: the judge, the apps under test and the embeddings. Evals run in **GitHub Actions** on every pull request and every night.

```
 goldens/*.json ──► demo app / your app ──► LLMTestCase ──► DeepEval metrics ──► scores
   (questions +         (HF models via         (input, output,     (judged by an      │
    expected answers)    Inference Providers)   context, tools)     HF model)          ▼
                                                                    job summary · PR comment
                                                                    JUnit XML · pass/fail gate
```

[![80-second explainer video](https://raw.githubusercontent.com/K11-Software-Solutions/ai-eval-framework/main/artifacts/ai-eval-framework-explainer-thumbnail.png)](https://github.com/K11-Software-Solutions/ai-eval-framework/blob/main/artifacts/ai-eval-framework-explainer.mp4)

*80-second explainer: [watch the video](https://github.com/K11-Software-Solutions/ai-eval-framework/blob/main/artifacts/ai-eval-framework-explainer.mp4) (MP4, no audio).*

📘 **New here? Read the [user manual](https://github.com/K11-Software-Solutions/ai-eval-framework/blob/main/artifacts/docs/USER_MANUAL.md)** for a step-by-step guide to evaluating your own app.

⭐ **Find it useful? [Star the repo](https://github.com/K11-Software-Solutions/ai-eval-framework)** so other teams can find it too.

## What's in the repo

| Path | What it is |
|---|---|
| `ai_eval/` | The framework package: model backends, HF judge, metric presets, `check()`, pytest plugin, report renderer |
| `demo_apps/` | Three demo AI apps for an imaginary store: `chatbot.py`, `rag.py`, `agent.py` (smolagents) |
| `goldens/` | Test data as JSON. QA can add cases without writing code |
| `tests/eval/` | Model-backed evals of the demo apps |
| `tests/unit/` | Offline tests of the framework itself. They use fake models and need no token |
| `ai-eval.config.yaml` | Models, backend and pass thresholds |
| `.github/workflows/ai-eval.yml` | CI for this repo |
| `.github/workflows/reusable-ai-eval.yml` | **Reusable workflow** that other org repos call |
| `examples/consumer-repo/` | Copy-paste starter for evaluating another app |
| `artifacts/` | Explainer video, [user manual](https://github.com/K11-Software-Solutions/ai-eval-framework/blob/main/artifacts/docs/USER_MANUAL.md) and [screenshots](https://github.com/K11-Software-Solutions/ai-eval-framework/blob/main/artifacts/screenshots) of the PR score comment |

## What gets measured

| App type | Metrics | Question each one answers |
|---|---|---|
| Chatbot (single answer) | Answer relevancy, Correctness (G-Eval) | Does the answer address the question, and does it match the expected answer? |
| Chatbot (conversation) | Knowledge retention, Role adherence | Does the bot remember earlier turns and stay in role? |
| RAG: retriever | Contextual precision, recall, relevancy | Were the right chunks found and ranked first, without noise? |
| RAG: generator | Faithfulness, Answer relevancy | Is the answer grounded in the retrieved context? |
| Agent | Tool correctness, Task completion | Did it call the right tools and finish the job? |

Each metric scores 0–1. A test fails when any metric is below its threshold in `ai-eval.config.yaml`.

## Verdicts

Every run ends with one of three verdicts. It appears at the top of the job summary and the PR comment, and as the reusable workflow's `result` output:

| Verdict | Exit code | Meaning | What to do |
|---|---|---|---|
| ✅ `passed` | 0 | Every metric met its threshold. Also used when nothing ran, e.g. no token on a fork PR | Nothing |
| ❌ `failed` | 1 | **Quality gate:** at least one metric scored below its threshold | Look at the failing cases. The app got worse, or the threshold is too strict |
| ⚠️ `error` | 2 | **The run couldn't judge quality:** a metric crashed (judge or provider down, bad model ID), a test failed before reaching a metric check, or pytest couldn't run | Fix the setup and re-run. This says nothing about answer quality |

`fail-on-threshold: false` turns quality failures into warnings. Errors always fail the job.

## Keeping answers out of public logs

Results normally include each case's input, the app's answer and the judge's reasoning, which makes failures easy to debug. In a **public** repo, logs, job summaries, PR comments and artifacts are visible to everyone.

With **redaction** on, only case IDs, scores, thresholds and a SHA-256 hash of each case's content are recorded. Pytest tracebacks are also turned off, and errors show only the exception type.

| Setting | Where |
|---|---|
| `redact-outputs: auto` (default) / `true` / `false` | Reusable workflow input. `auto` always redacts in a public repo; in a private repo the config file decides |
| `redact_outputs: true` | `ai-eval.config.yaml` |
| `AI_EVAL_REDACT=true` | Environment variable (overrides the config file) |

This repo turns redaction off because its demo data is made up. Leave it on for anything with real user questions.

## Setup (one time)

1. **Create a Hugging Face token.** Go to https://huggingface.co/settings/tokens, choose **Fine-grained**, and tick **"Make calls to Inference Providers"**.
2. **Add it as a GitHub secret** named `HF_TOKEN`. Add it in the org settings to share it with every repo, or in a single repo's settings: Settings → Secrets and variables → Actions.
3. Push. The **AI eval** workflow runs on PRs, on pushes to `main`, nightly at 02:00 UTC, and on demand from the Actions tab.

Each run produces:

- A pass/fail check on the PR.
- A score table in the **job summary**, also posted as one PR comment that is updated on each run.
- `reports/` artifacts: `junit.xml`, `ai-eval-results.json` (every score and the judge's reasoning), and `summary.md`.

![The AI eval score table posted as a PR comment](https://raw.githubusercontent.com/K11-Software-Solutions/ai-eval-framework/main/artifacts/screenshots/pr-3-eval-report-passed.png)

## Demo results history

Scheduled, manual and `main` runs add their scores to the **[`demo-results`](https://github.com/K11-Software-Solutions/ai-eval-framework/blob/main/../../tree/demo-results)** branch. Pull-request runs don't.

- **`README.md`:** an index of every run, newest first, with its verdict, failed cases, commit and a link to the Actions run.
- **`latest/`:** the most recent run.
- **`runs/<time>_<set>_<run id>/`:** each run's `summary.md`, `ai-eval-results.json` (every score and the judge's reasoning) and `verdict.json`.

Runs that recorded no scores are skipped, for example when the evals were skipped or errored before any metric ran. The branch keeps nightly commits out of `main`'s history. The demo data is made up, so nothing sensitive is published.

## Running locally

```bash
pip install -e ".[agents]"
export HF_TOKEN=hf_...            # PowerShell: $env:HF_TOKEN="hf_..."
pytest tests/unit                 # no token needed
pytest tests/eval                 # smoke set
AI_EVAL_SET=full pytest tests/eval
python -m ai_eval.report reports/ai-eval-results.json
```

**On your own GPU**, with no API calls:

```bash
pip install -e ".[agents,local]"
AI_EVAL_BACKEND=local AI_EVAL_JUDGE_MODEL=Qwen/Qwen2.5-7B-Instruct pytest tests/eval
```

## Using it from another repo

1. Copy `examples/consumer-repo/` into your repo.
2. Edit `call_my_app()` so it calls your app, either imported directly or through your staging API.
3. Fill `goldens.json` with real user questions. Mark a few with `"smoke": true`.
4. Add the `HF_TOKEN` secret.

The workflow it adds is only this:

```yaml
jobs:
  ai-eval:
    uses: K11-Software-Solutions/ai-eval-framework/.github/workflows/reusable-ai-eval.yml@v1
    with:
      tests-path: tests/ai_eval
    secrets:
      HF_TOKEN: ${{ secrets.HF_TOKEN }}
```

Inside a test you choose a metric preset and call `check()`:

```python
from ai_eval import check, load_config
from ai_eval.judge import make_judge
from ai_eval.metrics import rag_metrics          # or chatbot_metrics / agent_metrics / ...

check(test_case, rag_metrics(cfg, judge), suite="my-rag", case_id=golden["id"])
```

**If this repo is private**, other repos also need a token that can read it:

- **Calling the reusable workflow:** set *Settings → Actions → General → Access* to "Accessible from repositories in the organization".
- **Installing the package:** pass a `FRAMEWORK_TOKEN` secret, a fine-grained PAT with read access to this repo's contents.

**Versioning and pinning:**

- **`@v1`** follows compatible releases (`v1.x.y`), and the `v1` tag moves forward with each one. That's convenient, but a tag can be moved.
- **For fully controlled CI**, pin both the workflow and `framework-spec` to a full commit SHA, for example `reusable-ai-eval.yml@<sha> # v1.1.0` and `framework-spec: "ai-eval-framework[agents] @ git+https://github.com/K11-Software-Solutions/ai-eval-framework@<sha>"`.
- **This repo's own workflows** pin every third-party action to a commit SHA, and check out with `persist-credentials: false` so the token isn't left in the job's git config.

## Configuration

`ai-eval.config.yaml` sets the backend, eval set, models and thresholds. These environment variables override it:

| Env var | Purpose |
|---|---|
| `AI_EVAL_BACKEND` | `hf_api` (default, CI) or `local` |
| `AI_EVAL_SET` | `smoke` (PRs) or `full` (nightly) |
| `AI_EVAL_REDACT` | `true` to record only ids, scores and content hashes |
| `AI_EVAL_JUDGE_MODEL` / `AI_EVAL_APP_MODEL` / `AI_EVAL_EMBEDDING_MODEL` | Swap models without editing files |
| `AI_EVAL_CONFIG` | Use a different config file |

Tips:

- **Judge model:** use the strongest one you can afford, and keep it fixed so scores stay comparable over time.
- **Model availability:** providers change which models they serve. Check https://huggingface.co/inference/models, and change the model if a run fails with "model not supported".

## Cost and speed

- **What a run costs:** each metric makes 1–3 judge calls. The smoke set (8 cases) makes roughly 60–80 calls and takes a few minutes. The full set is about 2–3 times that.
- **Free credit:** Hugging Face gives accounts a small monthly Inference Providers credit. Beyond that, use is pay-as-you-go and billed to the token's account. Use `bill_to` in `InferenceClient` to bill an HF org instead.
- **Keeping cost down:** PRs run the smoke set and the nightly run uses the full set. Unit tests always run first and cost nothing.

## Troubleshooting

| Symptom | Fix |
|---|---|
| Verdict is `error` with `HfHubHTTPError` / `Timeout` | The provider or judge is unavailable. Re-run, or switch provider or model in the config |
| All eval tests skipped | `HF_TOKEN` isn't set (or isn't passed to a fork PR, which is expected) |
| `model ... is not supported by any provider you have enabled` | No provider serves that model right now. Pick one listed at https://huggingface.co/inference/models, or set `provider:` explicitly, in `ai-eval.config.yaml` |
| `402 Payment Required` · "Purchase pre-paid credits" | The HF account behind `HF_TOKEN` has no Inference Providers credit left. Add prepaid credits or subscribe to PRO. Every model call fails until then |
| 429 / rate limit | Retried automatically. If it persists, lower the case count or upgrade the HF plan |
| Judge scores look random | Use a bigger judge model. Small judges produce unreliable JSON and verdicts |
| Agent scores 0 on tool correctness | The app model may be too small for tool calling. Try a 7B+ instruct model |

## Contributing

Contributions are welcome: bug reports, new golden cases, metric presets and docs fixes. See [CONTRIBUTING.md](https://github.com/K11-Software-Solutions/ai-eval-framework/blob/main/CONTRIBUTING.md) for setup, the checks to run and PR guidelines.

## Support the project

If ai-eval-framework saves you time, **[give it a ⭐ on GitHub](https://github.com/K11-Software-Solutions/ai-eval-framework)**. Stars help other teams find it, and tell us it's worth building more.

## License

[Apache License 2.0](https://github.com/K11-Software-Solutions/ai-eval-framework/blob/main/LICENSE). It's the same license as DeepEval, `huggingface_hub` and smolagents.
