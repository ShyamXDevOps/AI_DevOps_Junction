# Practical Exercise 01 – Traditional CI/CD Monitoring

## Objective

Understand how traditional monitoring detects pipeline failures using predefined rules and log-level classification.

## Technologies

- Python 3
- Linux / WSL Ubuntu
- CI/CD pipeline logs
- Python collections and file handling

## Project Structure

```text
01_Traditional_Monitoring/
├── README.md
├── monitor.py
├── pipeline.log
├── pipeline_failure.log
└── pipeline_success.log
```

## How It Works

1. The monitoring script reads pipeline.log.
2. It processes each log entry.
3. It identifies INFO, WARNING and ERROR messages.
4. It counts each log category.
5. It displays detected errors and warnings.
6. It reports the pipeline status.

## Execution

```bash
# Default (reads pipeline.log — failure scenario)
python3 monitor.py

# Explicit scenarios
python3 monitor.py pipeline_failure.log
python3 monitor.py pipeline_success.log
```

## Monitoring Rules

| Log Level | Monitoring Action |
|---|---|
| INFO | Record normal activity |
| WARNING | Display warning |
| ERROR | Mark pipeline as failed |

## Expected Learning

- Understand log-based monitoring.
- Learn basic Python log processing.
- Identify pipeline errors.
- Understand predefined monitoring rules.
- Generate a basic monitoring report.

## Limitations

This implementation uses predefined log levels.

It cannot independently understand unfamiliar errors, identify complex relationships between events or provide intelligent root cause analysis.

These limitations introduce the need for advanced monitoring techniques and AI-assisted troubleshooting.

## Status

Practical Exercise 01 – Implementation completed after successful execution and verification.

---

## Execution Results

### Scenario 1: Failed Pipeline

- Total log entries: 11
- INFO: 8
- WARNING: 1
- ERROR: 2
- Result: FAILED

The monitoring script detected Docker image build failures.

### Scenario 2: Successful Pipeline

- Total log entries: 10
- INFO: 10
- WARNING: 0
- ERROR: 0
- Result: SUCCESS

The monitoring script confirmed successful pipeline execution.

### Key Observation

Traditional monitoring detects failures using predefined rules.

It identifies error messages but does not independently understand complex root causes or recommend intelligent corrective actions.

### Practical Learning Outcome

- Successfully implemented a Python-based monitoring script.
- Tested both successful and failed pipeline scenarios.
- Understood log-level classification.
- Learned how predefined rules detect pipeline failures.
- Identified limitations of traditional monitoring.

