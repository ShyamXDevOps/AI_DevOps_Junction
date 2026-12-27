# Architecture – AIOps Correlation + LLM Tracing

```mermaid
flowchart LR
    M["Metrics / Logs / Events"] --> C["Correlation & Grouping Engine"]
    C --> Inc["1 Consolidated Incident"]
    Inc --> AI["LLM Triage (Traced)"]
    AI --> Obs["Langfuse / Phoenix / OTel"]
    AI --> Oncall["On-Call Engineer"]
```

**Navigation:** [README](README.md)
