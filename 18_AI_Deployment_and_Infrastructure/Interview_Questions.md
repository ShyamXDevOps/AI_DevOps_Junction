# Interview Questions – AI Deployment

### 1. What does quantization trade off?
Reduces precision of model weights (e.g., `FP16 -> Q4_K_M`) to cut VRAM/RAM usage and speed up memory-bound inference, at the cost of a small (model- and task-dependent) drop in output quality. Always benchmark with evals after quantizing!

**Navigation:** [README](README.md)
