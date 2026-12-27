# Architecture – Discriminative vs Generative AI

```mermaid
flowchart LR
    subgraph D["Discriminative AI"]
        D1["Input (Log / Metric)"] --> D2["Classifier"] --> D3["Label / Score (e.g., FAILED: 0.94)"]
    end
    subgraph G["Generative AI"]
        G1["Prompt + Context"] --> G2["Foundation Model (LLM)"] --> G3["New Content (Code / Summary / Steps)"]
    end
```

**Navigation:** [Module 04 README](README.md) | [Notes](Notes.md)
