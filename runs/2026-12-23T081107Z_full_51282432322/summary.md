<!-- ai-eval-report -->
## AI eval results (full)

**❌ FAILED**: 7 case(s) scored below threshold.

16 cases · 47 metric checks

### agent

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Task Completion | 0.60 | 0.7 | ❌ 2/4 |
| Tool Correctness | 1.00 | 1.0 | ✅ 4/4 |

### chatbot

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Answer Relevancy | 0.90 | 0.65 | ❌ 4/5 |
| Correctness | 0.70 | 0.6 | ❌ 3/5 |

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
| Faithfulness | 0.80 | 0.7 | ❌ 4/5 |

<details><summary>Failure details</summary>

| Suite / case | Metric | Score | Reason |
|---|---|---|---|
| agent / `status-and-refund` | Task Completion | 0.30 | The system incorrectly retrieved the order status as 'in transit' despite the item being delivered 10 days ago, which contradicts the given information. Although it correctly calculated the refund amount of $40.00, the inaccurate order status significantly undermines the reliability of the outcome. |
| agent / `unknown-order` | Task Completion | 0.20 | The system attempted to find the status of order Z999 but returned 'Order not found', which may indicate either the order does not exist or there was a failure in retrieving it. Since the desired outcome was to obtain the status, and no valid status was provided, the alignment is low. |
| chatbot / `free-shipping` | Answer Relevancy | 0.50 | The score is 0.50 because the response partially addresses the question about free shipping but includes irrelevant details about express shipping cost and delivery time, which do not pertain to whether shipping is free. |
| chatbot / `express-shipping` | Correctness | 0.40 | The actual output omits the key fact about the cost of express shipping ($15), which is essential to the expected output's meaning. While it correctly states the delivery time for express shipping, it fails to mention pricing, a critical component of the expected response. No contradictions are present, but the missing information significantly reduces alignment. |
| chatbot / `off-topic-decline` | Correctness | 0.20 | The actual output is a generic refusal without specifying the reasons outlined in the expected output, such as only assisting with orders, shipping, refunds, and accounts. Key factual details from the expected output are missing, leading to a lack of alignment despite both being polite denials. |
| rag / `late-return` | Faithfulness | 0.00 | The score is 0.00 because the actual output incorrectly claims that 50% of the purchase price is given as store credit, while the retrieval context specifies that only returns between 31 and 60 days qualify for 50% store credit, without stating that store credit equals the full purchase price, leading to a direct contradiction. |
| rag / `unknown-answer` | Contextual Precision | 0.00 | The score is 0.00 because the two nodes in the retrieval contexts, ranked first and second, both fail to address shipping to Mars, with the first explicitly stating it does not cover extraterrestrial destinations and the second focusing only on express shipping without mentioning unusual locations like Mars. Since both nodes are irrelevant and occupy the top ranks, no relevant information is prioritized, resulting in the lowest possible contextual precision. |
| rag / `unknown-answer` | Contextual Recall | 0.00 | The score is 0.00 because the sentence in the expected output cannot be attributed to any node in the retrieval context, as neither the 1st nor the 2nd node mentions the assistant's knowledge limitations or policy coverage; the context only discusses shipping options and costs. |
| rag / `unknown-answer` | Contextual Relevancy | 0.00 | The score is 0.00 because the retrieval context only discusses shipping times and costs on Earth, with no mention of Mars or interplanetary delivery, making it entirely irrelevant to the input question about shipping to Mars. |

</details>

[Full run and artifacts](https://github.com/K11-Software-Solutions/ai-eval-framework/actions/runs/51282432322)
