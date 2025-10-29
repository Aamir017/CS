import json
import os

def parse_prowler_report(report_path, severity_threshold):
    if not report_path or not os.path.exists(report_path):
        print(f"[-] Report not found: {report_path}")
        return []

    print(f"[+] Parsing Prowler report: {report_path}")
    findings = []

    try:
        with open(report_path, "r") as f:
            data = json.load(f)
    except Exception as e:
        print(f"[-] Failed to read JSON: {e}")
        return []

    for finding in data.get("Findings", []):
        severity = finding.get("Severity", {}).get("Label", "LOW")
        if severity.upper() in ["CRITICAL", "HIGH"]:
            findings.append({
                "title": finding.get("Title"),
                "severity": severity,
                "resource": finding.get("Resources", [{}])[0].get("Id", "Unknown")
            })

    print(f"[+] Parsed {len(findings)} critical/high findings.")
    return findings
