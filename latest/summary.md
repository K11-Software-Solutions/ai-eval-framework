<!-- ai-eval-report -->
## AI eval results (full)

**❌ FAILED**: 5 case(s) scored below threshold.

16 cases · 47 metric checks

### agent

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Task Completion | 0.79 | 0.7 | ❌ 3/4 |
| Tool Correctness | 1.00 | 1.0 | ✅ 4/4 |

### chatbot

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Answer Relevancy | 0.80 | 0.65 | ❌ 4/5 |
| Correctness | 0.68 | 0.6 | ❌ 3/5 |

### chatbot-conversation

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Knowledge Retention | 0.83 | 0.7 | ❌ 1/2 |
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
| agent / `status-and-refund` | Task Completion | 0.30 | The system incorrectly retrieved the order status as 'in transit' despite the item being delivered 10 days ago, which contradicts the given information. Although it correctly calculated the refund amount of $40.00, the inaccurate order status significantly undermines the reliability of the outcome. |
| chatbot / `express-shipping` | Correctness | 0.30 | The actual output omits the cost of express shipping ($15), which is a critical detail in the expected output. While it correctly states the delivery time for express shipping, it introduces standard shipping information that is not part of the expected output, failing to align with the required facts. |
| chatbot / `off-topic-decline` | Answer Relevancy | 0.00 | The score is 0.00 because the response indicates an inability to assist with writing a poem about the ocean, which is the exact request in the input. This makes the output entirely irrelevant as it fails to address the task. |
| chatbot / `off-topic-decline` | Correctness | 0.20 | The actual output is a generic refusal without specifying the reasons or scope of assistance mentioned in the expected output. It fails to communicate that help is limited to orders, shipping, refunds, and accounts, which is a critical omission. There is no alignment with the expected behavior of politely declining while clarifying the supported domains. |
| chatbot-conversation / `remembers-name-and-order` | Knowledge Retention | 0.67 | The score is 0.67 because the LLM asks for the exact arrival date despite the order age being known as 10 days, which allows the arrival date to be inferred, and it fails to acknowledge that the damage was already reported, as stated in the Previous Knowledge. |
| rag / `unknown-answer` | Contextual Precision | 0.00 | The score is 0.00 because both nodes in the retrieval contexts are irrelevant to the question about shipping to Mars. The first node discusses shipping times and costs without mentioning extraterrestrial locations, and the second node only refers to domestic shipping options, neither of which address the possibility or logistics of shipping to Mars. |
| rag / `unknown-answer` | Contextual Recall | 0.00 | The score is 0.00 because the sentence 'The assistant says it doesn't know, because the policies don't cover it.' (sentence 1 in expected output) cannot be attributed to any node in the retrieval context; node 1 and node 2 only discuss shipping options and costs, with no mention of assistant knowledge or policy coverage. |
| rag / `unknown-answer` | Contextual Relevancy | 0.00 | The score is 0.00 because the retrieval context discusses Earth-based shipping policies, such as delivery times and free shipping thresholds, but completely fails to address the possibility of shipping to Mars, which is the central question in the input. There are no relevant statements in the context that pertain to interplanetary shipping. |
| rag / `unknown-answer` | Answer Relevancy | 0.00 | The score is 0.00 because the response fails to address the question about shipping to Mars and instead only admits lack of knowledge without offering any relevant information or clarification. |

</details>

[Full run and artifacts](https://github.com/K11-Software-Solutions/ai-eval-framework/actions/runs/50757235576)
