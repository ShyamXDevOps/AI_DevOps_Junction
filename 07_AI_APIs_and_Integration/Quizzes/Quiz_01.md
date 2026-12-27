# Quiz 01 – AI APIs

**1. Which HTTP status codes should you retry with exponential backoff?**
- A) `401 Unauthorized` and `400 Bad Request`
- B) `429 Too Many Requests` and transient `5xx` errors
- C) All HTTP codes forever

<details><summary>Show Answer</summary>**B.** `400`/`401`/`403` indicate client/auth errors that retrying won't fix; `429` and `5xx` are often transient.</details>

**2. Why add jitter to retry delays?**
- A) Prevents many clients from slamming the API at the exact same instant ("thundering herd").
- B) Encrypts the prompt.
- C) Lowers model temperature.

<details><summary>Show Answer</summary>**A.** Random jitter spreads retries smoothly across time.</details>

**Navigation:** [README](../README.md)
