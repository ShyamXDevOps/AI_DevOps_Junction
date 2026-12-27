# Interview Questions – LLM Fundamentals

### 1. Why should you pre-filter CI/CD logs before calling an LLM?
1. Stay safely inside the context window.
2. Cut token cost and TTFT latency.
3. Remove repetitive noise so the model focuses on real error context ("lost-in-the-middle" mitigation).
4. Reduce risk of exposing sensitive data.

### 2. What is KV caching in LLM inference?
During autoregressive generation, storing previous tokens' Key and Value attention tensors avoids recomputing attention for the entire prompt on every newly generated token, dramatically speeding up inference at the cost of GPU/RAM memory.

**Navigation:** [README](README.md)
