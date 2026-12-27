# Notes – MLOps vs LLMOps

| Concern | MLOps (Classical ML) | LLMOps (Generative / LLM Apps) |
|---|---|---|
| Core artifacts | Code + Dataset + Model weights | Code + **Prompts** + Retrieval index + Model version |
| Key checks | Precision/Recall/F1, data drift | Faithfulness, safety evals, latency, **token cost** |
| Registry | MLflow Model Registry | Model + **Prompt/Eval** versioning (MLflow / Langfuse) |
| Updates | Periodic retraining | Prompt edits, RAG re-indexing, model swaps |

## Production Checklist
1. Version **prompts like code** (Git + semantic tags).
2. Gate releases on automated eval suites.
3. Roll out progressively (**shadow → canary → full**) with instant rollback.
4. Track cost per request/tenant and alert on anomalies.

**Navigation:** [README](README.md) | [Architecture](Architecture.md)
