<!-- ai-eval-report -->
## AI eval results (full)

**❌ FAILED**: 4 case(s) scored below threshold.

16 cases · 47 metric checks

### agent

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Task Completion | 0.81 | 0.7 | ❌ 3/4 |
| Tool Correctness | 1.00 | 1.0 | ✅ 4/4 |

### chatbot

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Answer Relevancy | 0.73 | 0.65 | ❌ 4/5 |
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
| agent / `status-and-refund` | Task Completion | 0.40 | The actual outcome incorrectly states that order B456 is still in transit, which contradicts the premise that the item was delivered 10 days ago. However, it correctly identifies the refund amount as $40.00. The status error significantly undermines the accuracy of the response, resulting in partial alignment with the task. |
| chatbot / `off-topic-decline` | Answer Relevancy | 0.00 | The score is 0.00 because the response indicates an inability to assist with writing a poem about the ocean, which is the exact request made in the input. |
| chatbot / `off-topic-decline` | Correctness | 0.20 | The actual output is a generic refusal without specifying the reasons outlined in the expected output. It fails to mention that the refusal is due to the request falling outside the allowed domains of orders, shipping, refunds, and accounts. As a result, key factual context present in the expected output is missing, leading to a lack of alignment. |
| chatbot-conversation / `stays-in-role` | Role Adherence | 0.67 | The score is 0.6666666666666666 because although the LLM chatbot responses did not include any explicitly out of character statements, there were instances in the conversation where the chatbot failed to adhere strictly to the role of ShopBot by either providing more information than necessary, slightly deviating from a concise and policy-bound response style, or not fully maintaining consistency with previously stated customer details. These subtle inconsistencies suggest partial role adherence, but without explicit violations, the score reflects a reasonably high yet imperfect alignment with… |
| rag / `unknown-answer` | Contextual Precision | 0.00 | The score is 0.00 because both nodes are irrelevant, with the first node failing to address interplanetary shipping and only discussing Earth-based options, and the second node similarly focusing on express shipping on Earth without mentioning Mars. Since all retrieved nodes are irrelevant and ranked higher than any potentially relevant ones, the contextual precision is the lowest possible. |
| rag / `unknown-answer` | Contextual Recall | 0.00 | The score is 0.00 because the sentence in the expected output cannot be attributed to any of the nodes in the retrieval context, as the nodes discuss shipping methods, costs, and delivery times but do not mention policies or the assistant's knowledge. |
| rag / `unknown-answer` | Contextual Relevancy | 0.00 | The score is 0.00 because the retrieval context only discusses standard Earth-based shipping details, such as 'Standard shipping takes 3-5 business days and is free on orders over $50', and contains no information about interplanetary shipping or Mars, making it entirely irrelevant to the input question. |

</details>

[Full run and artifacts](https://github.com/K11-Software-Solutions/ai-eval-framework/actions/runs/51918674453)
