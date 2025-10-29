
# 🛡️ CS – Cloud Security Audit Framework

CS (Cloud Security) is an open-source cloud security auditing framework designed to automate AWS environment assessments.
It provides a unified interface to run Prowler, ScoutSuite, Cloudsplaining, and Checkov — helping professionals identify misconfigurations, privilege escalation paths, and compliance gaps efficiently.

Developed for both security researchers and DevSecOps engineers, CS streamlines cloud auditing into a single command-line tool.


## ⚙️ Features

-  Prowler Integration — Run CIS compliance and AWS security checks

-  ScoutSuite Dashboard — Generate visual, browser-based AWS security reports

-  Cloudsplaining Analysis — Audit IAM privileges and detect over-permissive roles

-  Checkov Scans — Identify misconfigurations in Terraform, CloudFormation, and other IaC files

-  Run-All Mode — Execute all scanners sequentially

-  Interactive CLI — Simplified command interface with built-in help

-  Report Management — Auto-saves JSON/HTML reports for future reference
## Installation

CS requires Python 3.8+ and pip.
The installation automatically sets up dependencies and creates the cs command for system-wide use.

### Quick Setup
```
git clone https://github.com/Aamir017/cloud-security-audit.git
cd cloud-security-audit
pip install .

```
### Verify Installation
```
cs
```

You’ll be greeted with the CS banner and interactive console:

```
/$$$$$$$  /$$$$$$$
 /$$_____/ /$$_____/
| $$      |  $$$$$$
| $$       \____  $$
|  $$$$$$$ /$$$$$$$/
 \_______/|_______/
CS - Cloud Security
Type 'help' for commands.

```


## Basic Usage

Once inside the interactive console, use the following commands:

* prowler — Run Prowler (AWS compliance & security checks)

* scout — Run ScoutSuite (visual AWS security dashboard)

* iam — Run Cloudsplaining (IAM privilege analysis)

* checkov — Run Checkov (Infrastructure-as-Code misconfiguration scanner)

* runall — Run all scans sequentially (prowler → scout → iam → checkov)

* exit, quit, or q — Exit the CS console


## Adding AWS Keys

To perform scans like Cloudsplaining or ScoutSuite, you must have valid AWS credentials configured in your environment.

You can set them using:
```
aws configure
```

CS will automatically pick them up from your default AWS CLI profile



## Extending CS

CS is built to be modular.
You can easily extend functionality by adding a new Python module inside the scanners/ directory.

Each scanner file must implement a run_<toolname>_scan() function and handle its own command execution & reporting.

Example module skeleton:
```
def run_newscanner_scan():
    print("[*] Running NewScanner...")
    subprocess.run(["newscanner", "--option"], check=True)
    print("[+] NewScanner finished.")
```



## Troubleshooting

Error: ModuleNotFoundError: No module named 'scanners'
👉 Ensure you installed CS via pip install . and not by running scripts directly.

Error: checkov: not found or cloudsplaining: not found
👉 Install missing tools manually:
```
pip install prowler checkov cloudsplaining scoutsuite
```