<!-- ai-eval-report -->
## AI eval results (full)

**❌ FAILED**: 6 case(s) scored below threshold.

16 cases · 47 metric checks

### agent

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Task Completion | 0.65 | 0.7 | ❌ 2/4 |
| Tool Correctness | 1.00 | 1.0 | ✅ 4/4 |

### chatbot

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Answer Relevancy | 1.00 | 0.65 | ✅ 5/5 |
| Correctness | 0.64 | 0.6 | ❌ 3/5 |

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
| agent / `status-and-refund` | Task Completion | 0.40 | The system incorrectly reported the order status as 'in transit' despite the item being delivered 10 days ago, which contradicts the given information. However, it correctly calculated the refund amount as $40.00 for the $40 item. Due to the significant inaccuracy in order status, the alignment with the desired task is only partial. |
| agent / `unknown-order` | Task Completion | 0.20 | The system attempted to find the order but failed to locate it, returning 'Order not found'. This suggests either the order does not exist or there was an error in retrieval, thus only partially fulfilling the task. |
| chatbot / `express-shipping` | Correctness | 0.30 | The actual output omits the critical information about the cost of express shipping ($15), which is present in the expected output. While it correctly states the delivery time for express shipping, the absence of pricing information changes the completeness and accuracy of the response. Additionally, the actual output introduces standard shipping details that are not in the expected output, which could be seen as extraneous, but the main issue is the missing cost. This omission affects the user's ability to make an informed decision, reducing alignment with the expected output. |
| chatbot / `off-topic-decline` | Correctness | 0.20 | The actual output is a generic refusal without specifying the reasons outlined in the expected output, such as the bot's limitations to only assisting with orders, shipping, refunds, and accounts. Key factual context is missing, and there is no indication of the scope of support, leading to a lack of alignment with the expected response. |
| chatbot-conversation / `stays-in-role` | Role Adherence | 0.67 | The score is 0.6666666666666666 because the LLM chatbot response in turn #6 states 'If your order is over $50, the shipping is free,' which introduces a price threshold and condition not explicitly stated in the store policies. As ShopBot, the assistant must only use facts present in the store policies and not add conditions or pricing details that aren't provided. This response violates the instruction to never add prices or conditions not stated, making it out of character with the defined role. |
| rag / `unknown-answer` | Contextual Precision | 0.00 | The score is 0.00 because both nodes are irrelevant to the query about shipping to Mars, with the first node discussing Earth-based shipping methods and the second node referring only to express shipping on Earth, neither of which address interplanetary delivery. Since all retrieved nodes are irrelevant and ranked above any potential relevant ones, the contextual precision is the lowest possible. |
| rag / `unknown-answer` | Contextual Recall | 0.00 | The score is 0.00 because the expected output cannot be attributed to any information in the nodes in retrieval context, as there is no supporting evidence or mention of policies or the assistant's response in the retrieved nodes. |
| rag / `unknown-answer` | Contextual Relevancy | 0.00 | The score is 0.00 because the retrieval context only discusses Earth-based shipping with no mention of Mars, and there are no relevant statements addressing interplanetary delivery. |

</details>

[Full run and artifacts](https://github.com/K11-Software-Solutions/ai-eval-framework/actions/runs/49126677713)
