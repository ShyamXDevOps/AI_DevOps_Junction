# Notes – AI Agent Architecture & Safety

## 1. Workflow vs Agent
- **Workflow:** Code controls the exact sequence (`Step A -> Step B -> Step C`). Predictable, cheap, preferred when steps are known!
- **Agent:** The LLM decides which tool to call next in a loop until the goal is achieved (e.g., **ReAct**: *Reason → Act → Observe → Repeat*).

## 2. Core Building Blocks
1. **Model (Brain):** Plans next step.
2. **Tools (Hands):** Typed functions (e.g., `get_pod_status`, `tail_logs`, `check_deploys`).
3. **Memory / State:** Short-term scratchpad (current run) + optional long-term memory.
4. **Guardrails (Brakes):** `max_steps`, token/cost budget, read-only tool allowlists, human-in-the-loop approval for mutations.

## 3. Golden Rule for Production Ops Agents
Start **read-only** (diagnose & recommend). Only graduate to write actions inside strict **PR/approval workflows** with full audit trails and instant rollback.

**Navigation:** [README](README.md) | [Architecture](Architecture.md)
