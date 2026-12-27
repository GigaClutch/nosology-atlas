#!/usr/bin/env bash
set -euo pipefail

if [ ! -d ".venv" ]; then
  echo "Creating Python virtual environment..."
  python3 -m venv .venv
  .venv/bin/pip install -e ".[dev]"
fi

if [ ! -f "frontend/dist/index.html" ]; then
  echo "Building frontend bundle..."
  npm --prefix frontend install
  npm --prefix frontend run build
fi

echo "Starting Nosology Atlas at http://127.0.0.1:8742/"
exec .venv/bin/python -m backend.cli serve
