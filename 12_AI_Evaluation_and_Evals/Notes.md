# Notes – AI Evaluation (Evals)

## 1. Why Traditional Unit Tests Aren't Enough
AI outputs vary in phrasing, so exact string equality breaks. **Evals** score properties that matter:
- **Deterministic checks:** Valid JSON? Required keys? Zero forbidden commands (`rm -rf`, `kubectl delete ns`)? Expected keywords present?
- **RAG metrics (Ragas / DeepEval):**
  - *Context Precision / Recall:* Did the retriever find the right chunks?
  - *Faithfulness (Groundedness):* Is every claim supported by retrieved context?
  - *Answer Relevance:* Did it actually answer the question?
- **LLM-as-a-Judge:** Use a stronger rubric-guided model to grade open-ended answers — calibrate against human labels!

## 2. Eval Workflow in CI/CD
1. Collect 20–100 real examples into a versioned **golden dataset**.
2. Run evals on every prompt/model/retriever change.
3. Track pass rate, latency, and token cost side by side.
4. Block regressions below threshold (e.g., safety pass rate `< 100%`).

**Navigation:** [README](README.md) | [Architecture](Architecture.md)
