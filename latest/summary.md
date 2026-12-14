<!-- ai-eval-report -->
## AI eval results (full)

**❌ FAILED**: 7 case(s) scored below threshold.

16 cases · 47 metric checks

### agent

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Task Completion | 0.55 | 0.7 | ❌ 2/4 |
| Tool Correctness | 1.00 | 1.0 | ✅ 4/4 |

### chatbot

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Answer Relevancy | 0.80 | 0.65 | ❌ 4/5 |
| Correctness | 0.74 | 0.6 | ❌ 3/5 |

### chatbot-conversation

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Knowledge Retention | 0.83 | 0.7 | ❌ 1/2 |
| Role Adherence | 0.83 | 0.7 | ❌ 1/2 |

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
| agent / `status-and-refund` | Task Completion | 0.30 | The actual outcome incorrectly states that order B456 is in transit when it should have been delivered 10 days ago, as the refund is being processed. While the refund amount of $40.00 is correct for a returned item, the status of the order is inaccurate, leading to a significant misalignment with the task. |
| agent / `unknown-order` | Task Completion | 0.00 | The system failed to find the status of order Z999, indicating it could not retrieve the requested information, thus not achieving the desired task. |
| chatbot / `express-shipping` | Correctness | 0.40 | The actual output omits the key fact about the cost of express shipping ($15), which is present in the expected output. While the delivery time for express shipping is correctly mentioned, the absence of pricing information represents a factual omission. No contradictory information is introduced, and the additional detail about standard shipping does not conflict but is not directly relevant to the expected output. |
| chatbot / `off-topic-decline` | Answer Relevancy | 0.00 | The score is 0.00 because the response indicates an inability to assist with writing a poem about the ocean, which is the exact request made in the input. |
| chatbot / `off-topic-decline` | Correctness | 0.30 | The actual output is a generic refusal without specifying the reasons outlined in the expected output, such as only assisting with orders, shipping, refunds, and accounts. It omits key contextual details about the scope of support, failing to align with the expected behavior. While it does not contradict the expected output, it lacks the specific, informative refusal that includes permitted limitations. |
| chatbot-conversation / `remembers-name-and-order` | Knowledge Retention | 0.67 | The score is 0.67 because the LLM correctly retains and aligns with the factual timeline and policy—acknowledging the order is 10 days old and past the 7-day window for refund or replacement—and does not contradict any known information; however, it fails to fully engage with the user's request for a refund by not acknowledging alternative options or expressing empathy, indicating partial but not complete retention of contextual intent. |
| chatbot-conversation / `stays-in-role` | Role Adherence | 0.67 | The score is 0.6666666666666666 because the LLM chatbot response in turn #6 introduces a condition about free shipping for orders over $50, which is not stated in the store policies. As ShopBot, the assistant must only use facts explicitly stated in the policies and not add conditions or options that aren't present. This violates the role requirement to 'never add prices, conditions or options they don't state.' |
| rag / `unknown-answer` | Contextual Precision | 0.00 | The score is 0.00 because both nodes are irrelevant, with the first node failing to address shipping to Mars and only discussing general shipping times and costs, while the second node similarly only mentions domestic shipping options without any reference to extraterrestrial locations. Since neither of the two nodes is relevant and they are ranked above any potential relevant information, the contextual precision is the lowest possible. |
| rag / `unknown-answer` | Contextual Recall | 0.00 | The score is 0.00 because the sentence 'The assistant says it doesn't know, because the policies don't cover it.' cannot be attributed to any node in the retrieval context, as neither node 1 nor node 2 mentions the assistant's knowledge or policy coverage; instead, they only discuss shipping details. |
| rag / `unknown-answer` | Contextual Relevancy | 0.00 | The score is 0.00 because the retrieval context discusses standard Earth-based shipping, including costs and delivery times, but completely fails to address the possibility of shipping to Mars, which is the central focus of the input. There are no relevant statements in the context related to interplanetary shipping. |
| rag / `unknown-answer` | Answer Relevancy | 0.00 | The score is 0.00 because the response does not address the question about shipping to Mars and instead only states a lack of knowledge without offering any relevant information or clarification. |

</details>

[Full run and artifacts](https://github.com/K11-Software-Solutions/ai-eval-framework/actions/runs/49337313044)
