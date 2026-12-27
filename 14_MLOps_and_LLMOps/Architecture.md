# Architecture – LLMOps Lifecycle

```mermaid
flowchart LR
    Git["Git (Code + Prompts + Golden Dataset)"] --> CI["CI (Tests + Evals + Security Scan)"]
    CI --> Reg["Registry (Images + Prompt Versions)"]
    Reg --> Canary["Canary Rollout"]
    Canary --> Mon["Observability (Latency / Cost / Feedback)"]
    Mon -->|New Edge Cases| Git
```

**Navigation:** [README](README.md)
