# Interview Questions – ML & DL Fundamentals

### 1. For an outage detector, why is 99% accuracy sometimes misleading?
If outages happen only 0.5% of the time, a dummy model that **always predicts "healthy"** gets 99.5% accuracy while catching **zero** outages (`recall = 0`). Use **Precision, Recall, and F1** for imbalanced ops data.

### 2. What is data leakage?
When information from the future or the test set accidentally sneaks into training (e.g., scaling with global mean/std before splitting), inflating offline metrics while failing in production.

**Navigation:** [README](README.md)
