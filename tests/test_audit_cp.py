import csv
import json
import subprocess
import sys
from pathlib import Path


def test_audit_cp_flags_disabled_vss_and_missing_restore_points(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    telemetry = tmp_path / "telemetry.json"
    telemetry.write_text(
        json.dumps({"vss_start_type": "Disabled", "restore_point_count": 0}),
        encoding="utf-8",
    )

    script = Path(__file__).resolve().parents[1] / "audit_cp.py"
    result = subprocess.run(
        [sys.executable, str(script), str(telemetry)],
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode == 0
    rows = list(csv.DictReader((tmp_path / "poam_cp_findings.csv").open(encoding="utf-8")))
    assert [row["control_id"] for row in rows] == ["CP-9", "CP-10"]