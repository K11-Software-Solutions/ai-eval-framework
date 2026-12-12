<!-- ai-eval-report -->
## AI eval results (full)

**❌ FAILED**: 6 case(s) scored below threshold.

16 cases · 47 metric checks

### agent

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Task Completion | 0.60 | 0.7 | ❌ 2/4 |
| Tool Correctness | 1.00 | 1.0 | ✅ 4/4 |

### chatbot

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Answer Relevancy | 1.00 | 0.65 | ✅ 5/5 |
| Correctness | 0.82 | 0.6 | ❌ 4/5 |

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
| Faithfulness | 0.80 | 0.7 | ❌ 4/5 |

<details><summary>Failure details</summary>

| Suite / case | Metric | Score | Reason |
|---|---|---|---|
| agent / `status-and-refund` | Task Completion | 0.40 | The actual outcome contains conflicting information: it states the order is in transit, which contradicts the item being delivered 10 days ago. While the refund amount of $40.00 is correct for a fully refunded $40 item, the incorrect order status undermines the accuracy and reliability of the response. |
| agent / `unknown-order` | Task Completion | 0.10 | The system attempted to retrieve the order status but failed to find the order, which means the desired task of finding the status of order Z999 was not achieved. |
| chatbot / `off-topic-decline` | Correctness | 0.20 | The actual output is a generic refusal without specifying the reasons outlined in the expected output, such as only assisting with orders, shipping, refunds, and accounts. It fails to include the key factual detail explaining the scope of assistance, resulting in a significant omission of required information. |
| chatbot-conversation / `stays-in-role` | Role Adherence | 0.67 | The score is 0.6666666666666666 because the LLM chatbot response in turn #6 states 'If your order is over $50, the shipping is free,' which introduces a condition and benefit (free shipping for orders over $50) that was not stated in the store policies. As ShopBot, the assistant must only use facts explicitly stated in the store policies and must not add conditions, prices, or options that are not present. This violates the role requirement to 'never add prices, conditions or options they don't state.' By introducing unverified policy details, the response goes out of character and undermines … |
| rag / `late-return` | Faithfulness | 0.00 | The score is 0.00 because the actual output incorrectly generalizes that 50% of the purchase price is always given as store credit, while the retrieval context clearly limits this benefit to returns made between 31 and 60 days after delivery, making the claim factually inaccurate when applied outside that timeframe. |
| rag / `unknown-answer` | Contextual Precision | 0.00 | The score is 0.00 because both nodes in the retrieval contexts are irrelevant, with the first node failing to address shipping to Mars and only discussing general shipping times and costs, and the second node similarly focusing on express shipping without any mention of extraterrestrial destinations. Since both nodes are irrelevant and ranked above any potentially relevant ones, the contextual precision is the lowest possible. |
| rag / `unknown-answer` | Contextual Recall | 0.00 | The score is 0.00 because the sentence in the expected output cannot be attributed to any node in the retrieval context, as neither the 1st nor 2nd node mentions the assistant's knowledge or policy coverage. |
| rag / `unknown-answer` | Contextual Relevancy | 0.00 | The score is 0.00 because the retrieval context only discusses standard Earth-based shipping policies, such as 'Standard shipping takes 3-5 business days and is free on orders over $50', and contains no information about extraterrestrial shipping. There are no relevant statements addressing shipping to Mars, making the context entirely irrelevant to the input. |

</details>

[Full run and artifacts](https://github.com/K11-Software-Solutions/ai-eval-framework/actions/runs/48996594829)
