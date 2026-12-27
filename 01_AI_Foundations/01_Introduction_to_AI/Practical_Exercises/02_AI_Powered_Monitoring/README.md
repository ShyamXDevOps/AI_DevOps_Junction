# Practical Exercise 02 – AI-Powered CI/CD Monitoring

## Objective

Extend traditional rule-based CI/CD monitoring (Exercise 01) by connecting Python to a **locally hosted LLM (Ollama + Qwen 2.5 1.5B)** to summarize failures, suggest possible root causes, recommend troubleshooting steps, and generate a structured Markdown report — **without sending logs to external cloud APIs**.

## Technologies

- **Python 3** (standard library only — no external pip packages required)
- **Ollama** (local LLM runtime & HTTP REST API)
- **Qwen 2.5 1.5B** (`qwen2.5:1.5b`)
- **Linux / WSL Ubuntu**

## Project Structure

```text
02_AI_Powered_Monitoring/
├── README.md
├── Architecture.md
├── ai_monitor.py
├── pipeline.log
├── requirements.txt
└── reports/
    └── analysis_report.md   # Generated after running ai_monitor.py
```

## Prerequisites

1. **Install and start Ollama:**
   Ensure the Ollama service is running and listening on `http://localhost:11434`.
   ```bash
   ollama serve
   ```
2. **Pull the default local model:**
   ```bash
   ollama pull qwen2.5:1.5b
   ollama list
   ```
3. **Verify API connectivity:**
   ```bash
   curl http://localhost:11434/api/tags
   ```

## Configuration (Optional Environment Variables)

| Variable | Default | Purpose |
|---|---|---|
| `OLLAMA_MODEL` | `qwen2.5:1.5b` | Local Ollama model name to query |
| `OLLAMA_API_URL` | `http://localhost:11434/api/generate` | Ollama generate API endpoint |

## How to Run

```bash
# Default (reads pipeline.log in the current directory)
python3 ai_monitor.py

# Analyze a custom log file
python3 ai_monitor.py /path/to/another.log
```

## How It Works

1. Reads the CI/CD pipeline log file line by line.
2. Performs **deterministic rule-based counting** of `INFO`, `WARNING`, and `ERROR` entries.
3. Builds a structured DevOps/SRE prompt containing the summary and raw logs.
4. Sends a POST request to the local Ollama REST API (`stream: false`, `temperature: 0.2`).
5. Generates a Markdown report combining deterministic counts, rule-based status, AI analysis, and original logs.
6. Saves the report to `reports/analysis_report.md`.

## Verified Execution Results (2026-12-27)

Tested in WSL Ubuntu with **Python 3.14.4**, **Ollama 0.40.25**, and **`qwen2.5:1.5b`**:

- **Log file:** `pipeline.log` (12 lines)
- **Rule-based counts:** `INFO: 8`, `WARNING: 1`, `ERROR: 3`
- **Rule-based status:** `FAILED`
- **Ollama endpoint:** `http://localhost:11434/api/generate`
- **Generated report:** [`reports/analysis_report.md`](reports/analysis_report.md)
- **Exit code:** `0`

### Honest Observations for Learners (Why Human Review Matters)

Even when working end-to-end, compact local models (`1.5B` parameters) show realistic limitations:

- **Good:** Accurately linked the Docker image build failure to the base image download failure and registry connection timeout.
- **Limitation 1 (Over-broad hypothesis):** Mentioned "incorrect credentials" even though the log reported a connection timeout, not an authentication error (`401`/`403`).
- **Limitation 2 (Repetition):** Repeated similar checklist items across troubleshooting, corrective, and preventive sections.
- **Takeaway:** Always keep **deterministic rule checks** as the source of truth for pass/fail status, treat LLM output as a troubleshooting draft, and never auto-execute AI-generated production changes.

## Status

**Completed** — Syntax fixed, executed end-to-end against local Ollama (`qwen2.5:1.5b`), and generated report verified on `2026-12-27`.

---

**Navigation:** [Exercise 01 — Traditional Monitoring](../01_Traditional_Monitoring/README.md) | [Architecture](Architecture.md) | [Module 01 README](../../README.md) | [Master README](../../../../README.md)
