#!/usr/bin/env bash
set -euo pipefail

# Run from the project directory, creating the virtual environment if needed.
if ! command -v python3 >/dev/null 2>&1; then
  echo "Error: python3 is not installed. Install it with: sudo apt install python3 python3-venv python3-pip"
  exit 1
fi

if [ ! -d ".venv" ]; then
  python3 -m venv .venv
fi

source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
exec streamlit run app.py
