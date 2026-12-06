# Contributing to ai-eval-framework

Thanks for helping. Bug reports, new golden cases, metric presets, docs fixes and new model backends are all welcome.

If you find the framework useful, **[give it a ⭐ on GitHub](https://github.com/K11-Software-Solutions/ai-eval-framework)**. Stars help other teams find it.

## Ways to contribute

- **Report a bug:** open an issue with what you ran, what you expected and what happened. Include the verdict (`passed` / `failed` / `error`) and the relevant rows from `reports/ai-eval-results.json`. Remove any private data first.
- **Suggest a feature:** open an issue describing the problem it solves before writing a large change, so we can agree on the approach.
- **Add test cases:** goldens are plain JSON in `goldens/`, so you can add cases without writing Python. See [Adding golden cases](#adding-golden-cases).
- **Improve the docs:** typo fixes and clearer explanations can go straight to a pull request.

## Development setup

You need Python 3.10 or newer.

```bash
git clone https://github.com/K11-Software-Solutions/ai-eval-framework
cd ai-eval-framework
python -m venv .venv
source .venv/bin/activate          # PowerShell: .venv\Scripts\Activate.ps1
pip install -e ".[agents,dev]"
```

## Before you open a pull request

Run the same checks CI runs first. Neither needs a token or makes model calls:

```bash
ruff check .
pytest tests/unit
```

If your change affects scores (a prompt, a metric, a model, a threshold or a golden), also run the evals with your own Hugging Face token:

```bash
export HF_TOKEN=hf_...             # PowerShell: $env:HF_TOKEN="hf_..."
pytest tests/eval                  # smoke set
AI_EVAL_SET=full pytest tests/eval # full set
```

Pull requests from forks don't receive the repo's `HF_TOKEN`, so their model-backed evals are skipped in CI. A maintainer runs them before merging. Paste your local results in the PR if you have them.

## Pull request guidelines

- **Keep it focused:** one change per PR, with a description of what changed and why.
- **Add tests:** new framework code needs offline unit tests in `tests/unit/`. Use the fake models in `tests/unit/fakes.py` so tests run without a token or network.
- **Don't weaken a threshold to make a run pass.** If a threshold is wrong, explain why in the PR with the scores and the judge's reasoning.
- **Pin new GitHub Actions to a full commit SHA**, with the version in a comment, like the existing workflows.
- **Never commit secrets:** no tokens, `.env` files or real customer data in code, goldens or reports.
- **Update the README** when you change inputs, config keys, env vars or behaviour users rely on.

## Adding golden cases

Each file in `goldens/` is a JSON list. Every case needs a unique `id`. Mark a few representative cases with `"smoke": true`, because pull requests run only those.

```json
{
  "id": "refund-window-store-credit",
  "smoke": false,
  "input": "I bought headphones 40 days ago. Can I get my money back?",
  "expected_output": "Not a full refund, but you can get store credit within 60 days."
}
```

Look at the existing cases in the same file for the fields each suite uses, such as `user_turns` for conversations or `expected_tools` for the agent. `pytest tests/unit` checks that every golden file loads and that ids are unique.

## Versioning and releases

The project follows [semantic versioning](https://semver.org). Consumers pin `@v1`, so a change that breaks workflow inputs, config keys or the `check()` API needs a new major version. Maintainers bump `pyproject.toml` and `ai_eval/__init__.py`, tag `v1.x.y` and move the `v1` tag.

## Security

Please don't describe security problems in public issues. Open an issue asking for a private contact, without any details, and a maintainer will reach out.

## License

By contributing, you agree that your contributions are licensed under the [Apache License 2.0](LICENSE), the same license as the project.
