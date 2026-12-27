# Architecture – Defense-in-Depth Guardrails

```mermaid
flowchart LR
    In["Raw Logs / User Input"] --> Red["Secret Redactor"]
    Red --> Inj["Injection Detector"]
    Inj --> LLM["LLM (Least-Privilege Context)"]
    LLM --> Out["Output Validator + Policy Check"]
    Out --> Aud["Audit Log + Human Review"]
```

**Navigation:** [README](README.md)
