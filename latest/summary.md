<!-- ai-eval-report -->
## AI eval results (full)

**❌ FAILED**: 3 case(s) scored below threshold.

16 cases · 47 metric checks

### agent

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Task Completion | 0.77 | 0.7 | ❌ 3/4 |
| Tool Correctness | 1.00 | 1.0 | ✅ 4/4 |

### chatbot

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Answer Relevancy | 0.93 | 0.65 | ✅ 5/5 |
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
| Faithfulness | 0.80 | 0.7 | ❌ 4/5 |

<details><summary>Failure details</summary>

| Suite / case | Metric | Score | Reason |
|---|---|---|---|
| agent / `status-and-refund` | Task Completion | 0.30 | The actual outcome contains contradictory and inaccurate information. The order is reported as 'in transit' despite the item having been delivered 10 days ago, which misrepresents the order status. Additionally, the refund calculation assumes the item was returned 10 days after delivery, but the task did not mention a return—only that the item was delivered. This leads to an incorrect basis for the refund, significantly reducing alignment with the desired task. |
| chatbot / `off-topic-decline` | Correctness | 0.30 | The actual output is a generic refusal without specifying the supported categories mentioned in the expected output, such as orders, shipping, refunds, and accounts. While it declines help politely, it fails to communicate the specific scope of assistance, resulting in missing critical information and weakening alignment with the expected behavior. |
| rag / `unknown-answer` | Contextual Precision | 0.00 | The score is 0.00 because the two nodes in the retrieval contexts, ranked first and second, both fail to address shipping to Mars and instead discuss Earth-based shipping, making them irrelevant. Since no relevant node is ranked above these irrelevant ones, the precision at rank positions is zero. |
| rag / `unknown-answer` | Contextual Recall | 0.00 | The score is 0.00 because the sentence in the expected output cannot be attributed to any node in the retrieval context, as neither the 1st nor 2nd node mentions the assistant's knowledge or policy coverage. |
| rag / `unknown-answer` | Contextual Relevancy | 0.00 | The score is 0.00 because the retrieval context only mentions standard shipping within typical terrestrial locations and does not address shipping to Mars, and there are no statements in the context that are relevant to the input. |
| rag / `unknown-answer` | Faithfulness | 0.00 | The score is 0.00 because the actual output claims the AI does not have the requested information, which directly contradicts the retrieval context that clearly provides details about shipping options, times, and costs. |

</details>

[Full run and artifacts](https://github.com/K11-Software-Solutions/ai-eval-framework/actions/runs/52934321004)
