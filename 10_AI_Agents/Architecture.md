# Architecture – Bounded ReAct DevOps Agent

```mermaid
flowchart TD
    G["Goal: Investigate Pod Failure"] --> L["Agent Loop (step <= max_steps)"]
    L --> T["Select Read-Only Tool"]
    T --> E["Execute Tool (Allowlist + Timeout)"]
    E --> O["Observe Tool Output"]
    O --> D{"Root Cause Found?"}
    D -->|No| L
    D -->|Yes| R["Draft Finding + Proposed Fix"]
    R --> H["Human Approval Gate (Required for Any Mutation)"]
```

**Navigation:** [README](README.md)
