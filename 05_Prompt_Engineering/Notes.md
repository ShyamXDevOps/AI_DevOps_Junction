# Notes – Prompt Engineering Patterns

## 1. Anatomy of a Production DevOps Prompt
1. **System / Role:** Define persona, boundaries, and refusal rules.
2. **Task:** Single explicit objective.
3. **Delimited Context:** Wrap untrusted logs/diffs inside clear delimiters (`<logs>...</logs>`).
4. **Constraints:** *"Base conclusions only on the supplied logs. Distinguish facts from hypotheses. Never output unverified production mutations."*
5. **Output Format:** Exact Markdown headings or JSON schema.

## 2. Core Prompting Techniques
- **Zero-shot:** Direct instruction without examples (fast, great for simple tasks).
- **Few-shot:** Include 2–3 `(input -> expected output)` examples to lock format and tone.
- **Structured Output:** Request strict JSON matching a schema, then validate in Python.
- **Grounding / Abstention:** Explicitly instruct the model to say `"Insufficient evidence in logs"` instead of guessing.

## 3. Prompt Safety Tip
Never concatenate untrusted user input (PR titles, pod log messages, issue comments) directly into instructions. Keep instructions in the **system role** and untrusted data strictly inside **delimited user blocks**.

**Navigation:** [README](README.md) | [Architecture](Architecture.md)
