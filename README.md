# NIST CP Backup Auditor

Local GRC/ISSO auditing utility mapping Windows backup and recovery checks to NIST SP 800-53 Rev. 5
**CP-9** and **CP-10**, exporting POA&M-ready CSV findings while ignoring raw telemetry via `.gitignore`.

## Usage
1. Run `.\collect_cp_telemetry.ps1` from an elevated PowerShell session.
2. Run `python .\audit_cp.py` to generate `poam_cp_findings.csv`.
3. Review sanitized RMF guidance in `docs/CP_Control_Mapping_Example.md`.
