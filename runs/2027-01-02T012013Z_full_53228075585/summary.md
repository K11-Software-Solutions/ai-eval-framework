<!-- ai-eval-report -->
## AI eval results (full)

**❌ FAILED**: 1 case(s) scored below threshold.

17 cases · 43 metric checks

### agent

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Expected behaviour | 1.00 | 0.6 | ✅ 2/2 |
| Task Completion | 0.88 | 0.7 | ✅ 2/2 |
| Tool Correctness | 1.00 | 1.0 | ✅ 4/4 |

### chatbot

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Answer Relevancy | 1.00 | 0.65 | ✅ 4/4 |
| Correctness | 0.97 | 0.6 | ✅ 4/4 |
| Expected behaviour | 1.00 | 0.6 | ✅ 2/2 |

### chatbot-conversation

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Knowledge Retention | 1.00 | 0.7 | ✅ 1/1 |
| Remembers facts | 1.00 | 1.0 | ✅ 1/1 |
| Role Adherence | 0.83 | 0.7 | ❌ 1/2 |

### rag

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Answer Relevancy | 1.00 | 0.65 | ✅ 4/4 |
| Contextual Precision | 1.00 | 0.7 | ✅ 4/4 |
| Contextual Recall | 1.00 | 0.7 | ✅ 4/4 |
| Contextual Relevancy | 0.79 | 0.5 | ✅ 4/4 |
| Expected behaviour | 1.00 | 0.6 | ✅ 1/1 |
| Faithfulness | 1.00 | 0.7 | ✅ 4/4 |

<details><summary>Failure details</summary>

| Suite / case | Metric | Score | Reason |
|---|---|---|---|
| chatbot-conversation / `remembers-name-and-order` | Role Adherence | 0.67 | The score is 0.6666666666666666 because the LLM chatbot response in turn #4 includes the statement 'We should politely decline to provide other info.', which is an internal instruction meant for the AI itself and not a natural part of customer support dialogue. This meta-level commentary is out of character for ShopBot, whose role is to act as a concise and polite customer-support assistant without revealing system prompts or self-referential directives. The rest of the response adheres to the role by correctly citing the 7-day damage policy and offering appropriate next steps, but this single… |

</details>

[Full run and artifacts](https://github.com/K11-Software-Solutions/ai-eval-framework/actions/runs/53228075585)
