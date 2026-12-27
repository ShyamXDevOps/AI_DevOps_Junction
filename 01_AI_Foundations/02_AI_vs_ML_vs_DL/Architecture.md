# Architecture – Rule-Based vs ML vs Deep Learning

```mermaid
flowchart LR
    subgraph R["1. Rule-Based"]
        R1["Input Metrics"] --> R2["Hard-coded Rules (CPU > 85%)"] --> R3["Alert"]
    end
    subgraph M["2. Classical ML"]
        M1["Historical Metrics + Labels"] --> M2["Feature Engineering"] --> M3["ML Model (e.g., Baseline / Tree)"] --> M4["Anomaly Score / Class"]
    end
    subgraph D["3. Deep Learning / LLM"]
        D1["Raw Unstructured Logs / Text"] --> D2["Tokenization / Multi-Layer Neural Net"] --> D3["Learned Representations"] --> D4["Summary / Root-Cause Draft"]
    end
```

## Choosing the Right Layer in Production

```mermaid
flowchart TD
    Q1{"Can exact logic or regex solve it?"}
    Q1 -->|Yes| A1["Use Deterministic Rule"]
    Q1 -->|No| Q2{"Is data structured / numeric metrics?"}
    Q2 -->|Yes| A2["Use Statistical / Classical ML"]
    Q2 -->|No| A3["Use Deep Learning / LLM (+ Guardrails)"]
```

**Navigation:** [Module 02 README](README.md) | [Notes](Notes.md)
