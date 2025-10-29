import os
import subprocess
from datetime import datetime

def run_checkov_scan():
    os.makedirs("reports/checkov", exist_ok=True)
    timestamp = datetime.now().strftime('%Y%m%d-%H%M%S')
    output_path = f"reports/checkov/report-{timestamp}.json"
    command = f"checkov -d . -o json --output-file-path {output_path}"
    subprocess.run(command, shell=True, check=False)
    print(f"[+] Checkov scan completed. Report saved to {output_path}")
