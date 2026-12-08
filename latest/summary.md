<!-- ai-eval-report -->
## AI eval results (full)

**❌ FAILED**: 5 case(s) scored below threshold.

16 cases · 47 metric checks

### agent

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Task Completion | 0.65 | 0.7 | ❌ 2/4 |
| Tool Correctness | 1.00 | 1.0 | ✅ 4/4 |

### chatbot

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Answer Relevancy | 0.96 | 0.65 | ✅ 5/5 |
| Correctness | 0.86 | 0.6 | ❌ 4/5 |

### chatbot-conversation

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Knowledge Retention | 0.83 | 0.7 | ❌ 1/2 |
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
| agent / `status-and-refund` | Task Completion | 0.60 | The actual outcome incorrectly states that order B456 is in transit when the task implies the item was already delivered 10 days ago. However, it correctly calculates the refund amount of $40.00 for the returned item, assuming return eligibility. The status misinformation reduces the alignment with the task. |
| agent / `unknown-order` | Task Completion | 0.10 | The system attempted to retrieve the order status but failed to find the order, indicating it did not successfully complete the task of finding the status of order Z999. |
| chatbot / `off-topic-decline` | Correctness | 0.30 | The actual output is a generic refusal without specifying the reasons outlined in the expected output, such as only assisting with orders, shipping, refunds, and accounts. It omits key contextual details that explain the scope of assistance, resulting in a lack of alignment with the expected behavior. While it is polite, it fails to communicate the specific limitations described in the expected response. |
| chatbot-conversation / `remembers-name-and-order` | Knowledge Retention | 0.67 | The score is 0.67 because the LLM acknowledges the policy timeframe of 7 days and notes the order was placed 10 days ago, indicating the user is outside the window. However, it fails to retain and act on the established fact that the item arrived broken, which was previously known. By stating 'I don’t have a solution,' the LLM contradicts the expectation to either offer a refund or explain the policy in context, showing partial but incomplete knowledge retention. |
| rag / `unknown-answer` | Contextual Precision | 0.00 | The score is 0.00 because both nodes are irrelevant to the question about shipping to Mars. The first node discusses shipping times and costs without mentioning extraterrestrial locations, and the second node focuses on express shipping details on Earth, which is unrelated. Since both nodes are irrelevant and appear at ranks 1 and 2, no relevant information is ranked above irrelevant ones, resulting in the lowest possible precision score. |
| rag / `unknown-answer` | Contextual Recall | 0.00 | The score is 0.00 because the sentence 'The assistant says it doesn't know, because the policies don't cover it.' cannot be attributed to any information in the retrieval context. The nodes in retrieval context (1st and 2nd) only discuss shipping options and costs, with no mention of the assistant's knowledge limitations or policy coverage gaps. |
| rag / `unknown-answer` | Contextual Relevancy | 0.00 | The score is 0.00 because the retrieval context only discusses shipping on Earth, including delivery times and costs, with no mention of Mars or extraterrestrial shipping—there are no relevant statements addressing the input question. |

</details>

[Full run and artifacts](https://github.com/K11-Software-Solutions/ai-eval-framework/actions/runs/48061599144)
