# Architecture – CI/CD Eval Gate

```mermaid
flowchart LR
    G["Golden Dataset (JSON)"] --> R["Eval Harness"]
    P["Prompt / Model / RAG Change"] --> R
    R --> S1["Deterministic Checks (Schema / Safety)"]
    R --> S2["Quality Checks (Recall / Faithfulness)"]
    S1 --> Gate{"All Thresholds Met?"}
    S2 --> Gate
    Gate -->|Yes| Pass["Allow Merge / Deploy"]
    Gate -->|No| Block["Block PR + Show Failing Cases"]
```

**Navigation:** [README](README.md)
