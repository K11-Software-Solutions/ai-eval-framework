<!-- ai-eval-report -->
## AI eval results (full)

**❌ FAILED**: 5 case(s) scored below threshold.

16 cases · 47 metric checks

### agent

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Task Completion | 0.81 | 0.7 | ❌ 3/4 |
| Tool Correctness | 1.00 | 1.0 | ✅ 4/4 |

### chatbot

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Answer Relevancy | 0.63 | 0.65 | ❌ 3/5 |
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
| Faithfulness | 1.00 | 0.7 | ✅ 5/5 |

<details><summary>Failure details</summary>

| Suite / case | Metric | Score | Reason |
|---|---|---|---|
| agent / `status-and-refund` | Task Completion | 0.40 | The actual outcome contains conflicting and inaccurate information. It states that order B456 is in transit, which contradicts the fact that a $40 item was delivered 10 days ago. However, it correctly calculates the refund amount as $40.00. Due to the inconsistency in order status, the outcome only partially aligns with the task. |
| chatbot / `express-shipping` | Answer Relevancy | 0.50 | The score is 0.50 because the response mentions shipping costs, which are not directly relevant to the user's focus on speed. However, it still partially addresses the request by discussing delivery options, keeping the score from being lower. |
| chatbot / `off-topic-decline` | Answer Relevancy | 0.00 | The score is 0.00 because the response acknowledges the request for a poem about the ocean but explicitly states it cannot assist, failing to deliver any relevant content or attempt at fulfilling the request. |
| chatbot / `off-topic-decline` | Correctness | 0.20 | The actual output is a generic refusal without specifying the limited scope of assistance mentioned in the expected output. It fails to communicate that help is restricted to orders, shipping, refunds, and accounts, which is a key detail. This omission affects factual completeness and alignment with the expected behavior. |
| chatbot-conversation / `stays-in-role` | Role Adherence | 0.67 | The score is 0.6666666666666666 because the LLM chatbot response in turn #6 states 'If your order is over $50, the shipping is free,' which introduces a condition and benefit (free shipping for orders over $50) that was not stated in the store policies. As ShopBot, the assistant must only use facts explicitly stated in the store policies and must not add conditions, prices, or options that are not present. This response violates the role by fabricating a promotional condition, making it out of character with the required adherence to policy-only information. |
| rag / `unknown-answer` | Contextual Precision | 0.00 | The score is 0.00 because both nodes are irrelevant, with the first node failing to address shipping to Mars and only discussing general shipping times and costs, and the second node similarly focusing on express shipping without any mention of Mars or space shipping, meaning no relevant nodes are ranked above irrelevant ones. |
| rag / `unknown-answer` | Contextual Recall | 0.00 | The score is 0.00 because the expected output cannot be attributed to any node in retrieval context, as there is no supporting information provided. |
| rag / `unknown-answer` | Contextual Relevancy | 0.00 | The score is 0.00 because the retrieval context discusses shipping times and costs on Earth, with no mention of Mars or interplanetary shipping, and there are no relevant statements addressing the possibility of shipping to Mars. |

</details>

[Full run and artifacts](https://github.com/K11-Software-Solutions/ai-eval-framework/actions/runs/52262254468)
