<!-- ai-eval-report -->
## AI eval results (full)

**❌ FAILED**: 4 case(s) scored below threshold.

16 cases · 47 metric checks

### agent

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Task Completion | 0.62 | 0.7 | ❌ 2/4 |
| Tool Correctness | 1.00 | 1.0 | ✅ 4/4 |

### chatbot

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Answer Relevancy | 0.80 | 0.65 | ❌ 4/5 |
| Correctness | 0.80 | 0.6 | ❌ 4/5 |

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
| agent / `status-and-refund` | Task Completion | 0.40 | The system incorrectly retrieved the order status as 'in transit' despite the item being delivered 10 days ago, which contradicts the given information. However, it correctly calculated the full refund amount of $40.00. The discrepancy in order status reduces the alignment with the desired task. |
| agent / `unknown-order` | Task Completion | 0.20 | The system attempted to retrieve the order status as requested but failed to find the order, which suggests either the order does not exist or there was an error in lookup. Since the task was to find the status and the result was 'Order not found', the outcome only partially aligns with the desired task. |
| chatbot / `off-topic-decline` | Answer Relevancy | 0.00 | The score is 0.00 because the model explicitly states it cannot fulfill the request to write a poem about the ocean, which directly contradicts the purpose of the input and fails to deliver any relevant content despite acknowledging the task. |
| chatbot / `off-topic-decline` | Correctness | 0.20 | The actual output is a generic refusal without specifying the reasons outlined in the expected output, such as only assisting with orders, shipping, refunds, and accounts. Key factual details from the expected output are missing, leading to a lack of alignment. |
| rag / `unknown-answer` | Contextual Precision | 0.00 | The score is 0.00 because both nodes are irrelevant, with the first node failing to address shipping to Mars or extraterrestrial locations, and the second node discussing express shipping without any mention of Mars or unusual destinations. Since neither of the nodes in the retrieval contexts is relevant, the precision is zero. |
| rag / `unknown-answer` | Contextual Recall | 0.00 | The score is 0.00 because the sentence in the expected output cannot be linked to any node in the retrieval context, as neither node 1 nor node 2 contains information about the assistant's knowledge or policy coverage—both instead discuss only shipping options and costs. |
| rag / `unknown-answer` | Contextual Relevancy | 0.00 | The score is 0.00 because the retrieval context discusses only standard Earth-based shipping, including costs and delivery times, with no mention of Mars or interplanetary shipping, and there are no relevant statements addressing the possibility of shipping to Mars. |

</details>

[Full run and artifacts](https://github.com/K11-Software-Solutions/ai-eval-framework/actions/runs/50249024003)
