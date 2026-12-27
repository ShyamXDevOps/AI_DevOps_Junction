# Architecture – Safe Delimited Prompt Template

```mermaid
flowchart TD
    S["System Message (Role + Safety Rules + Schema)"] --> M["Prompt Assembler"]
    D["Untrusted Data (Sanitized Logs / YAML / Diff)"] --> R["Secret Redaction + Delimiters"]
    R --> M
    E["Optional Few-Shot Examples"] --> M
    M --> LLM["LLM API / Ollama"]
    LLM --> V["Output Validator (JSON Schema / Rules)"]
```

**Navigation:** [README](README.md) | [Notes](Notes.md)
