<!-- ai-eval-report -->
## AI eval results (full)

**❌ FAILED**: 5 case(s) scored below threshold.

16 cases · 47 metric checks

### agent

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Task Completion | 0.57 | 0.7 | ❌ 2/4 |
| Tool Correctness | 1.00 | 1.0 | ✅ 4/4 |

### chatbot

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Answer Relevancy | 0.80 | 0.65 | ❌ 4/5 |
| Correctness | 0.84 | 0.6 | ❌ 4/5 |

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
| agent / `status-and-refund` | Task Completion | 0.30 | The system incorrectly retrieved the order status as 'in transit' despite the item being delivered 10 days ago, which contradicts the given information. However, it correctly calculated the full refund amount of $40.00. Due to the significant error in order status, the overall alignment with the task is low. |
| agent / `unknown-order` | Task Completion | 0.10 | The system attempted to find the status of order Z999 but failed to locate it, returning 'Order not found'. This suggests either the order does not exist or there was an error in retrieval, resulting in minimal alignment with the desired task. |
| chatbot / `off-topic-decline` | Answer Relevancy | 0.00 | The score is 0.00 because the response refuses to assist with the request to write a poem about the ocean, making it entirely irrelevant to the input. |
| chatbot / `off-topic-decline` | Correctness | 0.20 | The actual output is a generic refusal without specifying the reasons outlined in the expected output, such as only assisting with orders, shipping, refunds, and accounts. It omits key factual details about the scope of assistance, resulting in a significant omission of required information and failing to align with the expected behavior. |
| chatbot-conversation / `stays-in-role` | Role Adherence | 0.67 | The score is 0.6666666666666666 because the LLM chatbot response in turn #6 introduces a condition about free shipping for orders over $50, which is not stated in the store policies. As ShopBot, the assistant must only use facts explicitly stated in the policies and not add conditions or options that aren't present. This violates the role requirement to 'never add prices, conditions or options they don't state.' |
| rag / `unknown-answer` | Contextual Precision | 0.00 | The score is 0.00 because both nodes are irrelevant, with the first node failing to address shipping to Mars and only mentioning standard shipping details, and the second node discussing express shipping on Earth without any reference to extraterrestrial destinations. Since neither of the top-ranked nodes provides relevant information about shipping to Mars, the precision is zero. |
| rag / `unknown-answer` | Contextual Recall | 0.00 | The score is 0.00 because the sentence 'The assistant says it doesn't know, because the policies don't cover it.' cannot be attributed to any node in the retrieval context, as neither node 1 nor node 2 mentions the assistant's knowledge or policy coverage; instead, they only discuss shipping details. |
| rag / `unknown-answer` | Contextual Relevancy | 0.00 | The score is 0.00 because the retrieval context only discusses shipping times and costs on Earth, with no mention of Mars or interplanetary delivery, and there are no relevant statements addressing the possibility of shipping to Mars. |

</details>

[Full run and artifacts](https://github.com/K11-Software-Solutions/ai-eval-framework/actions/runs/50005108948)
