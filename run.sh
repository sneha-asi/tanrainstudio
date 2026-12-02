#!/usr/bin/env bash
# One command on a fresh machine (Python 3.11+, Node 20+, ffmpeg): installs, builds, and serves
# the app at http://localhost:8000 in replay mode (the recorded test film, no keys, no cost).
set -euo pipefail
cd "$(dirname "$0")"
command -v ffmpeg >/dev/null || { echo "Please install ffmpeg first (brew install ffmpeg / apt install ffmpeg)"; exit 1; }
[ -d backend/.venv ] || python3 -m venv backend/.venv
backend/.venv/bin/pip install -q -r backend/requirements.txt
(cd frontend && npm ci --silent && npm run build --silent)
echo "TanRain Studio on http://localhost:${PORT:-8000}"
exec backend/.venv/bin/uvicorn backend.app:app --host 0.0.0.0 --port "${PORT:-8000}"
