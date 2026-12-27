# Notes – AI Model Categories & Selection

| Category | Description | Examples / Trade-offs |
|---|---|---|
| **Proprietary API Models** | Hosted behind vendor APIs; highest frontier capability | Fast start, pay-per-token, data leaves VPC unless enterprise zero-retention |
| **Open-Weight Models** | Public weights you can self-host (Ollama, vLLM) | Full data locality & control; you manage compute & upgrades (e.g., Qwen, Llama, Mistral) |
| **SLMs (Small Language Models)** | Compact (0.5B–8B params) | Cheap, fast, great for edge/local tasks (e.g., `qwen2.5:1.5b` in Exercise 02), weaker on complex reasoning |
| **Reasoning Models** | Trained for multi-step chain-of-thought | Better at debugging/architecture, higher latency & cost |
| **Embedding Models** | Convert text to dense vectors | Essential for semantic search & RAG (not chat!) |

## Selection Checklist for DevOps Teams
1. **Data sensitivity:** Can logs leave your network? If not → self-host open-weight model.
2. **Task difficulty:** Summarization/classification → SLM; multi-step root-cause/code → larger model.
3. **Latency & budget:** Start small, measure with evals, scale up only where accuracy fails.

**Navigation:** [Module 05 README](README.md) | [Architecture](Architecture.md)
