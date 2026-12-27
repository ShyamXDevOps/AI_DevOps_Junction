import math
import re
from collections import Counter
from pathlib import Path

RUNBOOK = Path(__file__).parent / "runbooks/kubernetes_troubleshooting.md"


def chunk_by_heading(text: str, source: str) -> list[dict]:
    chunks = []
    for block in re.split(r"(?=^##\s+)", text.strip(), flags=re.M):
        block = block.strip()
        if not block:
            continue
        title = block.splitlines()[0].lstrip("# ").strip()
        chunks.append({"source": f"{source}#{title}", "text": block})
    return chunks


def tokenize(s: str) -> list[str]:
    return re.findall(r"[a-z0-9]+", s.lower())


def retrieve(query: str, chunks: list[dict], top_k: int = 2) -> list[tuple[float, dict]]:
    q_toks = set(tokenize(query))
    scored = []
    for ch in chunks:
        c_counts = Counter(tokenize(ch["text"]))
        overlap = sum(c_counts[t] for t in q_toks)
        denom = math.sqrt(len(q_toks) * max(1, sum(c_counts.values())))
        scored.append((overlap / denom if denom else 0.0, ch))
    return sorted(scored, key=lambda x: x[0], reverse=True)[:top_k]


def build_grounded_prompt(query: str, results: list[tuple[float, dict]]) -> str:
    ctx = "\n\n".join(f"[Source: {ch['source']}]\n{ch['text']}" for _, ch in results)
    return (
        "Answer the engineer's question ONLY using the sources below. "
        "Cite the exact [Source: ...] label. If missing, say 'Not in runbooks'.\n\n"
        f"{ctx}\n\nQuestion: {query}"
    )


def main():
    chunks = chunk_by_heading(RUNBOOK.read_text(encoding="utf-8"), RUNBOOK.name)
    query = "My Kubernetes pod exited with code 137 OOMKilled. What should I check?"
    top = retrieve(query, chunks, top_k=2)
    print(f"Indexed {len(chunks)} chunks. Top retrieved:")
    for score, ch in top:
        print(f"  score={score:.3f} -> {ch['source']}")
    print("\n--- Grounded Prompt Ready for LLM ---\n")
    print(build_grounded_prompt(query, top))


if __name__ == "__main__":
    main()
