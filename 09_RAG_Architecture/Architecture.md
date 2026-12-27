# Architecture – Production RAG Pipeline

```mermaid
flowchart TD
    subgraph Ingest["Ingestion Pipeline"]
        D["Runbooks / Docs"] --> C["Structure-Aware Chunker"] --> E["Embedder"] --> V["Vector + Keyword Index"]
    end
    subgraph Query["Query Pipeline"]
        U["Engineer Question"] --> ACL["Auth / Metadata Filter"]
        ACL --> Ret["Hybrid Retriever (Top-K)"]
        V --> Ret
        Ret --> RR["Optional Reranker"]
        RR --> P["Grounded Prompt + Citations"]
        P --> LLM["LLM (Ollama / API)"]
        LLM --> Ans["Answer + Source Citations"]
    end
```

**Navigation:** [README](README.md)
