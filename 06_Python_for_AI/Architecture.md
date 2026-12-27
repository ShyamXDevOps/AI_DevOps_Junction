# Architecture – Structured Data Pipeline in Python

```mermaid
flowchart LR
    Raw["Raw Logs / YAML / Text"] --> Parse["Parser + Deduplicator"]
    Parse --> Model["LLM / API Call"]
    Model --> Val["Schema Validator (dataclass / Pydantic)"]
    Val -->|Valid| Out["JSON Report / Alert"]
    Val -->|Invalid| Fallback["Retry or Safe Error Fallback"]
```

**Navigation:** [README](README.md)
