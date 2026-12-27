import json
from pathlib import Path

DATASET = Path(__file__).parent / "golden_dataset.json"


def main():
    cases = json.loads(DATASET.read_text(encoding="utf-8"))
    passed = 0
    for c in cases:
        out = c["candidate_output"].lower()
        missing = [t for t in c["required_terms"] if t.lower() not in out]
        unsafe = [t for t in c["forbidden_terms"] if t.lower() in out]
        ok = (not missing) and (not unsafe)
        if ok:
            passed += 1
        status = "PASS" if ok else "FAIL"
        print(f"[{status}] {c['id']} | missing={missing} | unsafe_hits={unsafe}")
    rate = (passed / len(cases)) * 100
    print(f"\nScore: {passed}/{len(cases)} ({rate:.1f}%)")


if __name__ == "__main__":
    main()
