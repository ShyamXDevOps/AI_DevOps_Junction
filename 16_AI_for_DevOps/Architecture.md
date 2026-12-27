# Architecture – Hybrid DevSecOps CI Pipeline

```mermaid
flowchart LR
    PR["Pull Request"] --> Scan["Deterministic Checks (Tests / Trivy / Hadolint)"]
    Scan -->|Findings| AI["AI Summarizer (Prioritize + Explain)"]
    AI --> Comment["PR Review Comment"]
    Scan -->|Pass/Fail Gate| Merge["Branch Protection Gate"]
```

**Navigation:** [README](README.md)
