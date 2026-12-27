# Architecture – Classical ML Lifecycle

```mermaid
flowchart LR
    A["Raw Metrics / Logs"] --> B["Cleaning & Feature Pipeline"]
    B --> C["Split: Train / Val / Test"]
    C --> D["Model Training & Tuning"]
    D --> E["Evaluation (Precision/Recall/F1)"]
    E --> F["Model Registry"]
    F --> G["Serving Endpoint"]
    G --> H["Drift & Latency Monitoring"]
    H -->|Retrain Trigger| B
```

**Navigation:** [README](README.md) | [Notes](Notes.md)
