import json
from collections import Counter
from dataclasses import asdict, dataclass
from pathlib import Path

LOG_PATH = Path(__file__).parent / "sample.log"


@dataclass
class ParsedSummary:
    total_lines: int
    counts: dict[str, int]
    unique_warnings: list[str]
    unique_errors: list[str]
    pipeline_status: str


def parse_file(path: Path) -> ParsedSummary:
    counts = Counter()
    warnings, errors = [], []
    seen_w, seen_e = set(), set()
    total = 0

    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        total += 1
        parts = line.split(" | ", 2)
        if len(parts) != 3:
            counts["INVALID"] += 1
            continue
        _, level, message = parts
        level = level.upper()
        counts[level] += 1
        if level == "WARNING" and message not in seen_w:
            seen_w.add(message)
            warnings.append(message)
        elif level == "ERROR" and message not in seen_e:
            seen_e.add(message)
            errors.append(message)

    status = "FAILED" if errors else ("WARNING" if warnings else "SUCCESS")
    return ParsedSummary(total, dict(counts), warnings, errors, status)


def main():
    summary = parse_file(LOG_PATH)
    print(json.dumps(asdict(summary), indent=2))


if __name__ == "__main__":
    main()
