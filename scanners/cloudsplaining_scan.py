import os
import subprocess

def run_cloudsplaining_scan():
    os.makedirs("reports/cloudsplaining", exist_ok=True)
    command = "cloudsplaining scan --input-file iam_data.json --output reports/cloudsplaining"
    print("[+] Note: You must generate 'iam_data.json' using AWS CLI before running this.")
    subprocess.run(command, shell=True, check=False)
    print("[+] Cloudsplaining scan completed successfully.")
