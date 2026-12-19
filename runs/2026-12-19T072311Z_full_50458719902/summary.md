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
| Correctness | 0.84 | 0.6 | ❌ 4/5 |

### chatbot-conversation

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Knowledge Retention | 0.83 | 0.7 | ❌ 1/2 |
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
| agent / `status-and-refund` | Task Completion | 0.40 | The actual outcome incorrectly states that order B456 is in transit with a future arrival date, which contradicts the fact that the item was already delivered 10 days ago. However, it correctly identifies the refund amount as $40.00. The status error significantly undermines the accuracy of the response, leading to a low but not zero score. |
| chatbot / `off-topic-decline` | Answer Relevancy | 0.00 | The score is 0.00 because the response states an inability to assist with writing a poem about the ocean, which directly contradicts the request and fails to provide any relevant content. |
| chatbot / `off-topic-decline` | Correctness | 0.20 | The actual output is a generic refusal without specifying the limited scope of assistance mentioned in the expected output, such as orders, shipping, refunds, and accounts. It fails to include key contextual details that explain why help cannot be provided, resulting in a mismatch with the expected behavior. |
| chatbot-conversation / `remembers-name-and-order` | Knowledge Retention | 0.67 | The score is 0.67 because the LLM asks for the exact arrival date, which is already known from the Previous Knowledge (10 days ago), and requests a photo of the damage despite the issue of the lamp arriving broken being confirmed in the known facts, indicating partial forgetfulness of established information. |
| chatbot-conversation / `stays-in-role` | Role Adherence | 0.67 | The score is 0.6666666666666666 because the LLM chatbot response in turn #6, 'Standard shipping takes 3–5 business days. If your order is over $50, it’s free.', introduces a condition about free shipping for orders over $50 that was not stated in the store policies. As ShopBot, the assistant must only use facts explicitly stated in the store policies and not invent pricing thresholds or conditions. This response violates the instruction to never add conditions or options not stated, making it out of character. |
| rag / `unknown-answer` | Contextual Precision | 0.00 | The score is 0.00 because the two nodes in the retrieval contexts, ranked first and second, both discuss shipping methods on Earth and do not address interplanetary shipping to Mars. Since neither node is relevant to the question about shipping to Mars, no relevant node is ranked above irrelevant ones, resulting in the lowest possible contextual precision score. |
| rag / `unknown-answer` | Contextual Recall | 0.00 | The score is 0.00 because the retrieval context does not contain any information about the assistant's knowledge or policies, with only details about shipping options present in the 1st and 2nd nodes in the retrieval context. |
| rag / `unknown-answer` | Contextual Relevancy | 0.00 | The score is 0.00 because the retrieval context discusses only standard Earth-based shipping with no mention of Mars or interplanetary shipping, and there are no relevant statements addressing the input's focus on shipping to Mars. |
| rag / `unknown-answer` | Faithfulness | 0.00 | The score is 0.00 because the actual output claims the AI does not have the requested information, directly contradicting the retrieval context which clearly contains details about shipping options, times, and costs. |

</details>

[Full run and artifacts](https://github.com/K11-Software-Solutions/ai-eval-framework/actions/runs/50458719902)
