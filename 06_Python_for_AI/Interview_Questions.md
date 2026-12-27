# Interview Questions – Python for AI

### 1. How do you make an AI pipeline resilient when an LLM returns malformed JSON?
1. Use native structured output / JSON mode if the provider supports it.
2. Validate against a strict schema (`pydantic`).
3. Retry once with the validation error message (bounded retries).
4. Fall back safely to deterministic status / raw output rather than crashing the pipeline.

**Navigation:** [README](README.md)
