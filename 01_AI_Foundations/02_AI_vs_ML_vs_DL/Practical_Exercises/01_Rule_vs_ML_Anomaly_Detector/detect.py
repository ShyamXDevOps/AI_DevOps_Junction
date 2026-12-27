import csv
import math
from pathlib import Path

DATA_FILE = Path(__file__).parent / "metrics.csv"
STATIC_DURATION_LIMIT = 240.0
Z_SCORE_THRESHOLD = 2.5


def load_metrics():
    with DATA_FILE.open("r", encoding="utf-8") as f:
        return [
            {
                "build_id": int(r["build_id"]),
                "duration_sec": float(r["duration_sec"]),
                "error_rate_pct": float(r["error_rate_pct"]),
            }
            for r in csv.DictReader(f)
        ]


def mean_and_std(values: list[float]) -> tuple[float, float]:
    mean = sum(values) / len(values)
    variance = sum((v - mean) ** 2 for v in values) / len(values)
    return mean, math.sqrt(variance)


def main():
    rows = load_metrics()
    # Use first 8 healthy builds to learn the baseline (training phase)
    baseline = rows[:8]
    mean_dur, std_dur = mean_and_std([r["duration_sec"] for r in baseline])
    print(f"Learned baseline (builds 1-8): mean={mean_dur:.1f}s, std={std_dur:.2f}s")
    print(f"Static rule: duration > {STATIC_DURATION_LIMIT}s | Z-score rule: z > {Z_SCORE_THRESHOLD}\n")
    print(f"{'Build':>5} | {'Duration':>8} | {'Static Rule':<11} | {'Z-Score':>7} | {'Baseline Model'}")
    print("-" * 64)

    for r in rows:
        static_flag = "ANOMALY" if r["duration_sec"] > STATIC_DURATION_LIMIT else "ok"
        z = (r["duration_sec"] - mean_dur) / std_dur if std_dur else 0.0
        model_flag = "ANOMALY" if z > Z_SCORE_THRESHOLD else "ok"
        print(f"{r['build_id']:>5} | {r['duration_sec']:>7.1f}s | {static_flag:<11} | {z:>7.2f} | {model_flag}")

    print("\nNotice: Build 9 (185s) stayed under the 240s static rule, yet was caught by the learned baseline!")


if __name__ == "__main__":
    main()
