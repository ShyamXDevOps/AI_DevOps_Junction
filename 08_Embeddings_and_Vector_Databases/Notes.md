# Notes – Embeddings & Vector Search

## 1. What Is an Embedding?
An embedding maps text (a sentence, runbook chunk, or error message) to a fixed-length vector of numbers — e.g. `[0.02, -0.14, ..., 0.31]` — where **semantically similar texts land close together** in vector space.

- Keyword search matches exact words (`"OOMKilled"` ≠ `"out of memory"`).
- Semantic vector search understands they describe the same concept!

## 2. Cosine Similarity
$$\cos(\theta) = \frac{A \cdot B}{\|A\| \|B\|}$$
- `1.0` = identical direction (very similar)
- `0.0` = orthogonal (unrelated)
- Fast nearest-neighbor indexes (**HNSW**, **IVF**) scale vector search to millions of chunks.

## 3. Practical Vector Database Options
| Tool | Best For |
|---|---|
| **pgvector (PostgreSQL)** | Teams already running Postgres (simple ops!) |
| **Chroma** | Local prototypes & learning labs |
| **Qdrant / Weaviate / Milvus** | Dedicated production vector search with metadata filters |
| **OpenSearch / Elasticsearch** | Hybrid BM25 keyword + vector search for log/doc platforms |

**Ops tip:** If you re-embed with a **different** embedding model, you **must re-index** the entire collection — vectors from different models aren't comparable!

**Navigation:** [README](README.md) | [Architecture](Architecture.md)
