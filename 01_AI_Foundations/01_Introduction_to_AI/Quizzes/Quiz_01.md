# Quiz 01 – Introduction to Artificial Intelligence

Test your understanding of Module 01 before moving to Module 02. Try answering each question first, then expand the answer key.

---

**1. Which statement best describes the relationship between AI, ML, and Deep Learning?**
- A) ML is the broadest field, containing AI and Deep Learning.
- B) AI contains ML, and ML contains Deep Learning.
- C) Deep Learning and AI are completely separate fields.
- D) Traditional rule-based programs are a subset of Deep Learning.

<details><summary>Show Answer</summary>

**B.** Artificial Intelligence (AI) is the broad goal of building intelligent systems. Machine Learning (ML) is a subset of AI that learns patterns from data, and Deep Learning (DL) is a subset of ML using multi-layer neural networks.
</details>

**2. What is the key difference between traditional software and an AI/ML system?**
- A) Traditional software runs only on Linux; AI runs only in the cloud.
- B) Traditional software uses explicit human-written rules; ML learns rules/patterns from data.
- C) AI never uses CPU or memory.
- D) Traditional software cannot process text files.

<details><summary>Show Answer</summary>

**B.** In traditional programming, engineers write `Input + Rules -> Output`. In Machine Learning, engineers provide `Input + Examples/Data -> Learned Model`.
</details>

**3. Calling a hosted LLM API (or local Ollama model) to analyze a pipeline failure log is an example of:**
- A) Pretraining
- B) Backpropagation
- C) Inference
- D) Data labeling

<details><summary>Show Answer</summary>

**C.** Inference is using an already-trained model to generate an output from new input. Training updates model weights; inference only uses them.
</details>

**4. Today's production AI tools (spam filters, LLMs, anomaly detectors) fall under which category?**
- A) Artificial Narrow Intelligence (ANI)
- B) Artificial General Intelligence (AGI)
- C) Artificial Super Intelligence (ASI)
- D) Quantum Super Intelligence

<details><summary>Show Answer</summary>

**A.** ANI excels at specific or bounded tasks. AGI (broad human-level reasoning across all domains) and ASI remain theoretical/research goals.
</details>

**5. In Exercise 02 (`ai_monitor.py`), why do we still keep deterministic `INFO`/`WARNING`/`ERROR` counting alongside the LLM?**
- A) LLMs cannot read plain text.
- B) Deterministic rules guarantee accurate pass/fail status even if the LLM hallucinates.
- C) Counting uses GPU memory.
- D) Ollama requires counts before accepting HTTP requests.

<details><summary>Show Answer</summary>

**B.** Combining deterministic checks with probabilistic LLM prose gives you reliable alerting plus helpful troubleshooting context.
</details>

**6. What is an AI "hallucination"?**
- A) High GPU temperature during inference.
- B) A confident-sounding output that is factually false, unsupported, or invented.
- C) A Python `SyntaxError`.
- D) A slow HTTP timeout.

<details><summary>Show Answer</summary>

**B.** LLMs predict plausible tokens rather than verifying truth against live systems. In Exercise 02, `qwen2.5:1.5b` speculated about "incorrect credentials" even though the log only showed a connection timeout.
</details>

**7. Which security risk occurs when raw CI/CD logs are sent directly to an external LLM API?**
- A) Secret/credential leakage (API keys, tokens, DB strings, internal IPs)
- B) Faster container builds
- C) Smaller Docker image sizes
- D) Automatic RBAC enforcement

<details><summary>Show Answer</summary>

**A.** Logs frequently contain sensitive values. Always sanitize/redact secrets before sending logs to any external (or even shared internal) AI service.
</details>

**8. What is the safest way to handle AI-generated Terraform or `kubectl` commands in production?**
- A) Auto-apply immediately to save time.
- B) Treat them as drafts requiring human review, dry-run/plan validation, and approval gates.
- C) Disable RBAC so the AI can fix anything.
- D) Skip code review if the model temperature is low.

<details><summary>Show Answer</summary>

**B.** Human-in-the-loop review and plan/dry-run validation protect production reliability and security compliance.
</details>

**9. In Exercise 02, what is the primary privacy advantage of using Ollama locally?**
- A) Zero CPU usage.
- B) Logs stay on the local machine instead of leaving to a third-party cloud API.
- C) Local models never make mistakes.
- D) It automatically encrypts Git repositories.

<details><summary>Show Answer</summary>

**B.** Local inference keeps sensitive build/ops data inside your own boundary, though you should still practice secret hygiene.
</details>

**10. Which AI lifecycle stage checks accuracy, precision, recall, or output quality BEFORE deployment?**
- A) Data collection
- B) Model evaluation
- C) Container pushing
- D) Log rotation

<details><summary>Show Answer</summary>

**B.** Model evaluation tests whether performance is acceptable before exposing a model to real users or pipelines.
</details>

---

**Navigation:** [Module 01 README](../README.md) | [Notes](../Notes.md) | [Interview Questions](../Interview_Questions.md) | [Next: Module 02](../../02_AI_vs_ML_vs_DL/README.md)
