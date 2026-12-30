<!-- ai-eval-report -->
## AI eval results (full)

**❌ FAILED**: 3 case(s) scored below threshold.

16 cases · 47 metric checks

### agent

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Task Completion | 0.72 | 0.7 | ❌ 3/4 |
| Tool Correctness | 1.00 | 1.0 | ✅ 4/4 |

### chatbot

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Answer Relevancy | 0.80 | 0.65 | ❌ 4/5 |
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
| agent / `status-and-refund` | Task Completion | 0.30 | The system incorrectly retrieved the order status as 'in transit' despite the item being delivered 10 days ago, which contradicts the given information. While the refund amount of $40.00 is accurate for a full refund, the erroneous order status undermines the reliability of the outcome, indicating a partial failure in task execution. |
| chatbot / `off-topic-decline` | Answer Relevancy | 0.00 | The score is 0.00 because the response acknowledges the request for a poem about the ocean but explicitly states it cannot assist, failing to deliver any part of the requested content. |
| chatbot / `off-topic-decline` | Correctness | 0.40 | The actual output is a generic refusal without specifying the reasons outlined in the expected output, such as only assisting with orders, shipping, refunds, and accounts. While both responses indicate a decline, the actual output omits key contextual details that explain the scope of assistance, resulting in a lack of alignment with the expected specificity. |
| rag / `unknown-answer` | Contextual Precision | 0.00 | The score is 0.00 because the top-ranked nodes do not address the possibility of shipping to Mars. The first node discusses shipping methods and times without mentioning Mars or space shipping, and the second node details express shipping but also fails to reference extraterrestrial destinations. Since both nodes are irrelevant and appear at the highest ranks, no relevant information is prioritized, resulting in the lowest possible contextual precision. |
| rag / `unknown-answer` | Contextual Recall | 0.00 | The score is 0.00 because the retrieval context does not contain any information related to the assistant not knowing or policies being silent on a topic; the 1st and 2nd nodes only discuss shipping options and costs, which do not support the expected output. |
| rag / `unknown-answer` | Contextual Relevancy | 0.00 | The score is 0.00 because the retrieval context only discusses Earth-based shipping with timeframes and costs, and explicitly does not address shipping to Mars, leaving no relevant statements to support the input query. |

</details>

[Full run and artifacts](https://github.com/K11-Software-Solutions/ai-eval-framework/actions/runs/52715253813)
