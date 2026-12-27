# Architecture – Autoregressive Transformer Inference

```mermaid
flowchart LR
    T["Input Text (Prompt + Logs)"] --> Tok["Tokenizer (Text -> Token IDs)"]
    Tok --> Emb["Embeddings + Position Encoding"]
    Emb --> Blocks["N Transformer Blocks (Self-Attention + MLP + KV Cache)"]
    Blocks --> Logits["Logits (Vocab Probabilities)"]
    Logits --> Sample["Sampling (temperature / top_p)"]
    Sample --> Next["Next Token"]
    Next -->|Loop until stop/max_tokens| Blocks
    Next --> Detok["Detokenizer -> Output Text"]
```

**Navigation:** [README](README.md) | [Notes](Notes.md)
