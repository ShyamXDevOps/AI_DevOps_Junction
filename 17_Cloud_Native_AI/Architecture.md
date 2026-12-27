# Architecture – Cloud-Native LLM Serving on Kubernetes

```mermaid
flowchart TD
    Ing["Ingress / API Gateway (TLS + Rate Limit)"] --> Svc["K8s Service"]
    Svc --> P1["vLLM / Inference Pod (GPU)"]
    Svc --> P2["vLLM / Inference Pod (GPU)"]
    PVC["Model Cache PVC / Object Storage"] -.-> P1
    PVC -.-> P2
    KEDA["KEDA / Custom Metrics Autoscaler"] -.->|Queue Depth| P1
    Prom["Prometheus + Grafana"] -.-> P1
```

**Navigation:** [README](README.md)
