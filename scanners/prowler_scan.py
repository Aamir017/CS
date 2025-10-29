import subprocess
import os
from datetime import datetime

def run_prowler_scan():
    print("[+] Running Prowler scan...")
    os.makedirs("reports", exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    report_name = f"prowler-report-{timestamp}"
    report_path = os.path.join("reports", f"{report_name}.json")

    command = (
        f"prowler aws "
        f"--output-formats json-asff "
        f"--output-filename {report_name} "
        f"--output-directory reports "
        f"--no-banner"
    )

    result = subprocess.run(command, shell=True)
    if result.returncode != 0:
        print(f"[!] Warning: Prowler exited with code {result.returncode}")

    if os.path.exists(report_path):
        print(f"[+] Prowler report generated: {report_path}")
        return report_path
    else:
        print("[!] Prowler report not found. Check if the scan completed successfully.")
        return None
