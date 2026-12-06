#!/usr/bin/env bash
# Installs Chromium's system libraries WITHOUT sudo: downloads the .debs and unpacks them into
# ~/.cache/claude-code-wrapped/libs, which env.sh adds to LD_LIBRARY_PATH.
set -uo pipefail
D="${CW_LIBS:-$HOME/.cache/claude-code-wrapped/libs}"; mkdir -p "$D/debs" "$D/root"; cd "$D/debs"
PKGS="libnss3 libnspr4 libatk1.0-0 libatk-bridge2.0-0 libcups2 libdrm2 libxkbcommon0 libxcomposite1 libxdamage1 libxfixes3 libxrandr2 libgbm1 libasound2 libpango-1.0-0 libcairo2 libatspi2.0-0 libxshmfence1 libwayland-client0"
# user-space apt state, so a stale package index can be refreshed without root
O="-o Dir::State=$D/apt/state -o Dir::Cache=$D/apt/cache -o Dir::State::status=/var/lib/dpkg/status -o Debug::NoLocking=1"
mkdir -p "$D/apt/state/lists/partial" "$D/apt/cache/archives/partial"
dl(){ apt-get download "$1" >/dev/null 2>&1 || apt-get download "${1}t64" >/dev/null 2>&1; }
FAILED=""
for p in $PKGS; do dl "$p" || FAILED="$FAILED $p"; done
if [ -n "$FAILED" ]; then
  echo "refreshing package index in user space (no sudo)..."
  apt-get $O update >/dev/null 2>&1
  dl(){ apt-get $O download "$1" >/dev/null 2>&1 || apt-get $O download "${1}t64" >/dev/null 2>&1; }
  for p in $FAILED; do dl "$p" || echo "skip $p"; done
fi
for f in *.deb; do [ -e "$f" ] && dpkg -x "$f" "$D/root"; done
echo "unpacked libs into $D/root"
