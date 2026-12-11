<!-- ai-eval-report -->
## AI eval results (full)

**❌ FAILED**: 4 case(s) scored below threshold.

16 cases · 47 metric checks

### agent

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Task Completion | 0.53 | 0.7 | ❌ 2/4 |
| Tool Correctness | 1.00 | 1.0 | ✅ 4/4 |

### chatbot

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Answer Relevancy | 1.00 | 0.65 | ✅ 5/5 |
| Correctness | 0.86 | 0.6 | ❌ 4/5 |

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
| agent / `status-and-refund` | Task Completion | 0.40 | The system incorrectly reported the order status as 'in transit, arriving Dec 8' for an order that was already delivered 10 days ago, which contradicts the given information. However, it correctly calculated the refund amount of $40.00 for the delivered item. Due to the significant inaccuracy in the order status, the alignment with the desired task is only partial. |
| agent / `unknown-order` | Task Completion | 0.00 | The system did not find the status of order Z999, which means the task was not achieved at all. |
| chatbot / `off-topic-decline` | Correctness | 0.30 | The actual output is a generic refusal without specifying the limited scope of support mentioned in the expected output, such as orders, shipping, refunds, and accounts. It fails to include the key contextual detail that the refusal is based on topic limitations, which is present in the expected output. As a result, it does not fully align with the expected behavior. |
| rag / `unknown-answer` | Contextual Precision | 0.00 | The score is 0.00 because both nodes are irrelevant to the input question about shipping to Mars. The first node discusses shipping times and costs without mentioning Mars or extraterrestrial locations, and the second node talks about express shipping details with no reference to space or Mars. Since all retrieved nodes are irrelevant and ranked higher than any potentially relevant ones, the contextual precision is the lowest possible. |
| rag / `unknown-answer` | Contextual Recall | 0.00 | The score is 0.00 because the sentence 'The assistant says it doesn't know, because the policies don't cover it.' cannot be attributed to any of the nodes in the retrieval context. The nodes in the retrieval context (1st node: 'Shipping: Standard shipping takes 3-5 business days...', 2nd node: 'Express shipping costs $15...') only discuss shipping times and costs, and contain no information about policies or knowledge limitations. |
| rag / `unknown-answer` | Contextual Relevancy | 0.00 | The score is 0.00 because the retrieval context only mentions standard shipping within Earth-based locations and does not address shipping to Mars, with no relevant statements provided to support interplanetary delivery. |

</details>

[Full run and artifacts](https://github.com/K11-Software-Solutions/ai-eval-framework/actions/runs/48835875346)
