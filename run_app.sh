#!/usr/bin/env bash
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

if [ ! -d "webapp/frontend/dist" ]; then
  echo "Building React frontend..."
  (cd webapp/frontend && npm install && npm run build)
fi

echo "Starting HappiiValue Web App at http://127.0.0.1:8000 ..."
PYTHONPATH="$SCRIPT_DIR" .venv/bin/uvicorn webapp.backend.main:app --host 127.0.0.1 --port 8000
