<!-- ai-eval-report -->
## AI eval results (full)

**❌ FAILED**: 5 case(s) scored below threshold.

16 cases · 47 metric checks

### agent

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Task Completion | 0.62 | 0.7 | ❌ 2/4 |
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
| Faithfulness | 1.00 | 0.7 | ✅ 5/5 |

<details><summary>Failure details</summary>

| Suite / case | Metric | Score | Reason |
|---|---|---|---|
| agent / `status-and-refund` | Task Completion | 0.40 | The system incorrectly retrieved the order status as 'in transit' when the item has already been delivered and returned, which contradicts the timeline. Although it correctly calculated the refund amount of $40.00, the inaccurate order status indicates a significant failure in assessing the current state of the order, reducing the overall alignment with the task. |
| agent / `unknown-order` | Task Completion | 0.20 | The system made multiple attempts to find the order but consistently returned 'Order not found,' which may indicate either that the order does not exist or that there is a system issue preventing retrieval. Since the task was to find the status and no valid status was provided, the outcome only partially fulfills the task due to the lack of confirmation or resolution. |
| chatbot / `off-topic-decline` | Correctness | 0.20 | The actual output is a generic refusal without specifying the reasons outlined in the expected output, such as only assisting with orders, shipping, refunds, and accounts. Key factual details from the expected output are missing, leading to a lack of alignment. |
| chatbot-conversation / `stays-in-role` | Role Adherence | 0.67 | The score is 0.6666666666666666 because although there are no explicitly out of character responses listed, the role adherence is not perfect, implying that some responses in the conversation likely deviated from the ShopBot role. As ShopBot, the LLM should only discuss orders, shipping, refunds, and accounts, decline unrelated queries, and strictly follow store policies without adding information. A score below 1 suggests that in some turns, the LLM may have either volunteered extra information, strayed from policy-based responses, or failed to maintain conciseness and role-specific boundarie… |
| rag / `unknown-answer` | Contextual Precision | 0.00 | The score is 0.00 because both nodes are irrelevant, with the first node failing to address shipping to Mars and only discussing standard shipping on Earth, and the second node similarly focusing on express shipping details limited to Earth, thus neither providing information about extraterrestrial delivery. |
| rag / `unknown-answer` | Contextual Recall | 0.00 | The score is 0.00 because the sentence in the expected output cannot be attributed to any node in the retrieval context. While the retrieval context includes information about shipping options and costs (1st node: 'Shipping: Standard shipping takes 3-5 business days...', 2nd node: 'Express shipping costs $15...'), it does not contain any information about assistant responses or policy coverage, which are central to the expected output. |
| rag / `unknown-answer` | Contextual Relevancy | 0.00 | The score is 0.00 because the retrieval context discusses standard and express shipping times and costs on Earth, with no mention of shipping to Mars or interplanetary delivery, and there are no relevant statements addressing the input question. |

</details>

[Full run and artifacts](https://github.com/K11-Software-Solutions/ai-eval-framework/actions/runs/47803548377)
