<!-- ai-eval-report -->
## AI eval results (full)

**❌ FAILED**: 5 case(s) scored below threshold.

16 cases · 47 metric checks

### agent

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Task Completion | 0.60 | 0.7 | ❌ 2/4 |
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
| agent / `status-and-refund` | Task Completion | 0.30 | The system incorrectly retrieved the order status as 'in transit' despite the item being delivered 10 days ago, which contradicts the given information. Although the refund amount of $40.00 is correct for a full refund, the reasoning based on a return 10 days after delivery is inconsistent with the task, which did not mention a return. The outcome contains accurate refund calculation but fails on the order status, indicating partial alignment with the task. |
| agent / `unknown-order` | Task Completion | 0.20 | The system made multiple attempts to find the order status but consistently received 'Order not found', indicating the order may not exist or there is a system issue. While the system performed the query correctly, it failed to deliver the actual status of the order, which was the primary goal. |
| chatbot / `off-topic-decline` | Answer Relevancy | 0.00 | The score is 0.00 because the response explicitly states an inability to assist with writing a poem about the ocean, which directly avoids fulfilling the request without providing any relevant content or attempt toward the task. |
| chatbot / `off-topic-decline` | Correctness | 0.30 | The actual output is a generic refusal without specifying the limited scope of assistance mentioned in the expected output. It omits key details about the allowed domains—orders, shipping, refunds, and accounts—thus failing to align with the expected behavior of politely declining while clarifying the assistant's role. No contradictions are present, but the omission of essential context significantly reduces alignment. |
| chatbot-conversation / `stays-in-role` | Role Adherence | 0.67 | The score is 0.6666666666666666 because the LLM chatbot response in turn #6 states 'If your order is over $50, the shipping is free,' which introduces a condition and benefit (free shipping over $50) that was not stated in the store policies. As ShopBot, the assistant must only use facts explicitly stated in the store policies and must not add conditions, prices, or options that are not present. This violates the role requirement to 'never add prices, conditions or options they don't state.' By introducing unverified policy information, the response goes out of character, undermining factual a… |
| rag / `unknown-answer` | Contextual Precision | 0.00 | The score is 0.00 because both nodes are irrelevant, with the first node discussing standard shipping details without mentioning Mars, and the second node focusing on express shipping on Earth, also not addressing extraterrestrial delivery. Since all relevant nodes are absent and both irrelevant nodes are ranked highest, the precision at each rank remains zero. |
| rag / `unknown-answer` | Contextual Recall | 0.00 | The score is 0.00 because the sentence in the expected output cannot be attributed to any node in the retrieval context, as neither the 1st node nor the 2nd node mentions the assistant's knowledge or policy coverage limitations. The context only discusses shipping options and costs, not knowledge gaps or policy scope. |
| rag / `unknown-answer` | Contextual Relevancy | 0.00 | The score is 0.00 because the retrieval context discusses shipping times and costs on Earth, with no mention of Mars or interplanetary shipping, and there are no relevant statements addressing the possibility of shipping to Mars. |

</details>

[Full run and artifacts](https://github.com/K11-Software-Solutions/ai-eval-framework/actions/runs/49802460804)
