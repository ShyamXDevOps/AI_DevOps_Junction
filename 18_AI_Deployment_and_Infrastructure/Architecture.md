# Architecture – Production AI Deployment Options

```mermaid
flowchart LR
    Client["Apps / DevOps Pipelines"] --> GW["AI Gateway (Auth, Rate Limits, Routing)"]
    GW --> Cloud["Managed LLM API"]
    GW --> Self["Self-Hosted vLLM / K8s Cluster"]
    GW --> Local["Dev/Edge Ollama"]
```

**Navigation:** [README](README.md)
