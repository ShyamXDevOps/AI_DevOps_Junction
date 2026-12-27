# Interview Questions – AI APIs & Integration

### 1. What happens in a CI/CD pipeline if the external LLM API experiences an outage?
With proper design, the AI analysis step is **advisory and fail-open** (times out cleanly, retries briefly, logs a warning, skips the AI summary) while the actual build/test/security gates remain authoritative.

**Navigation:** [README](README.md)
