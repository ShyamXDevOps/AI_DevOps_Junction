# Notes – Running AI on Kubernetes

- **GPU scheduling:** `nvidia.com/gpu` resource requests/limits, node selectors/taints/tolerations, and GPU operator.
- **Cold start & model weights:** Never bake multi-GB model weights into Docker images! Mount cached PVCs or pull from object storage at startup (init containers / shared volumes).
- **Serving stacks:** **vLLM**, **TGI**, **Ollama** (dev/small teams), **KServe** (standardized K8s model serving).
- **Autoscaling:** Standard CPU HPA is often poor for LLMs — scale on **queue depth / concurrent requests / GPU memory** (via KEDA or custom metrics).
- **Resilience:** Readiness probes (only route traffic *after* model finishes loading!), PodDisruptionBudgets, and egress NetworkPolicies.

**Navigation:** [README](README.md) | [Architecture](Architecture.md)
