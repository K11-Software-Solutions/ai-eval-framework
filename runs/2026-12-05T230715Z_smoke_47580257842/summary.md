<!-- ai-eval-report -->
## AI eval results (smoke)

**❌ FAILED**: 2 case(s) scored below threshold.

7 cases · 20 metric checks

### agent

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Task Completion | 0.95 | 0.7 | ✅ 2/2 |
| Tool Correctness | 1.00 | 1.0 | ✅ 2/2 |

### chatbot

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Answer Relevancy | 0.75 | 0.7 | ❌ 1/2 |
| Correctness | 0.60 | 0.6 | ❌ 1/2 |

### chatbot-conversation

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Knowledge Retention | 0.33 | 0.7 | ❌ 0/1 |
| Role Adherence | 1.00 | 0.7 | ✅ 1/1 |

### rag

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Answer Relevancy | 1.00 | 0.7 | ✅ 2/2 |
| Contextual Precision | 1.00 | 0.7 | ✅ 2/2 |
| Contextual Recall | 1.00 | 0.7 | ✅ 2/2 |
| Contextual Relevancy | 0.83 | 0.5 | ✅ 2/2 |
| Faithfulness | 1.00 | 0.7 | ✅ 2/2 |

<details><summary>Failure details</summary>

| Suite / case | Metric | Score | Reason |
|---|---|---|---|
| chatbot / `free-shipping` | Answer Relevancy | 0.50 | The score is 0.50 because while the response addresses shipping, it includes irrelevant details about express shipping costs and adding items to the order, which divert from the direct question about whether standard shipping is free. |
| chatbot / `free-shipping` | Correctness | 0.20 | The actual output incorrectly states that standard shipping costs $0 for orders below $50, which contradicts the expected output specifying that only orders over $50 have free shipping. It also introduces express shipping details and a prompt to add items, which are not in the expected output and introduce inaccuracies. Key information about free shipping on orders over $50 is present but overshadowed by incorrect pricing and additional unsupported details. |
| chatbot-conversation / `remembers-name-and-order` | Knowledge Retention | 0.33 | The score is 0.33 because the LLM asks for an order number to check the status of a lamp despite no prior mention of an order or lamp in the conversation, introducing unsupported context. Additionally, the LLM claims not to have order details even though the previous knowledge explicitly states that the order was placed 10 days ago by Priya, indicating a failure to retain and reference established facts. |

</details>

[Full run and artifacts](https://github.com/K11-Software-Solutions/ai-eval-framework/actions/runs/47580257842)
