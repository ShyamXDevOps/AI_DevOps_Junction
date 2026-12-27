import json
import os
import random
import sys
import time
import urllib.error
import urllib.request

API_URL = os.getenv("OLLAMA_API_URL", "http://localhost:11434/api/generate")
MODEL = os.getenv("OLLAMA_MODEL", "qwen2.5:1.5b")


def call_with_retry(fn, max_retries: int = 3, base_delay: float = 0.2):
    for attempt in range(1, max_retries + 1):
        try:
            return fn(attempt)
        except (urllib.error.URLError, TimeoutError, RuntimeError) as exc:
            if attempt == max_retries:
                raise
            delay = base_delay * (2 ** (attempt - 1)) + random.uniform(0, 0.1)
            print(f"[Attempt {attempt}] Transient error ({exc}) -> retrying in {delay:.2f}s")
            time.sleep(delay)


def mock_call(attempt: int) -> str:
    if attempt < 2:
        raise RuntimeError("HTTP 503 Service Unavailable (simulated)")
    return json.dumps({"status": "ok", "attempt": attempt, "summary": "Simulated LLM triage response."})


def live_ollama_call(prompt: str) -> str:
    payload = json.dumps({"model": MODEL, "prompt": prompt, "stream": False, "options": {"temperature": 0.2}}).encode()
    req = urllib.request.Request(API_URL, data=payload, headers={"Content-Type": "application/json"}, method="POST")
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode("utf-8")).get("response", "").strip()


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "--mock"
    if mode == "--live":
        try:
            out = call_with_retry(lambda _: live_ollama_call("In one sentence, what is CI/CD?"), max_retries=2)
            print("Live response:\n", out)
        except Exception as exc:
            print(f"Live call failed gracefully: {exc}")
    else:
        print("Running simulated retry/backoff demo (--mock)...")
        out = call_with_retry(mock_call, max_retries=3)
        print("Succeeded:", out)


if __name__ == "__main__":
    main()
