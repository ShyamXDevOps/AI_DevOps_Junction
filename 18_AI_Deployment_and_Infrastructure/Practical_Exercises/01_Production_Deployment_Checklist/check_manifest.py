import re
from pathlib import Path

MANIFEST = Path(__file__).parent / "deployment.yaml"


def main():
    text = MANIFEST.read_text(encoding="utf-8")
    checks = [
        ("Pinned image tag (not :latest)", not bool(re.search(r"image:\s*\S+:latest", text))),
        ("runAsNonRoot enabled", "runAsNonRoot: true" in text),
        ("Resource requests defined", "requests:" in text),
        ("Resource limits defined", "limits:" in text),
        ("readinessProbe configured", "readinessProbe:" in text),
        ("No plaintext API_KEY value", not bool(re.search(r"name:\s*API_KEY\s*\n\s*value:", text))),
    ]
    passed = 0
    for label, ok in checks:
        passed += int(ok)
        print(f"[{'PASS' if ok else 'FAIL'}] {label}")
    print(f"\nManifest readiness: {passed}/{len(checks)} checks passed.")


if __name__ == "__main__":
    main()
