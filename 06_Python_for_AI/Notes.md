# Notes – Python for AI Engineering

## Essential Skills Checklist
- **Virtual environments & packaging:** `venv`, `uv`, `requirements.txt` / `pyproject.toml`.
- **Structured data:** `json`, `yaml`, `dataclasses`, `pydantic` (for validating LLM JSON outputs!).
- **HTTP & APIs:** `urllib`, `httpx`, `requests`, timeouts, retries with exponential backoff.
- **Configuration & secrets:** `os.getenv()`, `.env` (gitignored!), secret managers (Key Vault / Secrets Manager).
- **Logging & observability:** `logging` module (structured JSON logs, never `print()` secrets!).
- **Error handling:** Treat LLM responses as untrusted external output — parse, validate types, fail gracefully.

**Navigation:** [README](README.md) | [Architecture](Architecture.md)
