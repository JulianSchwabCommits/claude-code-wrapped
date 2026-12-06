#!/usr/bin/env bash
# Makes sure Chromium can start. Tries the no-sudo fallback automatically if system libs are missing.
HERE="$(cd "$(dirname "$0")" && pwd)"; . "$HERE/env.sh"
BIN="$(find "$HOME/.cache/ms-playwright" -name chrome-headless-shell -type f 2>/dev/null | sort | tail -1)"
[ -z "$BIN" ] && { echo "Chromium not installed yet (run: npx playwright install chromium)"; exit 1; }
missing(){ ldd "$BIN" 2>/dev/null | grep "not found"; }
if [ -n "$(missing)" ]; then
  echo "Chromium is missing system libraries; installing them without sudo..."
  bash "$HERE/setup-libs.sh"; . "$HERE/env.sh"
fi
if [ -n "$(missing)" ]; then
  echo "Still missing:"; missing
  echo "Last resort (needs a real terminal with sudo): sudo env \"PATH=\$PATH\" npx playwright install-deps chromium"; exit 1
fi
echo "Chromium libraries OK"
