# Interview Questions – AI Agents

### 1. How would you safely deploy a Kubernetes troubleshooting agent?
Give it a read-only `ServiceAccount` (`get`/`list` pods, events, logs — **no** `delete`/`patch`/`secrets`!), set `max_steps` & timeouts, sanitize log outputs, log every tool call for audit, and output recommended commands for a human to approve.

**Navigation:** [README](README.md)
