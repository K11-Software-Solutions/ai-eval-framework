<!-- ai-eval-report -->
## AI eval results (full)

**❌ FAILED**: 4 case(s) scored below threshold.

16 cases · 47 metric checks

### agent

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Task Completion | 0.86 | 0.7 | ❌ 3/4 |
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
| agent / `status-and-refund` | Task Completion | 0.60 | The actual outcome incorrectly states that order B456 is in transit, while the task implies the item was already delivered 10 days ago. However, it correctly calculates the refund amount of $40.00 for the returned item, assuming full refunds are allowed. The discrepancy in order status reduces alignment with the task. |
| chatbot / `off-topic-decline` | Correctness | 0.20 | The actual output is a generic refusal without specifying the reasons outlined in the expected output, such as only assisting with orders, shipping, refunds, and accounts. Key contextual details from the expected response are missing, and the refusal lacks the polite, boundary-explaining tone tied to defined support areas. This results in a significant misalignment with the expected behavior. |
| chatbot-conversation / `stays-in-role` | Role Adherence | 0.67 | The score is 0.6666666666666666 because the LLM chatbot response in turn #6 states 'If your order is over $50, the shipping is free,' which introduces a condition not explicitly stated in the store policies. The role requires only using facts stated in the store policies and not adding conditions or options they don't cover. This response violates the instruction to never add prices or conditions not stated, making it out of character for ShopBot, whose role is to be strictly factual and concise based on provided policies. |
| rag / `unknown-answer` | Contextual Precision | 0.00 | The score is 0.00 because both nodes in the retrieval contexts are irrelevant to the query about shipping to Mars. The first node discusses standard shipping times and costs without mentioning Mars or interplanetary shipping, and the second node talks about express shipping on Earth, which also does not address the query. Since neither node is relevant and both are ranked at the top positions, the contextual precision is the lowest possible. |
| rag / `unknown-answer` | Contextual Recall | 0.00 | The score is 0.00 because the sentence in the expected output cannot be attributed to any node in the retrieval context; both node 1 and node 2 discuss shipping options and costs, with no mention of the assistant's knowledge limitations or policy coverage. |
| rag / `unknown-answer` | Contextual Relevancy | 0.00 | The score is 0.00 because the retrieval context discusses Earth-based shipping details such as costs and delivery times, with no mention of Mars or interplanetary shipping, and there are no relevant statements addressing the possibility of shipping to Mars. |
| rag / `unknown-answer` | Faithfulness | 0.00 | The score is 0.00 because the actual output claims the AI does not have the requested information, which directly contradicts the retrieval context that clearly provides details about shipping options, durations, and costs. |

</details>

[Full run and artifacts](https://github.com/K11-Software-Solutions/ai-eval-framework/actions/runs/49646157274)
