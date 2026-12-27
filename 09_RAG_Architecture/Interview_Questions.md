# Interview Questions – RAG Architecture

### 1. A user complains your RAG chatbot gives wrong answers. How do you debug it?
Split diagnosis into **Retrieval** vs **Generation**:
1. Inspect the exact top-K retrieved chunks. If the right answer isn't there → fix ingestion, chunking, metadata, or hybrid/reranking.
2. If the right answer *is* in the chunks but the answer is still wrong → fix prompt grounding, lower temperature, remove distracting noise chunks, or upgrade the model.

**Navigation:** [README](README.md)
