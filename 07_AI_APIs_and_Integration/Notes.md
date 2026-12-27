# Notes – Production AI API Integration

## Reliability Checklist
1. **Explicit timeouts:** Never wait forever on an HTTP call.
2. **Bounded retries + exponential backoff + jitter:** Retry only transient errors (`429`, `500`, `502`, `503`, `504`, network resets) — **never** blindly retry `400`/`401`/`403`.
3. **Rate limits (`429`):** Respect `Retry-After` headers.
4. **Circuit breaker / fallback:** If the LLM API is down, degrade gracefully (still report deterministic CI/CD failure!).
5. **Streaming (SSE):** Improves perceived UX for interactive chat CLIs; batch (`stream: false`) is simpler for CI/CD jobs.
6. **Provider abstraction:** Swap Ollama ↔ OpenAI ↔ Claude via config (`LLM_BASE_URL`, `LLM_MODEL`, `LLM_API_KEY`).

**Navigation:** [README](README.md) | [Architecture](Architecture.md)
