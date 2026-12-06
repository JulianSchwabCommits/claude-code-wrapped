#!/usr/bin/env bash
# Usage: ./run.sh [--no-render]   (timezone is auto-detected; override with CW_TZ=Europe/Zurich)
set -euo pipefail
cd "$(dirname "$0")"
. scripts/env.sh
echo "timezone: $CW_TZ"
python3 -I scripts/analyze.py
python3 -I scripts/build.py
[ "${1:-}" = "--no-render" ] && { echo "Skipped render. Open claude-wrapped.html in a browser."; exit 0; }
bash scripts/ensure-libs.sh >/dev/null || bash scripts/ensure-libs.sh
node scripts/render.mjs
echo "Done: claude-wrapped.html + claude-wrapped.mp4"
