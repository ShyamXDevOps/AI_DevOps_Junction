# Quiz 01 – AI Agents

**1. Why must every AI agent loop enforce a `max_steps` limit?**
- A) Prevents runaway infinite tool loops and exploding API/compute costs.
- B) Makes prompts shorter.
- C) Disables TLS.

<details><summary>Show Answer</summary>**A.** Agents can get stuck repeating failed tool calls; `max_steps` + budget caps keep them safe.</details>

**2. When should you pick a deterministic workflow instead of an autonomous agent?**
- A) Whenever the required steps are already known and predictable.
- B) Never — agents are always better.

<details><summary>Show Answer</summary>**A.** Deterministic workflows are simpler, cheaper, easier to test, and more reliable.</details>

**Navigation:** [README](../README.md)
