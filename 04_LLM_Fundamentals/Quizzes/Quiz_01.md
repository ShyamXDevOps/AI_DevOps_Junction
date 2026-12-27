# Quiz 01 – LLM Fundamentals

**1. Roughly how many tokens are in 4,000 characters of English text?**
- A) ~100 tokens
- B) ~1,000 tokens
- C) ~40,000 tokens
- D) ~4 tokens

<details><summary>Show Answer</summary>**B.** `1 token ≈ 4 characters` for typical English prose; code/JSON/UUIDs often consume more tokens.</details>

**2. Which `temperature` is best for deterministic JSON extraction or CI/CD log analysis?**
- A) `0.0` to `0.2`
- B) `1.5`
- C) `2.0`

<details><summary>Show Answer</summary>**A.** Low temperature favors the highest-probability tokens for more consistent technical outputs.</details>

**3. Why do very long CI/CD logs hurt both accuracy and cost?**
- A) More tokens increase cost, latency, and "lost in the middle" distraction inside the context window.
- B) Tokens make files delete themselves.
- C) Context windows are always infinite.

<details><summary>Show Answer</summary>**A.** Pre-filter logs (deduplicate, keep error windows) before sending them to an LLM.</details>

**Navigation:** [README](../README.md)
