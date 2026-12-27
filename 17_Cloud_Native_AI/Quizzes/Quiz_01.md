# Quiz 01 – Cloud-Native AI

**1. Why avoid baking a 15 GB LLM weight file directly into a container image?**
- A) Makes builds, pushes, pulls, and rollouts painfully slow; mount via PVC/object storage cache instead.
- B) Docker refuses files above 1 MB.

<details><summary>Show Answer</summary>**A.** Decoupling code images from large model artifacts keeps CI/CD fast and caches reusable across pods.</details>

**Navigation:** [README](../README.md)
