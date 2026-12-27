import math
import re
from collections import Counter

DOCS = [
    ("k8s_oom.md", "Pod terminates with exit code 137 OOMKilled. Increase memory limits or inspect heap leak."),
    ("docker_registry.md", "Docker pull failed with connection timeout. Check registry health, DNS, proxy, and firewall."),
    ("tls_cert.md", "HTTPS x509 certificate expired on ingress controller. Renew TLS cert via cert-manager."),
    ("ci_tests.md", "Pytest unit tests failed with AssertionError after dependency version upgrade."),
]


def tokenize(text: str) -> list[str]:
    return re.findall(r"[a-z0-9]+", text.lower())


def build_tfidf(docs):
    tokenized = [tokenize(text) for _, text in docs]
    n = len(tokenized)
    df = Counter()
    for toks in tokenized:
        for t in set(toks):
            df[t] += 1
    idf = {t: math.log((1 + n) / (1 + c)) + 1.0 for t, c in df.items()}

    def vec(toks: list[str]) -> dict[str, float]:
        tf = Counter(toks)
        return {t: (c / len(toks)) * idf.get(t, 0.0) for t, c in tf.items() if t in idf}

    return [vec(t) for t in tokenized], vec


def cosine(a: dict[str, float], b: dict[str, float]) -> float:
    if not a or not b:
        return 0.0
    dot = sum(v * b.get(k, 0.0) for k, v in a.items())
    na = math.sqrt(sum(v * v for v in a.values()))
    nb = math.sqrt(sum(v * v for v in b.values()))
    return dot / (na * nb) if na and nb else 0.0


def main():
    doc_vecs, to_vec = build_tfidf(DOCS)
    queries = [
        "container killed memory limit exceeded",
        "cannot download docker image network timeout",
        "expired ssl ingress error",
    ]
    for q in queries:
        qv = to_vec(tokenize(q))
        ranked = sorted(
            ((cosine(qv, dv), name, text) for (name, text), dv in zip(DOCS, doc_vecs)),
            reverse=True,
        )
        print(f"\nQuery: '{q}'")
        for score, name, text in ranked[:2]:
            print(f"  score={score:.3f} | {name:<19} | {text}")


if __name__ == "__main__":
    main()
