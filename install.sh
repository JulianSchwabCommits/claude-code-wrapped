#!/usr/bin/env bash
# One-command install. Needs no sudo. Usage: ./install.sh
set -euo pipefail
cd "$(dirname "$0")"
for t in python3 node npm; do command -v $t >/dev/null || { echo "MISSING: $t (install Python 3.9+ / Node 18+, e.g. via nvm, then re-run)"; exit 1; }; done
npm install --no-fund --no-audit
npx playwright install chromium
bash scripts/ensure-libs.sh
echo "Installed. Run: ./run.sh"
