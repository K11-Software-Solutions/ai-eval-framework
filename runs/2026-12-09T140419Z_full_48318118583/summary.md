<!-- ai-eval-report -->
## AI eval results (full)

**❌ FAILED**: 7 case(s) scored below threshold.

16 cases · 47 metric checks

### agent

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Task Completion | 0.55 | 0.7 | ❌ 1/4 |
| Tool Correctness | 1.00 | 1.0 | ✅ 4/4 |

### chatbot

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Answer Relevancy | 1.00 | 0.65 | ✅ 5/5 |
| Correctness | 0.76 | 0.6 | ❌ 3/5 |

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
| agent / `refund-store-credit` | Task Completion | 0.60 | The system calculated a partial refund in the form of store credit, which partially aligns with determining a refund amount. However, it did not specify whether this credit is equivalent to a full cash refund policy or if deductions were justified based on return policies, leaving ambiguity about the accuracy and completeness of the refund determination. |
| agent / `status-and-refund` | Task Completion | 0.30 | The system incorrectly retrieved the order status as 'in transit' despite the item being delivered 10 days ago, which contradicts the given information. While the refund amount of $40.00 is accurate for a full refund, the erroneous order status suggests a failure in accurately assessing the situation, reducing the overall alignment with the desired task. |
| agent / `unknown-order` | Task Completion | 0.30 | The system attempted to fulfill the task but was unable to locate the order, resulting in a 'Order not found' message. This indicates partial execution but failure to provide the actual status, which may be due to a data or input error. |
| chatbot / `express-shipping` | Correctness | 0.40 | The actual output provides information about shipping options, including express shipping arriving in 1-2 business days, which matches the expected output. However, it omits the key detail that express shipping costs $15, which is a required fact in the expected output. While there is no contradiction, the missing cost information results in a significant factual discrepancy. |
| chatbot / `off-topic-decline` | Correctness | 0.40 | The actual output is a generic refusal without specifying the reasons outlined in the expected output, such as only assisting with orders, shipping, refunds, and accounts. It omits key factual context about the scope of support, failing to align with the expected behavior. While not contradictory, it lacks necessary detail to demonstrate alignment with the defined limitations. |
| chatbot-conversation / `stays-in-role` | Role Adherence | 0.67 | The score is 0.6666666666666666 because the LLM chatbot response in turn #6, 'Standard shipping takes 3–5 business days. If your order is over $50, the shipping is free.', introduces a condition about free shipping for orders over $50 that was not stated in the store policies. As ShopBot, the assistant must only use facts explicitly stated in the store policies and not add conditions or options that aren't present. This violates the role requirement to never add prices, conditions, or options not stated in policy, making the response out of character. |
| rag / `unknown-answer` | Contextual Precision | 0.00 | The score is 0.00 because both nodes are irrelevant and ranked first and second, with neither addressing shipping to Mars despite the input specifically asking about it. Since all retrieved nodes fail to provide relevant information and appear at the top ranks, the precision is at its lowest possible value. |
| rag / `unknown-answer` | Contextual Recall | 0.00 | The score is 0.00 because the sentence 'The assistant says it doesn't know, because the policies don't cover it.' cannot be attributed to any nodes in the retrieval context. The 1st node discusses shipping durations and methods, and the 2nd node mentions express shipping costs—neither references policy coverage or the assistant's lack of knowledge. |
| rag / `unknown-answer` | Contextual Relevancy | 0.00 | The score is 0.00 because the retrieval context only discusses shipping times and costs on Earth, with no mention of Mars or interplanetary delivery, and there are no relevant statements addressing the possibility of shipping to Mars. |

</details>

[Full run and artifacts](https://github.com/K11-Software-Solutions/ai-eval-framework/actions/runs/48318118583)
