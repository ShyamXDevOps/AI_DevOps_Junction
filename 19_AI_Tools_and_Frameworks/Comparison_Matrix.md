# AI Tools & Frameworks – Quick Comparison Matrix

| Layer | Popular Tools | When to Pick |
|---|---|---|
| Local Inference | **Ollama**, **llama.cpp** | Dev laptops, privacy-first small teams, Phase 1–5 labs |
| Production Serving | **vLLM**, **TGI**, **KServe** | High-throughput GPU serving on Kubernetes |
| App Orchestration | **Plain Python SDK**, **LangChain**, **LangGraph**, **LlamaIndex** | Start with plain Python; add frameworks only when complexity pays off |
| Vector Databases | **pgvector**, **Chroma**, **Qdrant**, **OpenSearch** | Match existing infra first (`pgvector` if you already run Postgres) |
| AI Evaluation | **Ragas**, **DeepEval** | CI regression tests for RAG & LLM apps |
| Observability | **Langfuse**, **Arize Phoenix**, **OpenTelemetry** | Token cost, latency, traces, prompt versioning |
| MLOps / Experiments | **MLflow**, **Kubeflow** | Model registry, metrics, pipelines |
| Security & Guardrails | **OWASP GenAI**, **Gitleaks**, **Presidio** | Secret redaction & prompt-injection defense |

**Navigation:** [README](README.md) | [Notes](Notes.md)
