import subprocess
import os
import datetime

def run_scoutsuite_scan():
    timestamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    output_dir = f"reports/scout_{timestamp}"
    os.makedirs(output_dir, exist_ok=True)

    print(f"[+] Running ScoutSuite scan, saving results to: {output_dir}")

    command = f"scout aws --report-dir {output_dir}"
    try:
        subprocess.run(command, shell=True, check=True)
        report_path = os.path.join(output_dir, "scoutsuite-report.html")
        if os.path.exists(report_path):
            print(f"[+] ScoutSuite scan completed successfully. Report saved at: {report_path}")
            return report_path
        else:
            print("[!] ScoutSuite finished, but no HTML report was found.")
            print("    Try checking the folder manually for JSON or HTML output.")
            return None
    except subprocess.CalledProcessError as e:
        print(f"[!] ScoutSuite scan failed: {e}")
        return None
