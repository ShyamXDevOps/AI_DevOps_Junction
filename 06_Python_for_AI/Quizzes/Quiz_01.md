# Quiz 01 – Python for AI

**1. Why should you validate LLM JSON output with a schema (e.g., Pydantic or dataclass checks)?**
- A) LLMs can omit keys, return wrong types, or wrap JSON in markdown fences.
- B) Python cannot read dictionaries without Pydantic.
- C) Schema validation makes models train faster.

<details><summary>Show Answer</summary>**A.** Treat LLM outputs as untrusted inputs and validate structure before passing downstream.</details>

**2. Where should API keys be stored for a Python AI app?**
- A) Hardcoded in `config.py`.
- B) Environment variables / secret manager (never committed to Git).
- C) Inside `README.md`.

<details><summary>Show Answer</summary>**B.** Keep secrets out of source control and load them via environment variables or a secret vault.</details>

**Navigation:** [README](../README.md)
