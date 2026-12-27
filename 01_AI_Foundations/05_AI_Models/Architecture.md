# Architecture – Model Routing Strategy

```mermaid
flowchart TD
    Req["DevOps AI Request"] --> Sec{"Contains Sensitive / Restricted Data?"}
    Sec -->|Yes| Local["Self-Hosted Open-Weight (Ollama / vLLM in VPC)"]
    Sec -->|No| Task{"Simple Extraction / Classification?"}
    Task -->|Yes| Small["Fast Small Model (Low Cost)"]
    Task -->|No| Frontier["Larger / Reasoning Model (Higher Accuracy)"]
```

**Navigation:** [Module 05 README](README.md) | [Notes](Notes.md)
