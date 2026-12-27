# Interview Questions – AI Security

### 1. Why is `eval(llm_response)` or `os.system(llm_cmd)` dangerous even with a great system prompt?
Prompting is probabilistic and bypassable via injection or hallucination. Never execute raw model output directly; use structured intents mapped to a strict allowlist with parameter validation and approval checks.

**Navigation:** [README](README.md)
