<!-- ai-eval-report -->
## AI eval results (full)

**❌ FAILED**: 5 case(s) scored below threshold.

16 cases · 47 metric checks

### agent

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Task Completion | 0.53 | 0.7 | ❌ 2/4 |
| Tool Correctness | 1.00 | 1.0 | ✅ 4/4 |

### chatbot

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Answer Relevancy | 0.80 | 0.65 | ❌ 4/5 |
| Correctness | 0.72 | 0.6 | ❌ 3/5 |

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
| agent / `status-and-refund` | Task Completion | 0.30 | The system incorrectly retrieved the order status as 'in transit' despite the item being delivered 10 days ago, which contradicts the given information. While the refund amount of $40.00 is accurate for a full refund, the erroneous order status suggests a failure in accurately assessing the situation, reducing the alignment with the desired task. |
| agent / `unknown-order` | Task Completion | 0.10 | The system attempted to retrieve the order status but failed to find the order, which means the desired task of finding the status of order Z999 was not achieved. |
| chatbot / `express-shipping` | Correctness | 0.40 | The actual output omits the key fact about the cost of express shipping ($15), which is present in the expected output. While the delivery time for express shipping is correctly mentioned, the absence of pricing information represents a missing key fact. Additionally, the actual output introduces standard shipping details not present in the expected output, which, while not contradictory, do not align with the focused scope of the expected response. This results in a partial factual alignment with a significant omission. |
| chatbot / `off-topic-decline` | Answer Relevancy | 0.00 | The score is 0.00 because the response does not provide a poem about the ocean as requested; instead, it contains an apology and a statement of inability to assist, which are irrelevant to fulfilling the actual request. |
| chatbot / `off-topic-decline` | Correctness | 0.20 | The actual output is a generic refusal without specifying the reasons or scope of assistance, while the expected output includes a polite decline with a clear explanation of the supported domains. The actual output omits key facts about what the system can help with, leading to a lack of alignment with the expected response. |
| rag / `unknown-answer` | Contextual Precision | 0.00 | The score is 0.00 because the two nodes in the retrieval contexts, ranked first and second, both fail to address shipping to Mars and only discuss Earth-based shipping options, making them irrelevant to the query. |
| rag / `unknown-answer` | Contextual Recall | 0.00 | The score is 0.00 because the sentence 'The assistant says it doesn't know, because the policies don't cover it.' cannot be attributed to any node in the retrieval context, as neither node mentions the assistant's knowledge or policy coverage. 1st node: 'Shipping: Standard shipping takes 3-5 business days...', 2nd node: 'Express shipping costs $15...' |
| rag / `unknown-answer` | Contextual Relevancy | 0.00 | The score is 0.00 because the retrieval context discusses shipping costs and delivery times on Earth without mentioning Mars or interplanetary shipping, and there are no relevant statements addressing the possibility of shipping to Mars. |

</details>

[Full run and artifacts](https://github.com/K11-Software-Solutions/ai-eval-framework/actions/runs/50596206465)
