# Sourced by install.sh and run.sh. Sets CW_TZ from the system and adds no-sudo Chromium libs if present.
if [ -z "${CW_TZ:-}" ]; then
  CW_TZ="$(readlink /etc/localtime 2>/dev/null | sed 's#.*/zoneinfo/##')"
  [ -n "$CW_TZ" ] && [ -e "/usr/share/zoneinfo/$CW_TZ" ] || CW_TZ=UTC
fi
export CW_TZ
CW_LIBS="${CW_LIBS:-$HOME/.cache/claude-code-wrapped/libs}"
if [ -d "$CW_LIBS/root" ]; then
  _p="$(find "$CW_LIBS/root" -name '*.so*' -printf '%h\n' 2>/dev/null | sort -u | paste -sd:)"
  [ -n "$_p" ] && export LD_LIBRARY_PATH="$_p${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
fi
