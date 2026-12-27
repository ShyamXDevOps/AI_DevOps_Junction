# Architecture – AI-Powered CI/CD Pipeline Monitor

## 1. Overview

Exercise 02 combines **deterministic rule-based monitoring** (reliable counting and status classification) with **local LLM inference** (natural-language summarization and troubleshooting guidance) via Ollama.

Running the model locally keeps CI/CD logs inside the developer's environment instead of transmitting potentially sensitive logs to an external SaaS API.

## 2. End-to-End Architecture Flow

```mermaid
flowchart TD
    A["pipeline.log (CI/CD Logs)"] --> B["read_pipeline_logs()"]
    B --> C["analyse_logs() — Rule-Based Counter"]
    C --> D["Log Summary: INFO / WARNING / ERROR"]
    C --> E["Rule-Based Status (FAILED / REVIEW / OK)"]
    B --> F["Prompt Builder (DevOps / SRE Role)"]
    D --> F
    F --> G["HTTP POST /api/generate (Ollama Localhost)"]
    G --> H["Local LLM: qwen2.5:1.5b"]
    H --> I["AI-Generated Analysis Text"]
    D --> J["generate_report()"]
    E --> J
    I --> J
    B --> J
    J --> K["reports/analysis_report.md"]
    K --> L["Engineer Review & Validation"]
```

## 3. Component Breakdown

| Component | Function / File | Responsibility |
|---|---|---|
| Input Logs | `pipeline.log` (or CLI arg `sys.argv[1]`) | Timestamped `INFO`, `WARNING`, and `ERROR` CI/CD log entries |
| Log Reader | `read_pipeline_logs()` | Validates path existence and reads UTF-8 lines |
| Rule Engine | `analyse_logs()` | Deterministic log-level counting; guarantees `FAILED` detection cannot be hallucinated away |
| Prompt Layer | `ask_ollama()` | Frames the model as a DevOps/SRE engineer, injects counts + logs, and adds grounding guardrails |
| Local Inference | Ollama HTTP API (`localhost:11434`) | Runs `qwen2.5:1.5b` locally using `temperature: 0.2` for more consistent technical output |
| Error Handling | `main()` | Handles missing log files, HTTP errors, connection timeouts, and malformed JSON cleanly |
| Report Writer | `generate_report()` | Writes structured Markdown report to `reports/analysis_report.md` with original logs attached |

## 4. Design Comparison: Exercise 01 vs. Exercise 02

| Aspect | Exercise 01 (Traditional) | Exercise 02 (Hybrid Rule + AI) |
|---|---|---|
| Detection Method | Exact `INFO` / `WARNING` / `ERROR` rules | Exact rules **+** local LLM interpretation |
| Root Cause Explanation | Not provided | Generates hypotheses & next steps |
| Output Format | Console stdout | Console summary + saved Markdown report |
| External Dependencies | None (Python stdlib) | Python stdlib + local Ollama runtime |
| Predictability | Fully deterministic | Status is deterministic; prose is probabilistic |
| Failure Mode | Misses nuance across log lines | Small model may speculate or repeat advice |

## 5. Security, Privacy & Reliability Notes

1. **Data locality:** Logs are processed on `localhost:11434`, reducing external exposure compared to cloud LLM APIs.
2. **Secret hygiene:** Even for local testing, sanitize API keys, tokens, passwords, and connection strings from real CI/CD logs before feeding them into prompts.
3. **Human-in-the-loop:** The report ends with engineer review — it does **not** trigger automated fixes, rollbacks, or production commands.
4. **Low temperature (`0.2`):** Reduces randomness for incident analysis while keeping explanations readable.
5. **Failure visibility:** If Ollama is stopped or the model is missing, `ai_monitor.py` exits with a non-zero status and actionable troubleshooting text rather than crashing silently.

---

**Navigation:** [Exercise 02 README](README.md) | [Generated Report](reports/analysis_report.md) | [Module 01 Architecture](../../Architecture.md)
