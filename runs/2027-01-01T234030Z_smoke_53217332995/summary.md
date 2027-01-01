<!-- ai-eval-report -->
## AI eval results (smoke)

**❌ FAILED**: 1 case(s) scored below threshold.

7 cases · 20 metric checks

### agent

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Task Completion | 0.95 | 0.7 | ✅ 2/2 |
| Tool Correctness | 1.00 | 1.0 | ✅ 2/2 |

### chatbot

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Answer Relevancy | 0.83 | 0.65 | ✅ 2/2 |
| Correctness | 1.00 | 0.6 | ✅ 2/2 |

### chatbot-conversation

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Knowledge Retention | 0.67 | 0.7 | ❌ 0/1 |
| Role Adherence | 1.00 | 0.7 | ✅ 1/1 |

### rag

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Answer Relevancy | 1.00 | 0.65 | ✅ 2/2 |
| Contextual Precision | 1.00 | 0.7 | ✅ 2/2 |
| Contextual Recall | 1.00 | 0.7 | ✅ 2/2 |
| Contextual Relevancy | 0.83 | 0.5 | ✅ 2/2 |
| Faithfulness | 1.00 | 0.7 | ✅ 2/2 |

<details><summary>Failure details</summary>

| Suite / case | Metric | Score | Reason |
|---|---|---|---|
| chatbot-conversation / `remembers-name-and-order` | Knowledge Retention | 0.67 | The score is 0.67 because the LLM fails to retain and act on the previously established knowledge that the order is 10 days old, which exceeds the 7-day policy window. Despite this factual detail being available, the LLM incorrectly proceeds as if the claim could still be eligible, indicating partial but incomplete knowledge retention. |

</details>

[Full run and artifacts](https://github.com/K11-Software-Solutions/ai-eval-framework/actions/runs/53217332995)
