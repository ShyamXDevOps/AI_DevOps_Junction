# Interview Questions – Cloud-Native AI

### 1. Why is CPU-based HPA suboptimal for autoscaling LLM serving pods?
LLM pods are typically **GPU-compute or KV-cache memory bound**, not CPU-bound. Scale on **pending request queue length, TTFT latency, or GPU utilization** via custom metrics / KEDA.

**Navigation:** [README](README.md)
