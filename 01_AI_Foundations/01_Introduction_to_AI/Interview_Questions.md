# Interview Questions – Module 01: Introduction to AI

Focused on **DevOps, SRE, and Platform Engineering** interviews.

---

### 1. How would you explain AI to a DevOps engineer in 30 seconds?
AI is software that learns patterns from data instead of relying solely on hard-coded `if/else` rules. In DevOps, it complements deterministic tools (alerts, exit codes, health checks) by summarizing messy logs, detecting subtle anomalies, and suggesting troubleshooting steps — while humans still approve production changes.

### 2. What is the difference between training and inference?
- **Training:** Learning model parameters from large datasets (compute-intensive, done offline or during fine-tuning).
- **Inference:** Running new input through an already-trained model to get a prediction or text response (what happens when your CI/CD script calls Ollama or OpenAI).

### 3. Why can't AI completely replace traditional CI/CD monitoring?
Traditional monitoring is **deterministic, cheap, fast, and auditable** (e.g., exit code `!= 0`, HTTP `500 > 1%`). LLMs are **probabilistic**, slower, cost compute/tokens, and can hallucinate. Production systems combine both: rules detect failures reliably; AI speeds up triage and explanation.

### 4. What risks come with sending CI/CD or Kubernetes logs to external LLMs?
1. **Data leakage:** Tokens, passwords, connection strings, customer PII, internal hostnames.
2. **Compliance violations:** Data leaving approved regions/VPCs.
3. **Indirect prompt injection:** Malicious strings inside logs or PR comments trying to steer the AI output.

**Mitigations:** Secret redaction before sending, VPC/local inference (e.g., Ollama/vLLM), data-retention opt-outs, and audit logging.

### 5. What does "human-in-the-loop" mean for AI-powered DevOps automation?
AI can **read, analyze, summarize, and draft** fixes (PRs, runbook steps, root-cause hypotheses), while **mutating actions** (production deploys, rollbacks, IAM changes, deleting PVCs) require explicit human approval, RBAC, and dry-run verification.

### 6. Give 5 practical ways AI helps DevOps engineers today.
1. CI/CD pipeline failure summarization and triage.
2. Grouping/correlating noisy Prometheus/Alertmanager alerts.
3. Explaining SAST/SCA/container vulnerability findings and prioritizing remediation.
4. Drafting and reviewing Dockerfiles, Terraform, and Kubernetes manifests.
5. Internal runbook Q&A using Retrieval-Augmented Generation (RAG).

---

**Navigation:** [Module 01 README](README.md) | [Quiz 01](Quizzes/Quiz_01.md) | [References](References.md)
