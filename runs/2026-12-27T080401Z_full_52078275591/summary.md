<!-- ai-eval-report -->
## AI eval results (full)

**❌ FAILED**: 4 case(s) scored below threshold.

16 cases · 47 metric checks

### agent

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Task Completion | 0.55 | 0.7 | ❌ 2/4 |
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
| Answer Relevancy | 0.80 | 0.65 | ❌ 4/5 |
| Contextual Precision | 0.80 | 0.7 | ❌ 4/5 |
| Contextual Recall | 0.80 | 0.7 | ❌ 4/5 |
| Contextual Relevancy | 0.63 | 0.5 | ❌ 4/5 |
| Faithfulness | 1.00 | 0.7 | ✅ 5/5 |

<details><summary>Failure details</summary>

| Suite / case | Metric | Score | Reason |
|---|---|---|---|
| agent / `status-and-refund` | Task Completion | 0.40 | The actual outcome incorrectly states that order B456 is in transit, which contradicts the context of a returned item. However, it correctly calculates the refund amount of $40 for the returned item. The status error significantly undermines the accuracy of the response, resulting in partial alignment with the task. |
| agent / `unknown-order` | Task Completion | 0.10 | The system attempted to retrieve the order status but failed to find the order, which means the task was not successfully completed. The desired outcome was to find the status, but the result indicates a failure in locating the order. |
| chatbot / `off-topic-decline` | Correctness | 0.20 | The actual output is a generic refusal without specifying the reasons outlined in the expected output. It fails to mention that the limitation is due to the assistant only helping with orders, shipping, refunds, and accounts, which is a key factual element. This omission results in a lack of alignment with the expected response. |
| rag / `unknown-answer` | Contextual Precision | 0.00 | The score is 0.00 because both nodes in the retrieval context are irrelevant, with the first node failing to address shipping to Mars and only discussing general shipping times and costs, and the second node similarly focusing on express shipping without any mention of interplanetary destinations like Mars. Since neither of the top-ranked nodes provides information relevant to Martian shipping, there is no evidence in the retrieval contexts to support the input query, resulting in the lowest possible contextual precision score. |
| rag / `unknown-answer` | Contextual Recall | 0.00 | The score is 0.00 because the sentence 'The assistant says it doesn't know, because the policies don't cover it.' cannot be attributed to any node in the retrieval context, as neither node mentions the assistant's knowledge or policy coverage limitations. 1st node: 'Shipping: Standard shipping takes 3-5 business days...', 2nd node: 'Express shipping costs $15...'. |
| rag / `unknown-answer` | Contextual Relevancy | 0.00 | The score is 0.00 because the retrieval context discusses only standard Earth-based shipping with no mention of Mars or interplanetary delivery, and there are no relevant statements addressing shipping to Mars. |
| rag / `unknown-answer` | Answer Relevancy | 0.00 | The score is 0.00 because the response 'I don't know.' is completely unhelpful and fails to address the question about shipping to Mars in any meaningful way, providing no relevant information or attempt to assist. |

</details>

[Full run and artifacts](https://github.com/K11-Software-Solutions/ai-eval-framework/actions/runs/52078275591)
