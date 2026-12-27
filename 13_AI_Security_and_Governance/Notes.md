# Notes – AI Security & Governance

## Key Risks (OWASP LLM Top 10 Focus)
1. **Prompt Injection (Direct & Indirect):** Malicious instructions hidden in logs, PR descriptions, or web pages trying to hijack the LLM.
2. **Sensitive Information Disclosure:** Leaking API keys, tokens, PII, or internal configs into prompts or responses.
3. **Excessive Agency:** Giving an agent destructive permissions (`delete`, `admin`) without human approval.
4. **Insecure Output Handling:** Passing raw LLM output directly to `bash`, `eval()`, SQL, or HTML without sanitization.
5. **Supply Chain:** Unverified third-party model weights, plugins, or MCP servers.

## Defense-in-Depth Layers
- **Input guardrail:** Secret redaction + prompt injection heuristics + size limits.
- **Least privilege:** Read-only tokens, network egress control, isolated sandbox.
- **Output guardrail:** Schema validation, command allowlists, human approval gates.
- **Governance:** Audit logs, data retention policies, approved model registry.

**Navigation:** [README](README.md) | [Architecture](Architecture.md)
