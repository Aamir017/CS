#!/usr/bin/env python3
"""
cs_cli.py - Interactive CLI for CS (Cloud Security)

Commands:
  prowler     Run Prowler (AWS compliance)
  scout       Run ScoutSuite (visual dashboard)
  iam         Run IAM analysis (cloudsplaining)
  checkov     Run Checkov (IaC scanner)
  runall      Run all scans sequentially
  help <cmd>  Show detailed help for a command
  exit / quit / q / Ctrl-D  Exit the console
"""

import os
import sys
import cmd

# --- Ensure project root (where scanners/ utils/ exist) is in PYTHONPATH ---
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

# --- Imports after fixing path ---
from scanners.prowler_scan import run_prowler_scan
from scanners.scout_scan import run_scoutsuite_scan
from scanners.cloudsplaining_scan import run_cloudsplaining_scan
from scanners.checkov_scan import run_checkov_scan

BANNER = r"""
/$$$$$$$  /$$$$$$$
 /$$_____/ /$$_____/
| $$      |  $$$$$$ 
| $$       \____  $$
|  $$$$$$$ /$$$$$$$/
 \_______/|_______/
CS - Cloud Security
Type 'help' for commands.
"""

class CSConsole(cmd.Cmd):
    intro = BANNER
    prompt = "cs> "
    ruler = "-"
    # nicer help header
    doc_header = "Available commands (type help <command> for details):"

    # --- scanner commands -------------------------------------------------
    def do_prowler(self, arg):
        "Run Prowler (AWS compliance & security checks)\nUsage: prowler"
        print("[*] Running Prowler...")
        run_prowler_scan()
        print("[*] Prowler finished.")

    def do_scout(self, arg):
        "Run ScoutSuite (visual AWS security dashboard)\nUsage: scout"
        print("[*] Running ScoutSuite...")
        run_scoutsuite_scan()
        print("[*] ScoutSuite finished.")

    def do_iam(self, arg):
        "Run IAM analysis (cloudsplaining) — alias for cloudsplaining\nUsage: iam"
        print("[*] Running IAM analysis (cloudsplaining)...")
        run_cloudsplaining_scan()
        print("[*] IAM analysis finished.")

    def do_checkov(self, arg):
        "Run Checkov for IaC scanning\nUsage: checkov"
        print("[*] Running Checkov...")
        run_checkov_scan()
        print("[*] Checkov finished.")

    def do_runall(self, arg):
        "Run all scans sequentially: prowler -> scout -> iam -> checkov\nUsage: runall"
        print("[*] Running all scans sequentially (this may take a while)...")
        run_prowler_scan()
        run_scoutsuite_scan()
        run_cloudsplaining_scan()
        run_checkov_scan()
        print("[*] All scans finished.")

    # --- exit / quit ----------------------------------------------------
    def do_exit(self, arg):
        "Exit the console"
        print("Exiting CS. Stay safe, Batman 🦇")
        return True

    def do_quit(self, arg):
        "Exit the console (alias)"
        return self.do_exit(arg)

    # short alias
    def do_q(self, arg):
        "Quick exit (alias for quit)"
        return self.do_exit(arg)

    def do_EOF(self, arg):
        "Exit on Ctrl-D / EOF"
        print()  # newline after ^D
        return self.do_exit(arg)

    # --- help improvements -----------------------------------------------
    def emptyline(self):
        """Do nothing on empty input (avoid repeating last command)."""
        pass

    def get_names(self):
        """Filter out internal/private methods so help output is tidy."""
        return [n for n in dir(self.__class__) if n.startswith("do_")]

    def do_help(self, arg):
        """Override default help to show nicer format."""
        if arg:
            # delegate to base class for specific command help
            return super().do_help(arg)
        # show list with short descriptions
        print(self.intro)
        print(self.doc_header)
        print()
        cmds = [
            ("prowler", "Run Prowler (AWS compliance & checks)"),
            ("scout", "Run ScoutSuite (visual AWS security dashboard)"),
            ("iam", "Run IAM analysis (cloudsplaining)"),
            ("checkov", "Run Checkov (IaC scanner)"),
            ("runall", "Run all scans sequentially"),
            ("exit / quit / q", "Exit the console"),
        ]
        for name, desc in cmds:
            print(f"  {name:<16} {desc}")
        print("\nType 'help <command>' for more details about a specific command.")

def main():
    CSConsole().cmdloop()

if __name__ == '__main__':
    main()
