# Notes – RAG Architecture

## 1. Two Pipelines of Every RAG System
1. **Ingestion (Offline / Scheduled):** Load docs → clean → chunk (with overlap!) → embed → upsert into vector store with source metadata.
2. **Query (Online):** Embed question → retrieve top-K chunks (hybrid/rerank) → construct grounded prompt with citations → generate answer → cite sources.

## 2. Chunking Best Practices
- Typical starting point: **300–600 tokens** per chunk with **10–15% overlap** (so answers split across boundaries stay intact).
- Prefer **structure-aware chunking** (split by Markdown headings `##`, YAML blocks, or runbook sections) instead of blindly cutting mid-sentence.

## 3. Common RAG Failure Modes
- **Bad retrieval:** Relevant doc never made top-K → fix chunking, hybrid search, or reranking.
- **Lost context:** Chunk lacks parent heading/service name → prepend metadata header.
- **Ignored context:** Model answers from memory despite retrieved chunks → tighten prompt + evaluate **faithfulness**.
- **Permission leak:** Retrieving docs the user isn't authorized to view → enforce ACL filters **before** passing chunks to the LLM!

**Navigation:** [README](README.md) | [Architecture](Architecture.md)
