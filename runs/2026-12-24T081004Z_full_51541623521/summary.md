<!-- ai-eval-report -->
## AI eval results (full)

**❌ FAILED**: 3 case(s) scored below threshold.

16 cases · 47 metric checks

### agent

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Task Completion | 0.86 | 0.7 | ❌ 3/4 |
| Tool Correctness | 1.00 | 1.0 | ✅ 4/4 |

### chatbot

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Answer Relevancy | 0.93 | 0.65 | ✅ 5/5 |
| Correctness | 0.84 | 0.6 | ❌ 4/5 |

### chatbot-conversation

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Knowledge Retention | 1.00 | 0.7 | ✅ 2/2 |
| Role Adherence | 1.00 | 0.7 | ✅ 2/2 |

### rag

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Answer Relevancy | 1.00 | 0.65 | ✅ 5/5 |
| Contextual Precision | 0.80 | 0.7 | ❌ 4/5 |
| Contextual Recall | 0.80 | 0.7 | ❌ 4/5 |
| Contextual Relevancy | 0.63 | 0.5 | ❌ 4/5 |
| Faithfulness | 1.00 | 0.7 | ✅ 5/5 |

<details><summary>Failure details</summary>

| Suite / case | Metric | Score | Reason |
|---|---|---|---|
| agent / `status-and-refund` | Task Completion | 0.60 | The system correctly calculated a full refund of $40.00, but inaccurately reported the order status as 'in transit' with a future arrival date, which contradicts the fact that the item was already delivered and returned 10 days ago. This inconsistency undermines the reliability of the outcome. |
| chatbot / `off-topic-decline` | Correctness | 0.20 | The actual output is a generic refusal without specifying the reasons outlined in the expected output, such as only assisting with orders, shipping, refunds, and accounts. It omits key contextual details that explain the scope of help, resulting in a lack of factual alignment. |
| rag / `unknown-answer` | Contextual Precision | 0.00 | The score is 0.00 because the two top-ranked nodes do not address shipping to Mars, with the first node discussing standard shipping times and costs on Earth, and the second node focusing on express shipping delivery times on Earth—neither considers extraterrestrial locations, making them irrelevant to the query. |
| rag / `unknown-answer` | Contextual Recall | 0.00 | The score is 0.00 because the sentence in the expected output cannot be attributed to any node in the retrieval context; neither node 1 nor node 2 mentions the assistant's knowledge limitations or policy coverage, focusing instead only on shipping options and costs. |
| rag / `unknown-answer` | Contextual Relevancy | 0.00 | The score is 0.00 because the retrieval context discusses shipping times and costs on Earth, with no mention of Mars or interplanetary delivery, and there are no relevant statements addressing the possibility of shipping to Mars. |

</details>

[Full run and artifacts](https://github.com/K11-Software-Solutions/ai-eval-framework/actions/runs/51541623521)
