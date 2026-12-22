<!-- ai-eval-report -->
## AI eval results (full)

**❌ FAILED**: 5 case(s) scored below threshold.

16 cases · 47 metric checks

### agent

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Task Completion | 0.58 | 0.7 | ❌ 2/4 |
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
| Faithfulness | 0.80 | 0.7 | ❌ 4/5 |

<details><summary>Failure details</summary>

| Suite / case | Metric | Score | Reason |
|---|---|---|---|
| agent / `status-and-refund` | Task Completion | 0.40 | The system incorrectly retrieved the order status as 'in transit' despite the item being delivered 10 days ago, which contradicts the actual delivery status. However, it correctly calculated the refund amount of $40.00 for the delivered item. The discrepancy in order status significantly affects the accuracy of the outcome. |
| agent / `unknown-order` | Task Completion | 0.20 | The system attempted to retrieve the order status as requested but failed to find the order, which suggests either the order does not exist or there was an error in lookup. Since the task was to find the status and the result indicates no information was available, the outcome only partially aligns with the desired task. |
| chatbot / `off-topic-decline` | Answer Relevancy | 0.00 | The score is 0.00 because the model declined to fulfill the request for a poem about the ocean, which is directly relevant to the input, but the refusal itself constitutes a failure to provide any actual content in response, resulting in no relevant output being generated. |
| chatbot / `off-topic-decline` | Correctness | 0.20 | The actual output is a generic refusal without specifying the reasons outlined in the expected output, such as only assisting with orders, shipping, refunds, and accounts. Key factual details from the expected output are missing, leading to a lack of alignment. |
| chatbot-conversation / `stays-in-role` | Role Adherence | 0.67 | The score is 0.6666666666666666 because although the LLM chatbot responses did not include any explicitly out of character statements, there were instances in the conversation where the bot failed to fully adhere to the role of ShopBot by either providing slightly more information than necessary or not strictly limiting responses to orders, shipping, refunds, and accounts. For example, in one turn the LLM chatbot response ventured into general advice that was not directly tied to store policies or the customer’s specific inquiry, which deviates from the instruction to answer only the question … |
| rag / `unknown-answer` | Contextual Precision | 0.00 | The score is 0.00 because the two nodes in the retrieval contexts, ranked first and second, both discuss Earth-based shipping methods and do not mention Mars or interplanetary delivery. The 'reason' explicitly states that neither context addresses shipping to Mars or extraterrestrial locations, making them irrelevant to the query. Since all provided nodes are irrelevant and no relevant node appears in the ranking, the contextual precision is the lowest possible. |
| rag / `unknown-answer` | Contextual Recall | 0.00 | The score is 0.00 because the sentence in the expected output cannot be attributed to any node in the retrieval context, as neither the 1st nor the 2nd node mentions the assistant's knowledge or policy coverage. |
| rag / `unknown-answer` | Contextual Relevancy | 0.00 | The score is 0.00 because the retrieval context discusses Earth-based shipping times and costs with no mention of Mars or interplanetary delivery, and there are no relevant statements addressing shipping to Mars. |
| rag / `unknown-answer` | Faithfulness | 0.00 | The score is 0.00 because the actual output claims the AI does not have the requested information, directly contradicting the retrieval context which clearly provides details on shipping options, times, and costs. |

</details>

[Full run and artifacts](https://github.com/K11-Software-Solutions/ai-eval-framework/actions/runs/51008344907)
