# Interview Questions – AI Evaluation

### 1. How would you prevent regressions when upgrading from Model A to Model B?
Run your versioned golden eval dataset against both models in parallel, compare accuracy/faithfulness, safety refusals, latency, and cost, manually inspect disagreements, and only promote behind a canary/shadow rollout if gates pass.

**Navigation:** [README](README.md)
