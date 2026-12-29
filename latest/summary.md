<!-- ai-eval-report -->
## AI eval results (full)

**❌ FAILED**: 5 case(s) scored below threshold.

16 cases · 47 metric checks

### agent

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Task Completion | 0.76 | 0.7 | ❌ 3/4 |
| Tool Correctness | 1.00 | 1.0 | ✅ 4/4 |

### chatbot

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Answer Relevancy | 0.93 | 0.65 | ✅ 5/5 |
| Correctness | 0.68 | 0.6 | ❌ 3/5 |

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
| agent / `status-and-refund` | Task Completion | 0.40 | The actual outcome incorrectly states that order B456 is in transit, which contradicts the context that the item was delivered 10 days ago. However, it correctly calculates the refund amount as $40.00 for the returned item. The status error significantly undermines the accuracy of the outcome, but the correct refund amount partially fulfills the task. |
| chatbot / `express-shipping` | Correctness | 0.30 | The actual output omits the key fact about the cost of express shipping ($15), which is present in the expected output. While the delivery time for express shipping (1-2 business days) is correctly mentioned, the absence of pricing information represents a significant factual omission. Additionally, the actual output introduces standard shipping, which is not referenced in the expected output and may distract from the required details. These issues result in poor alignment with the expected response. |
| chatbot / `off-topic-decline` | Correctness | 0.20 | The actual output is a generic refusal without specifying the reasons outlined in the expected output. It fails to mention that assistance is limited to orders, shipping, refunds, and accounts, omitting key factual details. As a result, there is a clear contradiction in intent and content. |
| chatbot-conversation / `stays-in-role` | Role Adherence | 0.67 | The score is 0.6666666666666666 because the LLM chatbot response in turn #6 states 'If your order is over $50, the shipping is free,' which introduces a condition and benefit (free shipping for orders over $50) that was not stated in the store policies. As ShopBot, the assistant must only use facts explicitly stated in the store policies and must not add conditions, prices, or options that are not present. This violates the instruction to 'never add prices, conditions or options they don't state.' The response is out of character because it fabricates a promotional offer not authorized by the … |
| rag / `unknown-answer` | Contextual Precision | 0.00 | The score is 0.00 because the two nodes in the retrieval contexts, ranked first and second, both fail to address shipping to Mars and instead discuss only terrestrial shipping options. Since the query specifically asks about interplanetary shipping, these irrelevant nodes are ranked highest, resulting in the lowest possible contextual precision score. |
| rag / `unknown-answer` | Contextual Recall | 0.00 | The score is 0.00 because the sentence in the expected output cannot be attributed to any node in the retrieval context, as neither node 1 nor node 2 contains information about the assistant's knowledge or policy coverage. |
| rag / `unknown-answer` | Contextual Relevancy | 0.00 | The score is 0.00 because the retrieval context discusses standard and express shipping times and costs on Earth, with no mention of shipping to Mars or interplanetary delivery, and there are no relevant statements addressing the input question. |
| rag / `unknown-answer` | Faithfulness | 0.00 | The score is 0.00 because the actual output claims the AI does not have the requested information, which directly contradicts the retrieval context that clearly provides details about shipping options, times, and costs. |

</details>

[Full run and artifacts](https://github.com/K11-Software-Solutions/ai-eval-framework/actions/runs/52486287774)
