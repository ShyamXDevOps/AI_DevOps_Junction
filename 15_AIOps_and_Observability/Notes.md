# Notes – AIOps & LLM Observability

## 1. Classic AIOps
- **Event deduplication & correlation:** Collapse 50 symptom alerts into 1 actionable incident grouped by service/time window/topology.
- **Dynamic baselines:** Detect unusual error rate or latency shifts without fragile static thresholds.
- **Root-cause hints:** Link alerts to recent deployments, config changes, or infra events.

## 2. Observing AI Apps Themselves (LLMOps Telemetry)
Track **every** LLM call with traces (e.g., Langfuse, Arize Phoenix, OpenTelemetry):
- Latency (`TTFT`, total time)
- Input / output tokens & estimated cost
- Model version, prompt version, retrieved doc IDs
- Error / timeout / retry rates
- User feedback (thumbs up/down)

**Navigation:** [README](README.md) | [Architecture](Architecture.md)
