# Quiz 01 – Generative AI

**1. What is the difference between a base model and an instruct/chat model?**
- A) Base models only predict text continuations; instruct models are tuned to follow user instructions safely.
- B) Base models run without weights.
- C) Instruct models never use tokens.

<details><summary>Show Answer</summary>**A.** SFT + RLHF/DPO turn a raw next-token predictor into a helpful instruction-following assistant.</details>

**2. Which pattern best solves outdated knowledge (like a new internal runbook)?**
- A) Increasing temperature to `2.0`
- B) Retrieval-Augmented Generation (RAG)
- C) Removing system prompts

<details><summary>Show Answer</summary>**B.** RAG supplies fresh, authoritative context at inference time without retraining.</details>

**Navigation:** [README](../README.md)
