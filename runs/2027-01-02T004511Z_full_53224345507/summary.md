<!-- ai-eval-report -->
## AI eval results (full)

**❌ FAILED**: 1 case(s) scored below threshold.

16 cases · 42 metric checks

### agent

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Expected behaviour | 1.00 | 0.6 | ✅ 1/1 |
| Task Completion | 0.77 | 0.7 | ❌ 2/3 |
| Tool Correctness | 1.00 | 1.0 | ✅ 4/4 |

### chatbot

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Answer Relevancy | 1.00 | 0.65 | ✅ 4/4 |
| Correctness | 1.00 | 0.6 | ✅ 4/4 |
| Expected behaviour | 1.00 | 0.6 | ✅ 1/1 |

### chatbot-conversation

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Knowledge Retention | 1.00 | 0.7 | ✅ 2/2 |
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
| agent / `status-and-refund` | Task Completion | 0.40 | The actual outcome contains conflicting and inaccurate information: it states the order is in transit while also referring to an item delivered 10 days ago. A delivered item cannot be in transit, indicating a logical inconsistency. While the refund amount of $40.00 is correctly calculated for a full refund, the confusion in order status undermines the accuracy and reliability of the response. |

</details>

[Full run and artifacts](https://github.com/K11-Software-Solutions/ai-eval-framework/actions/runs/53224345507)
