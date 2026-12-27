import json
import os
import sys
import urllib.error
import urllib.request
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

# CONFIGURATION
MODEL = os.getenv("OLLAMA_MODEL", "qwen2.5:1.5b")
API_URL = os.getenv(
    "OLLAMA_API_URL",
    "http://localhost:11434/api/generate"
)

LOG_FILE = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("pipeline.log")
REPORT_DIR = Path("reports")
REPORT_FILE = REPORT_DIR / "analysis_report.md"


def read_pipeline_logs(log_path: Path = LOG_FILE) -> list[str]:
    if not log_path.exists():
        raise FileNotFoundError(f"Log file not found: {log_path}")

    return log_path.read_text(encoding="utf-8").splitlines()


def analyse_logs(logs: list[str]) -> Counter:
    counts = Counter()

    for line in logs:
        for level in ("INFO", "WARNING", "ERROR"):
            if f"| {level} |" in line:
                counts[level] += 1
                break

    for level in ("INFO", "WARNING", "ERROR"):
        counts.setdefault(level, 0)

    return counts


def ask_ollama(logs: list[str], counts: Counter) -> str:
    prompt = f"""
You are an experienced DevOps and SRE engineer.

Analyse the following CI/CD pipeline execution logs.

LOG SUMMARY:
INFO: {counts['INFO']}
WARNING: {counts['WARNING']}
ERROR: {counts['ERROR']}

PIPELINE LOGS:
{chr(10).join(logs)}

Provide the following:

1. Executive summary
2. Identified pipeline failures
3. Possible root causes
4. Recommended troubleshooting steps
5. Corrective actions
6. Preventive measures

Important:
- Base conclusions on the supplied logs.
- Clearly distinguish confirmed facts from hypotheses.
- Do not invent missing technical information.
- Do not recommend blindly executing production changes.
"""

    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0.2
        }
    }

    data = json.dumps(payload).encode("utf-8")

    request = urllib.request.Request(
        API_URL,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    print("\nConnecting to Ollama...")
    print(f"Endpoint: {API_URL}")
    print(f"Model   : {MODEL}")

    with urllib.request.urlopen(request, timeout=300) as response:
        result = json.loads(response.read().decode("utf-8"))

    ai_text = result.get("response", "").strip()
    if not ai_text:
        raise ValueError("Ollama returned an empty response.")

    return ai_text


def generate_report(logs: list[str], counts: Counter, ai_response: str, log_path: Path = LOG_FILE) -> Path:
    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    if counts["ERROR"] > 0:
        status = "FAILED"
    elif counts["WARNING"] > 0:
        status = "REVIEW REQUIRED"
    else:
        status = "NO ERRORS DETECTED"

    report = f"""# AI-Powered CI/CD Failure Analysis

## Execution Information

- Generated: {datetime.now(timezone.utc).isoformat()}
- AI Model: {MODEL}
- Log Source: {log_path}

## Traditional Log Summary

| Log Level | Count |
|---|---:|
| INFO | {counts['INFO']} |
| WARNING | {counts['WARNING']} |
| ERROR | {counts['ERROR']} |

## Rule-Based Pipeline Status

**{status}**

## AI-Generated Analysis

{ai_response}

## Original Pipeline Logs

```text
{chr(10).join(logs)}
```
"""

    REPORT_FILE.write_text(report, encoding="utf-8")
    return REPORT_FILE


def main() -> int:
    print("=" * 55)
    print("       AI-POWERED CI/CD PIPELINE MONITOR")
    print("=" * 55)

    try:
        logs = read_pipeline_logs(LOG_FILE)
        counts = analyse_logs(logs)

        print(f"\nLog file        : {LOG_FILE}")
        print(f"INFO messages   : {counts['INFO']}")
        print(f"WARNING messages: {counts['WARNING']}")
        print(f"ERROR messages  : {counts['ERROR']}")

        ai_response = ask_ollama(logs, counts)
        report_path = generate_report(logs, counts, ai_response, LOG_FILE)

        print("\nAnalysis completed successfully.")
        print(f"Report saved to : {report_path}")
        print("=" * 55)
        return 0

    except FileNotFoundError as exc:
        print(f"\nERROR: {exc}", file=sys.stderr)
        return 1
    except urllib.error.HTTPError as exc:
        print(f"\nERROR: Ollama API returned HTTP {exc.code}: {exc.reason}", file=sys.stderr)
        print(f"Verify model '{MODEL}' is pulled: ollama pull {MODEL}", file=sys.stderr)
        return 1
    except (urllib.error.URLError, TimeoutError) as exc:
        print(f"\nERROR: Could not connect to Ollama at {API_URL}: {exc}", file=sys.stderr)
        print("Ensure Ollama is running (ollama serve) and retry.", file=sys.stderr)
        return 1
    except (json.JSONDecodeError, ValueError) as exc:
        print(f"\nERROR: Invalid response from Ollama: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
