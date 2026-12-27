import math
import re
import sys
from pathlib import Path

SAMPLE_LOG = """2026-12-27 10:00:00 | INFO | Pipeline started for service=payments-api
2026-12-27 10:00:12 | INFO | Running pytest suite (142 tests)
2026-12-27 10:00:45 | WARNING | Retry 1/3 pulling ghcr.io/org/base:3.12
2026-12-27 10:01:02 | ERROR | dial tcp 10.0.4.21:443: i/o timeout
2026-12-27 10:01:03 | ERROR | Build step 'docker-build' exited with code 1
"""


def estimate_tokens(text: str) -> int:
    # Practical heuristic combining punctuation/symbol splits and ~4 chars/token
    pieces = re.findall(r"[A-Za-z0-9]+|[^A-Za-z0-9\s]", text)
    char_est = math.ceil(len(text) / 4)
    return max(len(pieces), char_est)


def main():
    if len(sys.argv) > 1:
        p = Path(sys.argv[1])
        text = p.read_text(encoding="utf-8")
        source = str(p)
    else:
        text = SAMPLE_LOG
        source = "built-in sample log"

    tokens = estimate_tokens(text)
    print(f"Source          : {source}")
    print(f"Characters      : {len(text)}")
    print(f"Lines           : {len(text.splitlines())}")
    print(f"Estimated tokens: ~{tokens} (heuristic — use provider tokenizer for exact billing)")
    print("\nContext Window Check:")
    for name, ctx in [("Small Local (4K)", 4096), ("Local Qwen (32K)", 32768), ("Large API (128K)", 128000)]:
        pct = (tokens / ctx) * 100
        status = "OK" if pct < 60 else ("TIGHT" if pct < 90 else "CHUNK REQUIRED")
        print(f"  {name:<18}: {pct:5.2f}% used -> {status}")

    print("\nIllustrative API Cost (per 1,000 identical pipeline runs, input only):")
    for rate in (0.15, 0.50, 3.00):
        cost_1k = (tokens * 1000 / 1_000_000) * rate
        print(f"  @${rate:.2f}/1M tokens : ${cost_1k:.4f}")


if __name__ == "__main__":
    main()
