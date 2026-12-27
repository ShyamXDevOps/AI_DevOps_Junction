# Notes – Quantization, Sizing & Deployment

## 1. Quick VRAM Memory Rule of Thumb
- **FP16 / BF16 (2 bytes/param):** `7B model ≈ 14 GB` weights (+ KV cache/overhead ≈ 18–24 GB VRAM)
- **INT8 (1 byte/param):** `7B model ≈ 7 GB` weights
- **4-bit Quantized (e.g., `Q4_K_M`):** `7B model ≈ 4.5 GB` weights (`1.5B ≈ 1 GB`, just like `qwen2.5:1.5b` in Exercise 02!)

## 2. Deployment Pattern Trade-offs
| Pattern | Pros | Cons |
|---|---|---|
| **Managed API** | Zero GPU ops, frontier models | Per-token cost, external data boundary |
| **Local Dev (Ollama)** | 1-command setup, full privacy | Best for dev/small teams, not high-QPS prod |
| **Self-Hosted Prod (vLLM / TGI on K8s)** | Continuous batching, high throughput, VPC privacy | Requires GPU ops, scaling, security patching |

**Navigation:** [README](README.md) | [Architecture](Architecture.md)
