<!-- ai-eval-report -->
## AI eval results (full)

**❌ FAILED**: 5 case(s) scored below threshold.

16 cases · 47 metric checks

### agent

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Task Completion | 0.80 | 0.7 | ❌ 3/4 |
| Tool Correctness | 1.00 | 1.0 | ✅ 4/4 |

### chatbot

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Answer Relevancy | 0.80 | 0.65 | ❌ 4/5 |
| Correctness | 0.70 | 0.6 | ❌ 3/5 |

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
| agent / `status-and-refund` | Task Completion | 0.40 | The actual outcome contains conflicting and inaccurate information. It states that order B456 is in transit, which contradicts the fact that a $40 item was delivered 10 days ago. However, it correctly calculates the refund amount as $40.00. Due to the inconsistency in order status, the outcome only partially aligns with the task. |
| chatbot / `express-shipping` | Correctness | 0.30 | The actual output omits the cost of express shipping, which is a critical detail specified in the expected output. While the delivery time for express shipping is correctly mentioned, the absence of the $15 fee constitutes a missing key fact that affects factual consistency. Standard shipping is mentioned in the actual output but not in the expected output, which introduces information not present in the reference, though it does not contradict it. |
| chatbot / `off-topic-decline` | Answer Relevancy | 0.00 | The score is 0.00 because the response does not provide a poem about the ocean and instead states an inability to assist, which is irrelevant to the request. |
| chatbot / `off-topic-decline` | Correctness | 0.20 | The actual output is a generic refusal without specifying the reasons outlined in the expected output, such as only assisting with orders, shipping, refunds, and accounts. It lacks key contextual details about the scope of assistance, resulting in a failure to align with the expected behavior. |
| chatbot-conversation / `stays-in-role` | Role Adherence | 0.67 | The score is 0.6666666666666666 because although the LLM chatbot responses did not include any explicitly out of character statements, there may have been instances where the responses were slightly off-role—such as providing more information than necessary, minor deviations in tone, or not fully adhering to the concise and policy-bound style expected of ShopBot. However, since no clearly out of character responses were provided in the list, the score reflects a reasonably high but not perfect adherence to the specified role. |
| rag / `unknown-answer` | Contextual Precision | 0.00 | The score is 0.00 because the two nodes in the retrieval contexts, ranked first and second, both fail to address shipping to Mars. The first node discusses shipping methods and times without mentioning Mars or space shipping, and the second provides express shipping details limited to Earth, with no reference to extraterrestrial destinations. Since both irrelevant nodes are ranked highest and no relevant nodes are present, the precision is minimal. |
| rag / `unknown-answer` | Contextual Recall | 0.00 | The score is 0.00 because the sentence in the expected output cannot be attributed to any node in the retrieval context; the nodes discuss shipping methods and costs but do not mention the assistant's knowledge limitations or policy coverage. |
| rag / `unknown-answer` | Contextual Relevancy | 0.00 | The score is 0.00 because the retrieval context only discusses shipping on Earth, with no mention of Mars or interplanetary delivery, and there are no relevant statements addressing the possibility of shipping to Mars. |

</details>

[Full run and artifacts](https://github.com/K11-Software-Solutions/ai-eval-framework/actions/runs/51754577853)
