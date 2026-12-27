# Quiz 01 – RAG Architecture

**1. Why include chunk overlap when splitting long documents?**
- A) Prevents sentences/procedures split across chunk boundaries from losing context.
- B) Doubles storage cost on purpose with no benefit.
- C) Replaces encryption.

<details><summary>Show Answer</summary>**A.** Overlap keeps boundary ideas intact inside at least one chunk.</details>

**2. Where must access control (ACL) checks happen in an enterprise RAG app?**
- A) Only ask the LLM *"please hide secret docs"*.
- B) Inside the retriever/vector DB query filter **before** chunks enter the prompt.
- C) After showing the answer to the user.

<details><summary>Show Answer</summary>**B.** Never rely on prompting alone for authorization; enforce ACLs in retrieval.</details>

**Navigation:** [README](../README.md)
