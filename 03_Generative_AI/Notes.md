# Notes – Generative AI in Depth

## 1. How Foundation Models Are Built
1. **Pretraining:** Self-supervised next-token prediction over massive text and code corpora → produces a **base model**.
2. **Instruction Tuning (SFT):** Fine-tuning on curated `(instruction, good response)` pairs so the model follows directions.
3. **Alignment (RLHF / DPO):** Steering outputs toward helpfulness, honesty, and safety using human/preference feedback.

## 2. Core Limitations Engineers Must Plan For
- **Knowledge cutoff:** Trained on historical data; doesn't automatically know today's Kubernetes CVE or your internal runbook (solved with **RAG** & **tools**).
- **Non-determinism:** Slight wording/sampling changes alter outputs.
- **Hallucinations:** Plausible fabrications of flags, API fields, or package versions.
- **Context limits:** Fixed maximum input+output tokens per call.

## 3. Enterprise Pattern: Grounding Over Guessing
```text
Raw LLM        -> answers from memory (risky)
LLM + RAG      -> answers from retrieved runbooks/docs (grounded)
LLM + Tools    -> inspects live systems read-only before answering
```

**Navigation:** [README](README.md) | [Architecture](Architecture.md)
