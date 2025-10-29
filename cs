#!/usr/bin/env bash
# cs launcher — resolves symlink and runs cs_cli.py in the real project folder

# Resolve the absolute path of the launcher (follows symlink)
SCRIPT_REALPATH="$(readlink -f "$0")"
SCRIPT_DIR="$(dirname "$SCRIPT_REALPATH")"

# Run cs_cli.py from the resolved directory
python3 "$SCRIPT_DIR/cs_cli.py" "$@"
