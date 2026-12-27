# Architecture – Foundation Model Training Pipeline

```mermaid
flowchart LR
    A["Web + Code Corpus"] --> B["Pretraining (Next-Token Prediction)"]
    B --> C["Base Model"]
    C --> D["Supervised Fine-Tuning (SFT)"]
    D --> E["Alignment (RLHF / DPO)"]
    E --> F["Chat / Instruct Model"]
    F --> G["Served via API / Ollama / vLLM"]
```

**Navigation:** [README](README.md) | [Notes](Notes.md)
