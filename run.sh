#!/usr/bin/env bash
# Usage: CW_TZ=Europe/Zurich ./run.sh [--no-render]
set -euo pipefail
cd "$(dirname "$0")"
python3 -I scripts/analyze.py
python3 -I scripts/build.py
[ "${1:-}" = "--no-render" ] && { echo "Skipped render. Open claude-wrapped.html in a browser."; exit 0; }
node scripts/render.mjs
echo "Done: claude-wrapped.html + claude-wrapped.mp4"
