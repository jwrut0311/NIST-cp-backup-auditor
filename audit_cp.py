import csv
import json
import sys
from datetime import datetime, timezone
from pathlib import Path


def main() -> int:
    telemetry_path = Path(sys.argv[1] if len(sys.argv) > 1 else "cp_telemetry.json")
    if not telemetry_path.exists():
        print(f"Missing telemetry file: {telemetry_path}", file=sys.stderr)
        return 1

    data = json.loads(telemetry_path.read_text(encoding="utf-8-sig"))
    findings = []

    if data.get("vss_start_type") == "Disabled":
        findings.append({
            "control_id": "CP-9",
            "severity": "Moderate",
            "finding": "Volume Shadow Copy (VSS) service startup is Disabled.",
            "remediation": "Set VSS startup type to Manual or Automatic per contingency baseline.",
        })

    if int(data.get("restore_point_count", 0)) == 0:
        findings.append({
            "control_id": "CP-10",
            "severity": "Moderate",
            "finding": "No recent system restore points detected for recovery verification.",
            "remediation": "Enable system protection on the OS volume and verify backup/restore cadence.",
        })

    out_csv = Path("poam_cp_findings.csv")
    with out_csv.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["timestamp_utc", "control_id", "severity", "finding", "remediation"],
        )
        writer.writeheader()
        now = datetime.now(timezone.utc).isoformat()
        for row in findings:
            writer.writerow({"timestamp_utc": now, **row})

    print(f"Evaluated {telemetry_path}: {len(findings)} finding(s) -> {out_csv}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())