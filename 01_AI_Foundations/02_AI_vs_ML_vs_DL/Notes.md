# Notes – AI vs Machine Learning vs Deep Learning

## 1. The Nested Relationship

Think of concentric circles:
- **AI (outer):** Any technique making software exhibit intelligent behavior (rules, search, optimization, ML, DL, LLMs).
- **ML (middle):** Systems that learn statistical patterns from data without explicitly programming every rule.
- **DL (inner):** ML using **deep (multi-layer) neural networks** that automatically extract complex features from unstructured data (text, images, audio, logs).

## 2. Side-by-Side Comparison

| Dimension | Rule-Based | Classical ML | Deep Learning / LLMs |
|---|---|---|---|
| Logic source | Human `if/else` rules | Learned from structured features | Learned by multi-layer neural nets |
| Data needed | None | Hundreds to thousands of rows | Thousands to billions of examples |
| Compute cost | Tiny (CPU) | Low (CPU) | High (GPU/TPU for training; CPU/GPU for inference) |
| Interpretability | Very high | High to medium | Low (black-box weights) |
| DevOps example | Alert if `CPU > 90%` | Predict build timeout from repo metrics | Summarize unstructured incident logs |

## 3. Three Core Machine Learning Paradigms

1. **Supervised Learning (labeled data):** Learn `features -> label`.
   - *Classification:* Predict `PASS` vs `FAIL` for a CI build.
   - *Regression:* Predict deployment duration in seconds.
2. **Unsupervised Learning (unlabeled data):** Discover structure or outliers.
   - *Anomaly detection:* Flag unusual latency spikes or memory growth.
   - *Clustering:* Group thousands of similar log errors into root-cause buckets.
3. **Reinforcement Learning (rewards/penalties):** Learn a policy via feedback.
   - *Example:* Auto-scaling or RLHF (tuning LLMs to follow helpful, safe instructions).

## 4. Golden Engineering Rule for DevOps

Always climb the **complexity ladder** only when needed:

1. **Deterministic rule** (exit code, static threshold, regex) → cheapest & most reliable.
2. **Statistical / Classical ML** (rolling baseline, z-score, isolation forest, random forest) → great for metrics & tabular data.
3. **Deep Learning / LLM** → best for messy unstructured text, code, logs, and reasoning across sources.

---

**Navigation:** [Module 02 README](README.md) | [Architecture](Architecture.md) | [Exercise](Practical_Exercises/01_Rule_vs_ML_Anomaly_Detector/README.md)
