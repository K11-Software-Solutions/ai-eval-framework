<!-- ai-eval-report -->
## AI eval results (full)

**❌ FAILED**: 4 case(s) scored below threshold.

16 cases · 47 metric checks

### agent

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Task Completion | 0.56 | 0.7 | ❌ 2/4 |
| Tool Correctness | 1.00 | 1.0 | ✅ 4/4 |

### chatbot

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Answer Relevancy | 1.00 | 0.65 | ✅ 5/5 |
| Correctness | 0.84 | 0.6 | ❌ 4/5 |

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
| agent / `status-and-refund` | Task Completion | 0.30 | The actual outcome incorrectly states the order is in transit when it was delivered 10 days ago, contradicting the task's premise. Additionally, the refund calculation assumes the item was returned, which was not specified in the task. The system provided a refund amount but based on inaccurate status and unconfirmed return, leading to a partial alignment with the desired task. |
| agent / `unknown-order` | Task Completion | 0.20 | The system attempted to retrieve the order status but failed to find the order, which means the desired task of finding the status was not achieved. The response indicates a possible data or input error, resulting in minimal alignment with the task. |
| chatbot / `off-topic-decline` | Correctness | 0.20 | The actual output is a generic refusal without specifying the reasons outlined in the expected output, such as only assisting with orders, shipping, refunds, and accounts. Key qualifying information from the expected output is missing, resulting in a response that does not align with the intended scope of permitted topics. |
| rag / `unknown-answer` | Contextual Precision | 0.00 | The score is 0.00 because the two nodes in the retrieval contexts, ranked first and second, both fail to address shipping to Mars or any interplanetary delivery. The first node discusses standard shipping times and costs without mentioning Mars, and the second node similarly focuses on express shipping without any reference to extraterrestrial destinations. Since both irrelevant nodes are ranked at the top with no relevant nodes following, the contextual precision is the lowest possible. |
| rag / `unknown-answer` | Contextual Recall | 0.00 | The score is 0.00 because the sentence 'The assistant says it doesn't know, because the policies don't cover it.' cannot be attributed to any node in the retrieval context, as neither node mentions the assistant's knowledge or policy coverage. 1st node: 'Shipping: Standard shipping takes 3-5 business days...', 2nd node: 'Express shipping costs $15...'. |
| rag / `unknown-answer` | Contextual Relevancy | 0.00 | The score is 0.00 because the retrieval context only discusses standard Earth-based shipping policies, such as 'Standard shipping takes 3-5 business days and is free on orders over $50', and contains no information about shipping to Mars, making it entirely irrelevant to the input. |

</details>

[Full run and artifacts](https://github.com/K11-Software-Solutions/ai-eval-framework/actions/runs/47634408306)
