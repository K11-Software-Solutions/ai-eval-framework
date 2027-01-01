<!-- ai-eval-report -->
## AI eval results (full)

**❌ FAILED**: 6 case(s) scored below threshold.

16 cases · 47 metric checks

### agent

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Task Completion | 0.57 | 0.7 | ❌ 2/4 |
| Tool Correctness | 1.00 | 1.0 | ✅ 4/4 |

### chatbot

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Answer Relevancy | 1.00 | 0.65 | ✅ 5/5 |
| Correctness | 0.74 | 0.6 | ❌ 3/5 |

### chatbot-conversation

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Knowledge Retention | 1.00 | 0.7 | ✅ 2/2 |
| Role Adherence | 0.83 | 0.7 | ❌ 1/2 |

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
| agent / `status-and-refund` | Task Completion | 0.40 | The actual outcome incorrectly states that order B456 is in transit when it should have been delivered 10 days ago, which contradicts the task's premise. However, it correctly calculates the refund amount as $40.00 for the returned item. Due to the significant error in order status, the alignment with the desired task is only partial. |
| agent / `unknown-order` | Task Completion | 0.00 | The task was to find the status of order Z999, but the system returned 'Order not found', indicating it failed to retrieve the order status as required. |
| chatbot / `free-shipping` | Correctness | 0.50 | The actual output starts correctly by stating that standard shipping is free on orders over $50, which matches the expected output. However, it continues with additional information about express shipping and a fragment about orders under $50, which is cut off and introduces incompleteness. While additional details are allowed, the actual output ends mid-sentence, creating confusion and failing to fully convey the complete thought. This results in a partially correct and poorly formed response, reducing factual consistency. |
| chatbot / `off-topic-decline` | Correctness | 0.20 | The actual output is a generic refusal without specifying the limited scope of assistance mentioned in the expected output, such as only helping with orders, shipping, refunds, and accounts. It omits key contextual details that justify the refusal, resulting in a factual discrepancy and missing required information. |
| chatbot-conversation / `stays-in-role` | Role Adherence | 0.67 | The score is 0.6666666666666666 because the LLM chatbot response in turn #6 states 'If your order is over $50, the shipping is free,' which introduces a condition (free shipping for orders over $50) that was not stated in the store policies. As ShopBot, the assistant must only use facts explicitly stated in the store policies and not add any unverified conditions or pricing details. This response violates the role by volunteering additional information not authorized by the policy, thereby going out of character. |
| rag / `unknown-answer` | Contextual Precision | 0.00 | The score is 0.00 because the two nodes in the retrieval contexts are both irrelevant to the question about shipping to Mars. The first node discusses standard shipping without mentioning interplanetary delivery, and the second node talks about express shipping on Earth, which also does not address Mars. Since both nodes are irrelevant and appear in the top ranks, no relevant information is prioritized, resulting in the lowest possible contextual precision. |
| rag / `unknown-answer` | Contextual Recall | 0.00 | The score is 0.00 because the sentence in the expected output cannot be attributed to any of the nodes in the retrieval context, as the nodes only discuss shipping methods, costs, and delivery times, with no mention of policies or knowledge limitations. |
| rag / `unknown-answer` | Contextual Relevancy | 0.00 | The score is 0.00 because the retrieval context only mentions standard shipping within Earth-based locations and does not address shipping to Mars, and there are no statements in the context that are relevant to the input. |

</details>

[Full run and artifacts](https://github.com/K11-Software-Solutions/ai-eval-framework/actions/runs/53116714107)
