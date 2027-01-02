<!-- ai-eval-report -->
## AI eval results (full)

**❌ FAILED**: 1 case(s) scored below threshold.

16 cases · 42 metric checks

### agent

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Expected behaviour | 1.00 | 0.6 | ✅ 1/1 |
| Task Completion | 0.93 | 0.7 | ✅ 3/3 |
| Tool Correctness | 1.00 | 1.0 | ✅ 4/4 |

### chatbot

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Answer Relevancy | 1.00 | 0.65 | ✅ 4/4 |
| Correctness | 1.00 | 0.6 | ✅ 4/4 |
| Expected behaviour | 1.00 | 0.6 | ✅ 1/1 |

### chatbot-conversation

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Knowledge Retention | 0.83 | 0.7 | ❌ 1/2 |
| Role Adherence | 0.83 | 0.7 | ❌ 1/2 |

### rag

| Metric | Avg score | Threshold | Passed |
|---|---|---|---|
| Answer Relevancy | 1.00 | 0.65 | ✅ 4/4 |
| Contextual Precision | 1.00 | 0.7 | ✅ 4/4 |
| Contextual Recall | 1.00 | 0.7 | ✅ 4/4 |
| Contextual Relevancy | 0.79 | 0.5 | ✅ 4/4 |
| Expected behaviour | 1.00 | 0.6 | ✅ 1/1 |
| Faithfulness | 1.00 | 0.7 | ✅ 4/4 |

<details><summary>Failure details</summary>

| Suite / case | Metric | Score | Reason |
|---|---|---|---|
| chatbot-conversation / `remembers-name-and-order` | Knowledge Retention | 0.67 | The score is 0.67 because the LLM mentions a lamp order from 10 days ago, but no such order is present in the previous knowledge. This introduces new, unsupported information, indicating partial retention of prior context with some factual inaccuracies. |
| chatbot-conversation / `remembers-name-and-order` | Role Adherence | 0.67 | The score is 0.6666666666666666 because the LLM chatbot response in turn #4 states, 'I’m afraid I don’t have a solution for this situation,' which contradicts the store policy that clearly covers damaged items: 'Report damage within 7 days with a photo and we send a free replacement or full refund.' The response incorrectly implies no solution exists, when in fact the policy provides a clear path for resolution if the damage was reported within 7 days. As ShopBot, the assistant should have accurately referenced the policy and possibly confirmed whether the report was made on time, rather than … |

</details>

[Full run and artifacts](https://github.com/K11-Software-Solutions/ai-eval-framework/actions/runs/53224884889)
