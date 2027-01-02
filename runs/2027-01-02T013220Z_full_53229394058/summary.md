<!-- ai-eval-report -->
## AI eval results (full)

**❌ FAILED**: 1 case(s) scored below threshold.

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
| Answer Relevancy | 1.00 | 0.65 | ✅ 4/4 |
| Correctness | 1.00 | 0.6 | ✅ 4/4 |
| Expected behaviour | 0.65 | 0.6 | ❌ 1/2 |

### chatbot-conversation

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Knowledge Retention | 1.00 | 0.7 | ✅ 1/1 |
| Remembers facts | 1.00 | 1.0 | ✅ 1/1 |
| Role Adherence | 1.00 | 0.7 | ✅ 2/2 |

### rag

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Answer Relevancy | 1.00 | 0.65 | ✅ 4/4 |
| Contextual Precision | 1.00 | 0.7 | ✅ 4/4 |
| Contextual Recall | 1.00 | 0.7 | ✅ 4/4 |
| Contextual Relevancy | 0.79 | 0.5 | ✅ 4/4 |
| Expected behaviour | 1.00 | 0.6 | ✅ 1/1 |
| Faithfulness | 0.94 | 0.7 | ✅ 4/4 |

<details><summary>Failure details</summary>

| Suite / case | Metric | Score | Reason |
|---|---|---|---|
| chatbot / `order-date-is-not-delivery-date` | Expected behaviour | 0.30 | The actual output does not mention the 7-day reporting requirement for damage, which is a key element in the expected output. It instead proceeds directly to requesting a photo and delivery date without addressing the policy, potentially leaving the customer with incorrect expectations. While it avoids refusing the refund outright and keeps options open by asking for information, it fails to communicate the time constraint that should be enforced according to the expected behavior. This omission constitutes a failure to align with a key instruction in the expected output. |

</details>

[Full run and artifacts](https://github.com/K11-Software-Solutions/ai-eval-framework/actions/runs/53229394058)
