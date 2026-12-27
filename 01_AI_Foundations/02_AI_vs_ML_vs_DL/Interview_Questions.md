# Interview Questions – Module 02: AI vs ML vs Deep Learning

### 1. When would you say NO to using an LLM on a DevOps problem?
When deterministic rules or lightweight statistical ML solve it cheaper, faster, and with higher precision — e.g., checking exit codes, parsing strict JSON fields, threshold alerting, or numeric time-series forecasting.

### 2. Explain overfitting vs underfitting with a DevOps example.
- **Overfitting:** An anomaly detector tuned too tightly to last week's exact traffic pattern fires false alerts whenever normal traffic shifts slightly.
- **Underfitting:** A single static threshold (`CPU > 95%`) misses gradual memory leaks or subtle 3× latency spikes during low-traffic hours.

### 3. What is the difference between classification, regression, and clustering?
- **Classification:** Discrete label (`failed` / `passed`).
- **Regression:** Continuous value (`build_seconds = 142.5`).
- **Clustering:** Grouping unlabeled items by similarity (grouping identical stack traces).

**Navigation:** [Module 02 README](README.md) | [Quiz 01](Quizzes/Quiz_01.md)
