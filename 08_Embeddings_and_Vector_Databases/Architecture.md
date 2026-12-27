# Architecture – Vector Indexing & Query Flow

```mermaid
flowchart LR
    Doc["Docs / Runbooks"] --> Chunk["Chunking"] --> Emb["Embedding Model"] --> DB["Vector DB (Vectors + Metadata)"]
    Q["User Query"] --> Emb2["Same Embedding Model"] --> Search["Similarity + Metadata Filter"]
    DB --> Search --> TopK["Top-K Relevant Chunks"]
```

**Navigation:** [README](README.md)
