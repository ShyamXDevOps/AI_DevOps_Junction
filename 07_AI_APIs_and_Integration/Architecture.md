# Architecture – Resilient LLM API Gateway / Client

```mermaid
flowchart LR
    App["DevOps App"] --> Client["LLM Client (Timeout + Backoff + Token Cap)"]
    Client --> Primary["Primary Endpoint (e.g., Ollama / Cloud API)"]
    Primary -->|429 / 5xx| Retry["Exponential Backoff (max 3 retries)"]
    Retry --> Primary
    Primary -->|Exhausted| Fallback["Deterministic Fallback Message"]
    Primary -->|200 OK| Log["Log Latency + Token Usage (No Secrets)"]
```

**Navigation:** [README](README.md)
