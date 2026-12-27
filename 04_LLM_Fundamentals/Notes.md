# Notes – LLM Fundamentals

## 1. Tokens & Context Windows
- LLMs read **tokens** (sub-word chunks), not raw characters or words.
- **Rough rule of thumb:** `1 token ≈ 4 English characters` (or `~0.75 words`). Structured logs, JSON, YAML, and UUIDs often split into **more** tokens per character!
- **Context window** = `system prompt + user prompt + retrieved docs + conversation history + generated output`. Exceeding it causes truncation or API errors.

## 2. Transformer & Self-Attention (High Level)
- Introduced in *"Attention Is All You Need"* (2017).
- **Self-attention** lets every token weigh its relevance to every other token in the context simultaneously (unlike older sequential RNNs).
- **Decoder-only LLMs** (GPT, Claude, Llama, Qwen) generate text autoregressively: **one token at a time**, appending each predicted token back to the input.

## 3. Decoding / Sampling Parameters

| Parameter | Effect | DevOps Recommendation |
|---|---|---|
| `temperature` | Randomness (`0.0` = most deterministic, `>1.0` = creative) | `0.0–0.2` for log analysis, JSON, code review |
| `top_p` | Nucleus sampling (keeps smallest token set summing to `p`) | Usually tune `temperature` OR `top_p`, not both aggressively |
| `max_tokens` | Caps output length (cost & latency control) | Always set an explicit cap in production pipelines |
| `seed` | Best-effort reproducibility (provider-dependent) | Useful in eval harnesses |

## 4. Latency Metrics
- **TTFT (Time To First Token):** How fast streaming starts.
- **Tokens/sec (Throughput):** Speed of generating the rest of the answer.

**Navigation:** [README](README.md) | [Architecture](Architecture.md)
