import json
from scanners.prowler_scan import run_prowler_scan
from scanners.scout_scan import run_scoutsuite_scan
from scanners.cloudsplaining_scan import run_cloudsplaining_scan
from scanners.checkov_scan import run_checkov_scan
from utils.parser import parse_prowler_report
from utils.email_alert import send_email_alert

BANNER = r"""
/$$$$$$$  /$$$$$$$
 /$$_____/ /$$_____/
| $$      |  $$$$$$ 
| $$       \____  $$
|  $$$$$$$ /$$$$$$$/
 \_______/|_______/
"""

MENU = """
Choose a Scan Tool
───────────────────────────────────────────
1  Prowler        AWS Compliance & Security Best Practices
2  ScoutSuite     Visual AWS Security Dashboard
3  Cloudsplaining IAM Risk Analysis
4  Checkov        IaC Security Scanner
5  Run All        Execute every available scan
───────────────────────────────────────────
"""

def main():
    print(BANNER)
    print(MENU)

    choice = input("Enter your choice [1-5]: ").strip()

    with open("config.json") as f:
        config = json.load(f)

    print("\n[+] Starting AWS Cloud Security Audit...\n")

    if choice == "1":
        print("[+] Running Prowler scan...")
        report = run_prowler_scan()
        findings = parse_prowler_report(report, config["severity_threshold"])
        if findings:
            send_email_alert(
                config["email_settings"]["sender"],
                config["email_settings"]["password"],
                config["email_settings"]["receiver"],
                findings
            )

    elif choice == "2":
        print("[+] Running ScoutSuite scan...")
        run_scoutsuite_scan()

    elif choice == "3":
        print("[+] Running Cloudsplaining scan...")
        run_cloudsplaining_scan()

    elif choice == "4":
        print("[+] Running Checkov scan...")
        run_checkov_scan()

    elif choice == "5":
        print("[+] Running all scans sequentially...\n")
        run_prowler_scan()
        run_scoutsuite_scan()
        run_cloudsplaining_scan()
        run_checkov_scan()

    else:
        print("[-] Invalid choice. Please select a valid option.")
        return

    print("\n[+] Audit completed successfully.")

if __name__ == "__main__":
    main()
