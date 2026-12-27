# Exercise – Resilient LLM Client (Mock + Live Ollama Modes)

Demonstrates **timeout, bounded retry, exponential backoff + jitter, and graceful fallback**. Runs out-of-the-box in `--mock` mode (no network/Ollama required), or pass `--live` to call local Ollama.

```bash
python3 llm_client.py --mock
# Optional live test (requires running Ollama):
python3 llm_client.py --live
```

**Navigation:** [AI APIs README](../../README.md)
