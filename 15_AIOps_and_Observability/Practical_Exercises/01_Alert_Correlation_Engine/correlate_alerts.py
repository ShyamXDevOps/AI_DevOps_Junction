import json
from collections import defaultdict
from pathlib import Path

ALERTS_FILE = Path(__file__).parent / "alerts.json"


def main():
    alerts = json.loads(ALERTS_FILE.read_text(encoding="utf-8"))
    groups = defaultdict(list)
    for a in alerts:
        # 5-minute rough bucket using YYYY-MM-DDTHH:MM prefix grouped by service
        bucket = a["ts"][:15]  # 10-minute window
        groups[(a["service"], bucket)].append(a)

    print(f"Raw alerts: {len(alerts)} -> Consolidated incidents: {len(groups)}\n")
    for idx, ((svc, bucket), items) in enumerate(groups.items(), start=1):
        severities = {i["severity"] for i in items}
        top_sev = "CRITICAL" if "critical" in severities else "WARNING"
        unique_names = sorted({i["alert"] for i in items})
        print(f"Incident #{idx} [{top_sev}] service={svc} window={bucket}x")
        print(f"  Count={len(items)} | Signals={unique_names}")
    noise_pct = (1 - len(groups) / len(alerts)) * 100
    print(f"\nAlert noise reduction: {noise_pct:.1f}%")


if __name__ == "__main__":
    main()
