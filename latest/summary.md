<!-- ai-eval-report -->
## AI eval results (full)

**❌ FAILED**: 2 case(s) scored below threshold.

17 cases · 43 metric checks

### agent

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Expected behaviour | 1.00 | 0.6 | ✅ 2/2 |
| Task Completion | 0.95 | 0.7 | ✅ 2/2 |
| Tool Correctness | 1.00 | 1.0 | ✅ 4/4 |

### chatbot

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Answer Relevancy | 0.86 | 0.65 | ❌ 3/4 |
| Correctness | 1.00 | 0.6 | ✅ 4/4 |
| Expected behaviour | 1.00 | 0.6 | ✅ 2/2 |

### chatbot-conversation

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Knowledge Retention | 0.83 | 0.7 | ❌ 1/2 |
| Role Adherence | 1.00 | 0.7 | ✅ 2/2 |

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
| chatbot / `support-hours` | Answer Relevancy | 0.43 | The score is 0.43 because the response repeatedly focuses on the AI's own capabilities instead of addressing the user's question about when a human agent is available, making much of the content irrelevant. However, it is not lower because it may still acknowledge the request for a human, even if it doesn't fully answer it. |
| chatbot-conversation / `remembers-name-and-order` | Knowledge Retention | 0.67 | The score is 0.67 because the LLM mentions a lamp order from 10 days ago, but no such order is present in the Previous Knowledge, introducing new, unsupported information. |

</details>

[Full run and artifacts](https://github.com/K11-Software-Solutions/ai-eval-framework/actions/runs/53226188116)
