# Project – Kubernetes Troubleshooting Agent

> **Implementation Status:** `Not Started` — Blueprint Ready

## Objective

Read-only ReAct agent inspecting pods, events, previous logs, and recent rollouts to draft safe root-cause analyses.

## Prerequisite Phases

- Phases 5 & 8 (10_AI_Agents, 17_Cloud_Native_AI)

## Recommended Tech Stack

- Python, Read-only K8s RBAC ServiceAccount, Bounded Tool Loop, Audit Logging

## Target Acceptance Criteria

- Diagnoses CrashLoopBackOff, OOMKilled, and ImagePullBackOff using read-only permissions with `max_steps` cap and zero auto-mutation.

---

**Navigation:** [Master README](../../README.md) | [Learning Tracker](../../00_Roadmap_and_Planning/Learning_Tracker.md)
