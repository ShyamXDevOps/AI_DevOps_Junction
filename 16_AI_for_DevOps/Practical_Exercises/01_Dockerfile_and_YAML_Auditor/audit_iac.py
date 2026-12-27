import re
from pathlib import Path

DOCKERFILE = Path(__file__).parent / "sample.Dockerfile"


def audit_dockerfile(text: str) -> list[tuple[str, str]]:
    findings = []
    if re.search(r"^FROM\s+\S+:latest\b", text, re.M | re.I):
        findings.append(("MEDIUM", "Uses mutable ':latest' base image tag — pin a specific version/digest."))
    if not re.search(r"^USER\s+(?!root\b)\S+", text, re.M | re.I):
        findings.append(("HIGH", "No non-root USER instruction found — container may run as root."))
    if re.search(r"^ENV\s+.*(API_KEY|SECRET|PASSWORD|TOKEN)\s*=", text, re.M | re.I):
        findings.append(("HIGH", "Potential secret hardcoded in ENV — inject at runtime via Secret manager."))
    if not re.search(r"^HEALTHCHECK\s+", text, re.M | re.I):
        findings.append(("LOW", "No HEALTHCHECK defined (optional if Kubernetes probes are configured)."))
    return findings


def main():
    content = DOCKERFILE.read_text(encoding="utf-8")
    findings = audit_dockerfile(content)
    print(f"Audited: {DOCKERFILE.name} -> {len(findings)} finding(s)\n")
    for sev, msg in findings:
        print(f"  [{sev:<6}] {msg}")
    print("\nAI Follow-up Prompt: 'Suggest a hardened multi-stage Dockerfile fixing the findings above.'")


if __name__ == "__main__":
    main()
