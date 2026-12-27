# Exercise – Kubernetes AI Serving Manifest Validator

Checks a sample Kubernetes inference Deployment YAML for production readiness: pinned image tag, `resources.requests`/`limits`, `readinessProbe`, `runAsNonRoot`, and no plaintext secrets.

```bash
python3 check_manifest.py
```

**Navigation:** [Deployment README](../../README.md)
