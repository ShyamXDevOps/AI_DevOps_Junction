# Notes – AI Across the DevOps Lifecycle

| Stage | High-Value AI Use Case | Deterministic Pair |
|---|---|---|
| Plan / Code | Summarize PR diffs & risky changes | Code owners & tests |
| Build / CI | Triage failed build logs (like Exercise 02!) | Exit codes & log parser |
| Security (DevSecOps) | Explain SAST/SCA/Trivy findings & draft patch | Scanners (Trivy, Semgrep, Gitleaks) |
| IaC / Containers | Explain `terraform plan` & Dockerfile hardening | `tfsec`, `hadolint`, `checkov`, `plan` |
| Operate / SRE | Incident timeline & postmortem draft | Prometheus, Grafana, Alertmanager |

**Pattern:** Always run the **deterministic scanner first**, then let AI explain and prioritize the real findings.

**Navigation:** [README](README.md) | [Architecture](Architecture.md)
