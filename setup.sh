#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
python3 -c "import sys; sys.exit(sys.version_info < (3, 11))" || { echo "Python 3.11 or newer is needed."; exit 1; }
[ -d .venv ] || python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python make_env.py
echo "Setup finished. Put your API key in .env, then run: source .venv/bin/activate"
