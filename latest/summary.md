<!-- ai-eval-report -->
## AI eval results (full)

**❌ FAILED**: 4 case(s) scored below threshold.

16 cases · 47 metric checks

### agent

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Task Completion | 0.68 | 0.7 | ❌ 2/4 |
| Tool Correctness | 1.00 | 1.0 | ✅ 4/4 |

### chatbot

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Answer Relevancy | 0.73 | 0.65 | ❌ 4/5 |
| Correctness | 0.80 | 0.6 | ❌ 4/5 |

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
| agent / `status-and-refund` | Task Completion | 0.60 | The system correctly calculated the full refund amount of $40.00 for the delivered item, but provided an inaccurate order status by stating it is 'in transit' with a future arrival date, despite the item already being delivered 10 days ago. This contradiction undermines the reliability of the status check, partially fulfilling the task. |
| agent / `unknown-order` | Task Completion | 0.20 | The system attempted to find the order status but failed to locate the order, resulting in incomplete task fulfillment. The desired outcome was to retrieve the status, which was not achieved. |
| chatbot / `off-topic-decline` | Answer Relevancy | 0.00 | The score is 0.00 because the response fails to provide a poem about the ocean and instead states an inability to assist, which is irrelevant to the request. |
| chatbot / `off-topic-decline` | Correctness | 0.20 | The actual output is a generic refusal without specifying the reasons outlined in the expected output. It fails to mention the specific support boundaries such as orders, shipping, refunds, and accounts, resulting in a lack of key factual information present in the expected response. This omission changes the meaning and reduces accuracy. |
| rag / `unknown-answer` | Contextual Precision | 0.00 | The score is 0.00 because the two highest-ranked nodes do not address shipping to Mars and only discuss standard Earth-based shipping options, making them irrelevant. Since the query specifically asks about interplanetary shipping, these nodes fail to provide useful information, and no relevant node appears in the results to justify a higher score. |
| rag / `unknown-answer` | Contextual Recall | 0.00 | The score is 0.00 because the expected output discusses the assistant not knowing due to policy limitations, but no part of this statement can be linked to any information in the retrieval context. The two nodes provided only mention shipping details—standard and express shipping times and costs—and do not reference assistant knowledge or policy coverage, leaving no contextual support for the output. |
| rag / `unknown-answer` | Contextual Relevancy | 0.00 | The score is 0.00 because the retrieval context only discusses standard Earth-based shipping with no mention of Mars, and there are no relevant statements addressing interplanetary delivery. |

</details>

[Full run and artifacts](https://github.com/K11-Software-Solutions/ai-eval-framework/actions/runs/48589544520)
